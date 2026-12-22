# 開発環境のイメージ(軽量版)
# - ベースは python:3.12-slim。ビルドに使わないもの(plantuml・pandoc・ビルド用ツール一式)は入れない
# - blockdiag の図は fonts-ipafont-gothic の ipagp.ttf を使う(src/<version>/ja/conf.py の blockdiag_fontpath)
# - curl・unzip は setupClaudeCode.sh(AWS CLI・Claude Code の導入)で使う
FROM python:3.12-slim

ARG HTTP_PROXY=${HTTP_PROXY}
ARG USERNAME=sphinx
ARG USER_UID=1000
ARG USER_GID=$USER_UID

ENV HTTP_PROXY=${HTTP_PROXY} \
    HTTPS_PROXY=${HTTP_PROXY} \
    http_proxy=${HTTP_PROXY} \
    https_proxy=${HTTP_PROXY} \
    NO_PROXY=localhost,127.0.0.1 \
    no_proxy=localhost,127.0.0.1

RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates curl git less lsof openssh-client sudo unzip fonts-ipafont-gothic \
 && update-ca-certificates \
 && rm -rf /var/lib/apt/lists/*

RUN set -eux && \
    python -m pip install --no-cache-dir --proxy=$HTTP_PROXY --upgrade "pip<24" "setuptools<82" "wheel<0.45" && \
    python -m pip install --no-cache-dir --proxy=$HTTP_PROXY sphinx sphinx-autobuild rstcheck sphinxcontrib-blockdiag sphinxcontrib-seqdiag sphinxcontrib-actdiag sphinxcontrib-nwdiag sphinx-copybutton sphinx-tabs sphinx-toolbox watchfiles sphinxcontrib-googleanalytics sphinxcontrib-mermaid && \
    python -m pip install --no-cache-dir --proxy=$HTTP_PROXY myst-parser doc8 rstcheck[sphinx]

RUN groupadd --gid $USER_GID $USERNAME \
    && useradd --uid $USER_UID --gid $USER_GID -s /bin/bash -m $USERNAME \
    && echo $USERNAME ALL=\(root\) NOPASSWD:ALL > /etc/sudoers.d/$USERNAME \
    && chmod 0440 /etc/sudoers.d/$USERNAME \
    && mkdir -p /workspace \
    && chown ${USER_UID}:${USER_GID} /workspace

USER ${USERNAME}

ADD files/talisman_hook_script /home/sphinx/.talisman/bin/talisman_hook_script
ADD files/talisman_linux_amd64 /home/sphinx/.talisman/bin/talisman_linux_amd64

RUN mkdir -p /home/sphinx/.git-template/hooks \
    && ln -s /home/sphinx/.talisman/bin/talisman_hook_script /home/sphinx/.git-template/hooks/pre-commit

WORKDIR /workspace
