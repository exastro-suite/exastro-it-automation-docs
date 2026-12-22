#!/bin/sh

if [ -f /tmp/install_talisman.bash ]; then
  bash /tmp/install_talisman.bash
fi

# 編集対象のバージョン(既定は src/versions.json の current)を src/<version>/ に取り出す
cd /workspace && python3 tools/docs.py worktree ${DOC_VERSION} || echo "WARN: worktree を作成できませんでした(make worktree で再実行できます)" >&2
