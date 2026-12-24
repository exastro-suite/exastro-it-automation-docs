#!/usr/bin/env python3
"""バージョン別ブランチ構成のドキュメントを扱うツール(Makefile と CI から呼ばれる)。

構成:
  main ブランチ         テーマ・ビルド・開発環境・src/versions.json(バージョン一覧)
  release/<version>     そのバージョンのソース(ja/, en/)だけ

各バージョンは git worktree で main の作業ツリーの src/<version>/ に取り出して使う。
conf.py からテーマ(../../exastro_documents)などを相対パスで参照するので、
置き場所は src/<version>/ でなければならない。

サブコマンド:
  list                         バージョン一覧(開発中のものを含む)と worktree の状態を表示する
  current                      公開中の最新バージョン(current)を表示する
  worktree [V ...] [--all]     src/<V>/ に release/<V> を取り出す
  build    [V ...] [--all]     HTML をビルドする(既定の出力先は docs/)
  new-version NEW --from OLD   release/OLD から release/NEW を作る(src/versions.json は公開時に手で変更する)
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
VERSIONS_FILE = os.path.join(SRC, "versions.json")
LANGS = ("ja", "en")
BRANCH_PREFIX = "release/"


def log(msg):
    print(msg, flush=True)


def git(*args, check=True, cwd=ROOT):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f"git {' '.join(args)} が失敗しました:\n{r.stderr}")
    return r


def load_versions():
    with open(VERSIONS_FILE, encoding="utf-8") as f:
        return json.load(f)


def resolve_versions(args):
    data = load_versions()
    if args.all:
        return list(data["versions"])
    if args.versions:
        # 開発中で src/versions.json にまだ載せていないバージョンも、ブランチか worktree があれば扱う
        remote = getattr(args, "remote", "origin")
        unknown = [v for v in args.versions if v not in data["versions"] and not version_exists(v, remote)]
        if unknown:
            sys.exit(f"バージョンが見つかりません(src/versions.json にも release/<version> ブランチにもない): {' '.join(unknown)}")
        return args.versions
    return [data["current"]]


def worktree_dir(v):
    return os.path.join(SRC, v)


def has_ref(ref):
    return git("show-ref", "--verify", "-q", ref, check=False).returncode == 0


def version_exists(v, remote="origin"):
    branch = BRANCH_PREFIX + v
    return (os.path.exists(os.path.join(worktree_dir(v), ".git"))
            or has_ref(f"refs/heads/{branch}") or has_ref(f"refs/remotes/{remote}/{branch}"))


def ensure_worktree(v, detach=False, remote="origin"):
    path = worktree_dir(v)
    if os.path.exists(os.path.join(path, ".git")):
        return path
    if os.path.exists(path) and os.listdir(path):
        sys.exit(f"{path} が既にあり、worktree ではありません。退避してから再実行してください。")
    git("worktree", "prune")
    branch = BRANCH_PREFIX + v
    rel = os.path.relpath(path, ROOT)
    if has_ref(f"refs/heads/{branch}") and not detach:
        git("worktree", "add", rel, branch)
    elif has_ref(f"refs/remotes/{remote}/{branch}"):
        if detach:
            git("worktree", "add", "--detach", rel, f"{remote}/{branch}")
        else:
            git("worktree", "add", "--track", "-b", branch, rel, f"{remote}/{branch}")
    elif has_ref(f"refs/heads/{branch}"):
        git("worktree", "add", "--detach", rel, branch)
    else:
        sys.exit(f"ブランチ {branch} が見つかりません(git fetch {remote} を確認してください)")
    log(f"worktree: src/{v} <- {branch}")
    return path


def write_site_files(out, current, with_site_root):
    os.makedirs(out, exist_ok=True)
    for name in ("index.html", "redirect.html"):
        with open(os.path.join(SRC, name), encoding="utf-8") as f:
            text = f.read().replace("#__version__#", current)
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(text)
    open(os.path.join(out, ".nojekyll"), "w").close()
    site_root = os.path.join(SRC, "site_root")
    if with_site_root and os.path.isdir(site_root):
        shutil.copytree(site_root, out, dirs_exist_ok=True)


def cmd_list(args):
    data = load_versions()
    for v in data["versions"]:
        path = worktree_dir(v)
        state = "未取得"
        if os.path.exists(os.path.join(path, ".git")):
            head = git("rev-parse", "--abbrev-ref", "HEAD", cwd=path).stdout.strip()
            state = f"src/{v} ({head})"
        mark = " (current)" if v == data["current"] else ""
        log(f"{v:<8}{mark:<11}{state}")
    listed = set(data["versions"])
    refs = git("for-each-ref", "--format=%(refname)", f"refs/heads/{BRANCH_PREFIX}", f"refs/remotes/origin/{BRANCH_PREFIX}").stdout.split()
    devs = sorted({r.rsplit(BRANCH_PREFIX, 1)[1] for r in refs} - listed, key=lambda x: [int(n) for n in x.split(".") if n.isdigit()], reverse=True)
    for v in devs:
        path = worktree_dir(v)
        state = "未取得"
        if os.path.exists(os.path.join(path, ".git")):
            head = git("rev-parse", "--abbrev-ref", "HEAD", cwd=path).stdout.strip()
            state = f"src/{v} ({head})"
        log(f"{v:<8}{' (開発中)':<11}{state}")


def cmd_current(args):
    log(load_versions()["current"])


def cmd_worktree(args):
    for v in resolve_versions(args):
        ensure_worktree(v, detach=args.detach, remote=args.remote)


def cmd_build(args):
    data = load_versions()
    out = os.path.abspath(args.out)
    doctrees = os.path.join(ROOT, "_build", "doctrees")
    opts = args.sphinxopts.split() if args.sphinxopts else os.environ.get("SPHINXOPTS", "").split()
    failed = []
    for v in resolve_versions(args):
        path = ensure_worktree(v, detach=args.detach, remote=args.remote)
        for lang in args.lang:
            srcdir = os.path.join(path, lang)
            if not os.path.isfile(os.path.join(srcdir, "conf.py")):
                continue
            log(f"=== build {lang}/{v}")
            cmd = [sys.executable, "-m", "sphinx", "-b", "html",
                   "-d", os.path.join(doctrees, lang, v), *opts,
                   srcdir, os.path.join(out, lang, v)]
            if subprocess.run(cmd).returncode != 0:
                failed.append(f"{lang}/{v}")
    write_site_files(out, data["current"], with_site_root=args.all)
    log(f"出力先: {out}")
    if failed:
        msg = f"ビルドに失敗しました: {' '.join(failed)}"
        if args.strict:
            sys.exit(msg)
        # 旧構成と同じく、失敗したバージョンがあっても他のバージョンは公開する
        log(f"::warning::{msg}" if os.environ.get("GITHUB_ACTIONS") else f"WARN: {msg}")


def cmd_new_version(args):
    data = load_versions()
    new, old = args.new, args.from_
    if new in data["versions"]:
        sys.exit(f"{new} は既に src/versions.json にあります")
    if not re.fullmatch(r"\d+\.\d+", new):
        sys.exit("バージョンは 2.11 のような形式で指定してください")
    old_path = ensure_worktree(old)
    branch = BRANCH_PREFIX + new
    if has_ref(f"refs/heads/{branch}"):
        sys.exit(f"ブランチ {branch} は既にあります")
    old_head = git("rev-parse", "HEAD", cwd=old_path).stdout.strip()
    git("branch", branch, old_head)
    path = ensure_worktree(new)

    changed = []
    for lang in LANGS:
        conf = os.path.join(path, lang, "conf.py")
        if not os.path.isfile(conf):
            continue
        with open(conf, encoding="utf-8") as f:
            text = f.read()
        text, n = re.subn(r"^version = '[^']*'", f"version = '{new}'", text, flags=re.M)
        if n:
            with open(conf, "w", encoding="utf-8") as f:
                f.write(text)
            changed.append(f"{lang}/conf.py")
    readme = os.path.join(path, "README.md")
    if os.path.isfile(readme):
        with open(readme, encoding="utf-8") as f:
            text = f.read().replace(old, new)
        with open(readme, "w", encoding="utf-8") as f:
            f.write(text)
        changed.append("README.md")
    if changed:
        git("add", *changed, cwd=path)
        git("commit", "-q", "-m", f"ドキュメント {new} を {old} から作成", cwd=path)

    log(f"release/{new} を作成し、src/{new} に取り出しました。")
    log(f"公開するまで src/versions.json には載せません(載せると main のビルドで公開されます)。")
    log(f"公開するときに src/versions.json の versions へ {new} を追加し、current を {new} に変更してください。")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add_target_opts(p):
        p.add_argument("versions", nargs="*", help="対象バージョン(省略時は current)")
        p.add_argument("--all", action="store_true", help="src/versions.json の全バージョン")
        p.add_argument("--detach", action="store_true", help="ブランチを作らず detached HEAD で取り出す(CI 用)")
        p.add_argument("--remote", default="origin")

    sub.add_parser("list").set_defaults(func=cmd_list)
    sub.add_parser("current").set_defaults(func=cmd_current)

    p = sub.add_parser("worktree")
    add_target_opts(p)
    p.set_defaults(func=cmd_worktree)

    p = sub.add_parser("build")
    add_target_opts(p)
    p.add_argument("--lang", nargs="+", default=list(LANGS), choices=LANGS)
    p.add_argument("--out", default=os.path.join(ROOT, "docs"))
    p.add_argument("--strict", action="store_true", help="1つでもビルドに失敗したら終了コード 1 で終わる")
    p.add_argument("--sphinxopts", help="sphinx-build に渡す追加オプション(既定は環境変数 SPHINXOPTS)")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("new-version")
    p.add_argument("new")
    p.add_argument("--from", dest="from_", required=True)
    p.set_defaults(func=cmd_new_version)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
