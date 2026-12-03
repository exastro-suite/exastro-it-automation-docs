#!/bin/bash
mkdir -p ~/.aws ~/.claude
if which aws >/dev/null 2>&1; then
    export AWS_CA_BUNDLE=/etc/pki/tls/certs/ca-bundle.crt
    # AWS の情報が取得できなくても起動エラーにしない
    aws sts get-caller-identity || echo "WARN: AWS の認証情報を取得できませんでした(続行します)" >&2
fi
exit 0
