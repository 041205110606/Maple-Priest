import sys
from pathlib import Path

# 저장소 최상위 폴더를 import 경로에 넣어 maple_priest, tools 를 불러올 수 있게 한다.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
