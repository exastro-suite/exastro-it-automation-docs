# exastro-it-automation-docs

[![RST2HTML](../../actions/workflows/rst2html.yaml/badge.svg?branch=main)](../../actions/workflows/rst2html.yaml) 
[![pages-build-deployment](../../actions/workflows/pages/pages-build-deployment/badge.svg)](../../actions/workflows/pages/pages-build-deployment) 

## ドキュメント開発

## 前提条件

1. 自身の開発PC上にVSCodeがインストール済みであること
1. VSCodeから開発サーバに対して拡張機能「Remote - SSH」を使ってログインできること
1. 開発サーバは、CentOS 7もしくはAlmaLinuxであること
1. 開発サーバ上にDocker環境が構築済みであること
1. 開発サーバは個人用に設定済みの環境であること
1. `~/.gitconfig` の設定が個人のものとなっていること

### 各リポジトリをフォーク

下記の exastro-suite にある各リポジトリを自身のアカウントのリポジトリにフォークする
- [exastro-it-automation-docs-dev をフォーク](https://github.com/exastro-suite/exastro-it-automation-docs-dev/fork)

### 各リポジトリのクローン

1. 作業用のサーバにログインする
2. 下記のコマンドを実行し、exastro-it-automation-docs-dev リポジトリをクローンする
   ```bash
   # 自身のGitHubアカウントを変数に格納
   # your-github-account を自身のGitHubアカウント名に変更
   MY_GITHUB_ACCOUNT="your-github-account"
   
   # 作業用のディレクトリを作成
   mkdir ~/${MY_GITHUB_ACCOUNT}
   
   # exastro-it-automation-docs-dev のフォークリポジトリをクローンする
   cd ~/${MY_GITHUB_ACCOUNT}
   git clone https://github.com/${MY_GITHUB_ACCOUNT}/exastro-it-automation-docs-dev.git
   ```

### ドキュメントの作成・更新

1. VSCode の拡張機能の"Remote - SSH"を使って、開発サーバにログインする
2. 上記でクローンした.devcontainerフォルダに.envファイルを作成する（.env.sampleを参考)
3. 「ファイル」-「ファイルでワークスペースを開く」から上記でクローンしたexastro-it-automation-docs内にある「exastro-it-automation-docs.code-workspace」を開く
4. 左下のRemote接続用の「><」アイコンをクリックし、「Reopen in Container」を開く
5. 初回コンテナオープン時に表示される通知の「Extension Pack for reStructuredText」の拡張ツールはInstallを選択する
6. コンテナ起動時に、編集するバージョンのソースが `src/<バージョン>/` に取り出される(下記「バージョン管理の仕組み」を参照)
7. `src/<バージョン>/ja/`、`src/<バージョン>/en/` 配下のファイルを編集する

## バージョン管理の仕組み

ドキュメントのソースは、バージョンごとに **ブランチ** で管理しています。
バージョン間で変わらないファイルを複製せず、変更点だけがコミットとして積み上がります。

| ブランチ | 内容 |
|---|---|
| `main` | テーマ(`src/exastro_documents`)、全バージョン共通の資材(`src/images`、`src/files`、`src/share`)、ビルドスクリプト(`tools/docs.py`、`Makefile`)、開発環境、バージョン一覧(`src/versions.json`) |
| `release/<バージョン>` | そのバージョンのソースだけ(`ja/`、`en/`)。`release/2.10` は `release/2.9` から分岐しています |

`main` の作業ツリーに、各バージョンを `git worktree` で `src/<バージョン>/` に取り出して使います。
`src/<バージョン>/` の中で `git` を実行すると、`release/<バージョン>` ブランチに対する操作になります。

```bash
make list                 # バージョン一覧(開発中のものを含む)と取り出し状況
make worktree V=2.9       # src/2.9/ に release/2.9 を取り出す(V 省略時は current)
make html V=2.9           # 2.9 をビルドして docs/ に出力
make html-all             # 全バージョンをビルド
```

### ドキュメントを修正する

1. `src/<バージョン>/` に移動し、`release/<バージョン>` から作業ブランチを作る
   ```bash
   cd src/2.10
   git switch -c fix/xxxx
   ```
2. 修正してコミットし、push して、`release/<バージョン>` 宛てにプルリクエストを作る
   ```bash
   git add -A
   git commit -m "修正の内容"
   git push origin fix/xxxx
   ```
   - VS Code のソース管理の画面では、リポジトリが2つ並びます(最上位 = `main`、`2.10` = `release/2.10`)。**文書の修正は `2.10` の側でコミット**してください
   - 最上位(`/workspace`)から見ると `src/<バージョン>/` は `.gitignore` の対象なので、最上位の側では文書の変更は表示されず、コミットもできません
   - 画面に `2.10` が出ない場合は、コマンドパレットで「Developer: Reload Window」を実行してください(`.vscode/settings.json` の `git.repositoryScanMaxDepth` で `src/<バージョン>/` まで探すようにしています)
3. 同じ修正を他のバージョンにも入れる場合は、`git cherry-pick` で取り込む
   ```bash
   cd src/2.9
   git switch -c fix/xxxx-2.9
   git cherry-pick <コミット>
   ```

