"""Restaura o CmsCache a partir de um backup em _backup\\cache_<timestamp>."""
import argparse
import os
import re
import shutil
import stat
import sys
import time

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
BACKUP_ROOT = os.path.join(ROOT, "_backup")
CACHE = os.path.join(os.environ["LOCALAPPDATA"], "Microsoft.ForzaMotorsport", "CmsCache")


def load_server_export():
    """Load export_server.py (lab-only) lazily. In the public repo the file is
    not published: return None so rollback keeps working and skips the server
    step."""
    try:
        import export_server
        return export_server
    except ImportError:
        return None


def is_live_cache(cache_dir):
    return os.path.normcase(os.path.abspath(cache_dir)) == \
        os.path.normcase(os.path.abspath(CACHE))


def _contains(parent, child):
    try:
        parent_r = os.path.normcase(os.path.realpath(parent))
        child_r = os.path.normcase(os.path.realpath(child))
        return os.path.commonpath([parent_r, child_r]) == parent_r
    except (OSError, ValueError):
        return False


def _has_reparse_flag(path):
    try:
        info = os.lstat(path)
    except OSError:
        return True
    attrs = getattr(info, "st_file_attributes", 0)
    reparse = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
    return bool(reparse and (attrs & reparse))


def _is_link_like_path(path):
    """True for symlinks and Windows junctions/reparse points (never follow
    the link)."""
    try:
        if os.path.islink(path):
            return True
        isjunction = getattr(os.path, "isjunction", None)
        if callable(isjunction) and isjunction(path):
            return True
    except OSError:
        return True
    return _has_reparse_flag(path)


def _find_link_like(root):
    """First symlink/junction/reparse point at or under `root`, or None."""
    if _is_link_like_path(root):
        return root
    stack = [root]
    while stack:
        current = stack.pop()
        try:
            with os.scandir(current) as entries:
                for entry in entries:
                    if _is_link_like_path(entry.path):
                        return entry.path
                    try:
                        if entry.is_dir(follow_symlinks=False):
                            stack.append(entry.path)
                    except OSError:
                        return entry.path
        except OSError:
            return current
    return None


def validate_cache_dir(path, label="destino"):
    """Refuses a path that does not look like a CmsCache (manifest, prod
    snapshots and at least one blob file), before any write."""
    if not os.path.isdir(path):
        raise SystemExit("%s inexistente: %s" % (label, path))
    manifest = os.path.join(path, "cache-manifest.json")
    try:
        size = os.path.getsize(manifest)
    except OSError:
        size = 0
    if not os.path.isfile(manifest) or size <= 0:
        raise SystemExit("%s nao parece um CmsCache (cache-manifest.json "
                         "ausente ou vazio): %s" % (label, path))
    prod = os.path.join(path, "prod")
    if not os.path.isdir(prod):
        raise SystemExit("%s nao parece um CmsCache (pasta prod\\ ausente): %s"
                         % (label, path))
    try:
        snaps = [n for n in os.listdir(prod)
                 if os.path.isfile(os.path.join(prod, n))]
    except OSError:
        snaps = []
    if not snaps:
        raise SystemExit("%s nao parece um CmsCache (sem snapshots em prod\\): "
                         "%s" % (label, path))
    blobs = False
    for name in os.listdir(path):
        if name == "prod":
            continue
        folder = os.path.join(path, name)
        if not os.path.isdir(folder):
            continue
        for _dp, _dirs, files in os.walk(folder):
            if files:
                blobs = True
                break
        if blobs:
            break
    if not blobs:
        raise SystemExit("%s nao parece um CmsCache (sem blobs): %s"
                         % (label, path))


