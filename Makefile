# Exastro IT Automation Documentation
#
# ソースはバージョンごとのブランチ release/<version> にあり、
# git worktree で src/<version>/ に取り出して使う(詳細は README.md)。
#
#   make list                       バージョン一覧と取り出し状況
#   make worktree [V=2.9]           src/<V>/ に release/<V> を取り出す(V 省略時は current)
#   make worktree-all               全バージョンを取り出す
#   make html [V=2.9]               指定バージョンをビルドして docs/ に出力(V 省略時は current)
#   make html-2.9                   同上(従来の書き方)
#   make html-all                   全バージョンをビルド(CI と同じ)
#   make new-version V=2.12 FROM=2.11   新しいバージョンのブランチを作る(versions.json は公開時に変更)
#   make clean                      ビルド結果を削除

PYTHON      ?= python3
SPHINXOPTS  ?=
DOCS        = $(PYTHON) tools/docs.py
DOCSDIR     = docs
BUILDDIR    = _build

export SPHINXOPTS

.PHONY: help list current worktree worktree-all html html-all new-version clean

help:
	@sed -n '3,15p' Makefile | sed 's/^# \{0,1\}//'

list:
	@$(DOCS) list

current:
	@$(DOCS) current

worktree:
	@$(DOCS) worktree $(V)

worktree-all:
	@$(DOCS) worktree --all

html:
	@$(DOCS) build $(V) --out $(DOCSDIR)

html-all:
	@$(DOCS) build --all --out $(DOCSDIR)

html-%:
	@$(DOCS) build $* --out $(DOCSDIR)

new-version:
	@test -n "$(V)" -a -n "$(FROM)" || { echo "使い方: make new-version V=2.12 FROM=2.11"; exit 1; }
	@$(DOCS) new-version $(V) --from $(FROM)

clean:
	rm -rf $(BUILDDIR) $(DOCSDIR)
