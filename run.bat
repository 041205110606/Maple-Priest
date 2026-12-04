@echo off
chcp 65001 > nul
cd /d "%~dp0"

if not exist .env (
    copy .env.example .env > nul
    echo .env 파일을 만들었습니다. 메모장이 열리면 DISCORD_TOKEN= 뒤에 봇 토큰을 넣고 저장한 뒤 이 창을 닫고 다시 실행하세요.
    notepad .env
    pause
    exit /b
)

if not exist .venv (
    echo 처음 실행: 가상환경을 만들고 필요한 패키지를 설치합니다...
    python -m venv .venv || (echo Python이 설치되어 있지 않습니다. https://www.python.org 에서 설치하세요. & pause & exit /b 1)
)
.venv\Scripts\python -m pip install -q -r requirements.txt
.venv\Scripts\python -m maple_priest
pause
