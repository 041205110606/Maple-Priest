#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

if [ ! -f .env ]; then
    cp .env.example .env
    echo ".env 파일을 만들었습니다. DISCORD_TOKEN= 뒤에 봇 토큰을 넣고 다시 실행하세요."
    exit 1
fi

[ -d .venv ] || python3 -m venv .venv
.venv/bin/python -m pip install -q -r requirements.txt
exec .venv/bin/python -m maple_priest