def pick_source(src=None):
    if src:
        source = os.path.abspath(src)
    else:
        # so backups automaticos do apply (cache_AAAAMMDD_HHMMSS): nomes como
        # cache_full_* ou cache_before_rollback_* ordenam depois e restauravam
        # um backup antigo por engano (22/11/2026).
        if not os.path.isdir(BACKUP_ROOT):
            raise SystemExit("nenhum backup em " + BACKUP_ROOT)
        cands = [d for d in os.listdir(BACKUP_ROOT)
                 if re.match(r"^cache_\d{8}_\d{6}$", d)]
        if not cands:
            raise SystemExit("nenhum backup em " + BACKUP_ROOT)
        cands.sort()
        source = os.path.join(BACKUP_ROOT, cands[-1])
    if not os.path.isdir(source):
        raise SystemExit("backup inexistente: " + source)
    validate_cache_dir(source, "backup")
    return source


def safety_path(cache_dir):
    stamp = time.strftime("%Y%m%d_%H%M%S")
    base = BACKUP_ROOT if is_live_cache(cache_dir) \
        else os.path.dirname(os.path.abspath(cache_dir))
    dst = os.path.join(base, "cache_before_rollback_" + stamp)
    suffix = 1
    while os.path.exists(dst):
        dst = os.path.join(base, "cache_before_rollback_%s_%d" % (stamp, suffix))
        suffix += 1
    return dst


def restore(cache_dir, src=None):
    cache_dir = os.path.abspath(cache_dir)
    if is_live_cache(cache_dir):
        # The live cache is exactly what a rollback repairs: it may be damaged,
        # half-written or emptied. Its path is fixed, so only make sure the
        # folder exists; the structural check below is for --cache-dir copies.
        os.makedirs(cache_dir, exist_ok=True)
    else:
        validate_cache_dir(cache_dir, "destino")
    src = pick_source(src)
    if _contains(src, cache_dir) or _contains(cache_dir, src):
        raise SystemExit("backup e destino nao pode ser igual, estar contido "
                         "no outro ou conter o outro (backup=%s destino=%s)"
                         % (src, cache_dir))
    for tree, label in ((cache_dir, "destino"), (src, "backup")):
        linked = _find_link_like(tree)
        if linked is not None:
            raise SystemExit("%s contem link/junction/reparse point "
                             "(recusado antes de escrever): %s"
                             % (label, linked))
    safety = safety_path(cache_dir)
    shutil.copytree(cache_dir, safety)
    print("copia de seguranca: %s" % safety)

    for name in os.listdir(cache_dir):
        p = os.path.join(cache_dir, name)
        if os.path.isdir(p):
            shutil.rmtree(p)
        else:
            os.remove(p)
    for name in os.listdir(src):
        s = os.path.join(src, name)
        d = os.path.join(cache_dir, name)
        if os.path.isdir(s):
            shutil.copytree(s, d)
        else:
            shutil.copy2(s, d)
    print("CmsCache restaurado de: %s" % src)
    return src


def build_parser():
    p = argparse.ArgumentParser(
        prog="rollback_cache.py",
        description="Restaura o CmsCache a partir de um backup e refaz o "
                    "export do servidor FCO.")
    p.add_argument("src", nargs="?", default=None,
                   help="diretorio de backup (default: o "
                        "cache_AAAAMMDD_HHMMSS mais recente em _backup)")
    p.add_argument("--cache-dir", default=CACHE,
                   help="diretorio do CmsCache (default: cache vivo)")
    p.add_argument("--no-server-export", dest="server_export",
                   action="store_false", default=True,
                   help="nao refaz o export do servidor FCO depois do restore")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    restore(args.cache_dir, args.src)
    server_export = load_server_export()
    if server_export is None:
        if args.server_export:
            print("AVISO: export do servidor FCO pulado "
                  "(export_server.py ausente)")
        else:
            print("AVISO: export do servidor FCO pulado (--no-server-export)")
        return 0
    server_export.server_export_hook(
        os.path.abspath(args.cache_dir), logicals=None,
        enabled=args.server_export)
    return 0


if __name__ == "__main__":
    sys.exit(main())