バージョン間の差分は `git diff release/2.9 release/2.10` で確認できます。

### 新しいバージョンを作る

```bash
make new-version V=2.12 FROM=2.11
```

- `release/2.11` から `release/2.12` を作り、`src/2.12/` に取り出します。`conf.py` の `version` も書き換えてコミットします。
- 作ったブランチを push します(`cd src/2.12 && git push origin release/2.12`)。
- 開発中のバージョンは `src/versions.json` に**載せません**。載せると、`main` のビルドで公開されてしまいます。
  載っていなくても、`make worktree V=2.12`、`.devcontainer/.env` の `DOC_VERSION=2.12`、`release/2.12` 宛てのプルリクエストの確認ビルドは使えます(`make list` では「開発中」と表示されます)。

### 新しいバージョンを公開する

`src/versions.json` の `versions` の先頭に新しいバージョンを追加し、`current` をそのバージョンに変更して、`main` にコミットします。

```json
{
    "current": "2.12",
    "versions": ["2.12", "2.11", "2.10", ...]
}
```

全バージョンの Document version プルダウンとトップページのリダイレクト先が切り替わります(各バージョンの `conf.py` を変更する必要はありません)。

### 注意事項

- 各バージョンの `conf.py` はテーマなどを `../..` で参照するため、必ず `src/<バージョン>/` に取り出して使ってください。
- `src/images`、`src/files`、`src/share` は、2.0〜2.8 のシンボリックリンクや一部の RST から参照される共通資材です。変更すると、参照している全バージョンに反映されます。
- コンテナ内で作成した worktree は `/workspace` の絶対パスで登録されます。ホスト側で同じ worktree を `git` 操作すると失敗する場合は、`git worktree repair` を実行してください。
- 旧構成(`src/ja/<バージョン>/` など)からは、履歴を引き継ぐ形で移行しました。各 `release/<バージョン>` には、旧構成での編集履歴(作者・日付・メッセージ)が残っています。

### 編集中のドキュメントの確認
下記の拡張機能をインストールし、プレビュー画面で確認する

- lextudio.restructuredtext
- lextudio.restructuredtext-pack
- trond-snekvik.simple-rst
- searKing.preview-vscode

### 画面確認

http://127.0.0.1:8000


## ドキュメント公開

### コンテンツ公開

GitHub Pages の設定を行い、コンテンツを公開状態にします。

1. GitHub の自身のリポジトリを開きます。

   例) https://github.com/your-github-account/exastro-it-automation-docs-dev/settings

2. 左メニューから `Pages` をクリックし、`Branch` 項目に `gh-pages` ブランチと `/ (root)` ディレクトリを選択し、 `Save` ボタンを押下します。
   (`gh-pages` ブランチは、初回の自動ビルド(GitHub Actions の RST2HTML)で作成されます)

![image](https://user-images.githubusercontent.com/83527822/222101080-539bfe17-8814-48b1-b624-0f99ef4bbc8d.png)

### コンテンツ自動生成

Exastro IT Automation のドキュメントは reStructuredText 形式で記述されています。
通常、reStructuredText はビルドをすることで HTML 形式に変換をしますが、本プロジェクトでは GitHub Actions を利用することで自動的にビルドを行っています。
`main` または `release/**` ブランチが更新されると全バージョンをビルドし、`gh-pages` ブランチに公開します。
`gh-pages` ブランチは毎回1コミットで作り直すため、ビルド済み HTML の履歴は蓄積しません。
以下は、自動ビルドをするにあたり必要となる公開鍵と秘密鍵の登録方法について紹介します。

#### Deploy keys の作成

GitHub Actionsで自動生成したファイルをコミットするためにプロジェクトの Deploy keys を設定します。
以下のコマンドにより公開鍵と秘密鍵のペアを生成します。

```
ssh-keygen -t rsa -b 4096 -C "$(git config user.email)" -f my-repo -N ""
```

- my-repo.pub (公開鍵)
- my-repo (秘密鍵)

#### Deploy keys (公開鍵)の登録
公開鍵は、プロジェクトの `Settings -> Deploy Keys` の `Add deploy key` で登録します。 \
Title は `My Deploy Key` とします。 \
また、このとき `Allow write access` にチェックを入れます。

![image](https://user-images.githubusercontent.com/83527822/207450456-abc28de9-fc5e-4c16-afe7-ee6d12c20211.png)

![image](https://user-images.githubusercontent.com/83527822/207450638-c5e90050-acc5-485f-8011-733b3cceff59.png)

##### Secrets (秘密鍵)の登録

秘密鍵は `Settings -> Secret and variables -> Actions` の `New repository secret` で登録します。 \
Secret は `MY_ACTIONS_DEPLOY_KEY` という名前で登録します。

![image](https://user-images.githubusercontent.com/83527822/207450910-d48a2843-2c92-4e20-a0f7-db3290a98d93.png)

![image](https://user-images.githubusercontent.com/83527822/207450979-5ed43396-7882-4571-8dc0-cc0b996fbded.png)
