"""バージョン一覧(src/versions.json)を読み込むヘルパー。

各バージョンの conf.py(release/<version> ブランチ)から読み込まれ、
テーマの Document version プルダウンに使う html_context['versions'] を作る。
新しいバージョンを公開するときは src/versions.json だけを更新すればよい。
"""
import json
import os

VERSIONS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'versions.json')


def load():
    with open(VERSIONS_FILE, encoding='utf-8') as f:
        return json.load(f)


def html_versions():
    """{表示名: パス上のバージョン} の辞書を返す(例: {'current': '2.10', '2.10(current)': '2.10', '2.9': '2.9', ...})"""
    data = load()
    current = data['current']
    result = {'current': current}
    for v in data['versions']:
        result[f'{v}(current)' if v == current else v] = v
    return result
