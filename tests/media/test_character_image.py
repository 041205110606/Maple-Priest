"""캐릭터 이미지 확대 (투명 여백 잘라내기 + 픽셀 그대로 확대)."""

import io

from PIL import Image

from maple_priest.media.character_image import PADDING, SCALE, CharacterImage, enlarge


def _sample_character_png() -> bytes:
    """Nexon 이미지와 같은 모양: 96x96 투명 배경 가운데에 20x30 캐릭터."""
    image = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
    for x in range(38, 58):
        for y in range(40, 70):
            image.putpixel((x, y), (255, 140, 0, 255) if (x + y) % 2 else (40, 40, 40, 255))
    out = io.BytesIO()
    image.save(out, format="PNG")
    return out.getvalue()


def test_crops_transparent_border_and_scales():
    result = Image.open(io.BytesIO(enlarge(_sample_character_png())))
    assert result.size == ((20 + PADDING * 2) * SCALE, (30 + PADDING * 2) * SCALE)


def test_pixels_stay_sharp():
    result = Image.open(io.BytesIO(enlarge(_sample_character_png()))).convert("RGBA")
    colors = {result.getpixel((x, y)) for x in range(result.width) for y in range(result.height)}
    # 확대해도 원래 색(주황, 검정, 투명)만 있고 중간색이 생기지 않는다
    assert colors <= {(255, 140, 0, 255), (40, 40, 40, 255), (0, 0, 0, 0)}


def test_fully_transparent_image_is_only_scaled():
    blank = io.BytesIO()
    Image.new("RGBA", (10, 10), (0, 0, 0, 0)).save(blank, format="PNG")
    assert Image.open(io.BytesIO(enlarge(blank.getvalue()))).size == (10 * SCALE, 10 * SCALE)


def test_attachment_file_can_be_made_again():
    image = CharacterImage(b"png-bytes")
    assert image.url == "attachment://character.png"
    first, second = image.to_file(), image.to_file()
    assert first.fp.read() == second.fp.read() == b"png-bytes"
