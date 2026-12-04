import argparse

from .fetch import download_specs, load_manifest
from .gen_docs import write_docs
from .gen_models import write_code
from .loader import load_all


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m tools.nexon_spec", description="메이플스토리 Open API 스펙 갱신")
    parser.add_argument("--offline", action="store_true", help="내려받지 않고 저장된 스펙으로 다시 생성만 한다")
    args = parser.parse_args()

    if args.offline:
        print("저장된 스펙 사용")
    else:
        print("스펙 내려받는 중...")
        download_specs()

    manifest = load_manifest()
    categories = load_all(manifest)

    print("코드 생성 중...")
    write_code(categories)
    print("문서 생성 중...")
    write_docs(categories, manifest)
    print(f"완료: 분류 {len(categories)}개, 엔드포인트 {sum(len(c.endpoints) for c in categories)}개, "
          f"모델 {sum(len(c.models) for c in categories)}개")


if __name__ == "__main__":
    main()
