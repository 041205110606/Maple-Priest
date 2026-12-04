"""저장소 안의 공통 경로."""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]  # 저장소 최상위 폴더
ASSETS_DIR = ROOT_DIR / "assets"                 # 정적 리소스 (Git에 포함)
DATA_DIR = ROOT_DIR / "data"                     # 실행 중 생기는 데이터 (Git에 올리지 않음)
