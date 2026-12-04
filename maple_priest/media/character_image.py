"""캐릭터 외형 이미지를 임베드에 크게 보이도록 가공한다.

Nexon 캐릭터 이미지는 96x96 안에 캐릭터가 작게 있고 크기 옵션이 없다. 또 디스코드 임베드의
썸네일 자리는 작게(약 80px) 표시되므로,
1) 캐릭터 둘레의 투명한 빈 공간을 잘라내고
2) 도트가 흐려지지 않게 픽셀 그대로(nearest) 확대해서
3) 임베드의 큰 이미지 자리(set_image)에 첨부 파일로 넣는다.
"""

import asyncio
import io
import logging
from dataclasses import dataclass

import aiohttp
import discord
from PIL import Image

log = logging.getLogger(__name__)

SCALE = 3                 # 확대 배율
PADDING = 4               # 잘라낸 뒤 둘레에 남길 여백 (원본 픽셀)
MAX_DOWNLOAD_BYTES = 2 * 1024 * 1024
TIMEOUT = aiohttp.ClientTimeout(total=10)


@dataclass(frozen=True)
class CharacterImage:
    data: bytes
    filename: str = "character.png"

    @property
    def url(self) -> str:
        """임베드에서 이 첨부 파일을 가리키는 주소."""
        return f"attachment://{self.filename}"

    def to_file(self) -> discord.File:
        # discord.File 은 한 번 보내면 다시 못 쓰므로 보낼 때마다 새로 만든다.
        return discord.File(io.BytesIO(self.data), filename=self.filename)


def enlarge(data: bytes, scale: int = SCALE, padding: int = PADDING) -> bytes:
    with Image.open(io.BytesIO(data)) as image:
        image = image.convert("RGBA")
        box = image.getchannel("A").getbbox()  # 투명하지 않은 부분
        if box:
            left, top, right, bottom = box
            image = image.crop((
                max(left - padding, 0), max(top - padding, 0),
                min(right + padding, image.width), min(bottom + padding, image.height),
            ))
        image = image.resize((image.width * scale, image.height * scale), Image.Resampling.NEAREST)
        out = io.BytesIO()
        image.save(out, format="PNG")
        return out.getvalue()


async def fetch_character_image(session: aiohttp.ClientSession, url: str | None) -> CharacterImage | None:
    """이미지를 내려받아 확대한다. 실패하면 None (호출한 쪽은 원본 주소를 썸네일로 쓰면 된다)."""
    if not url:
        return None
    try:
        async with session.get(url, timeout=TIMEOUT) as resp:
            if resp.status != 200:
                log.warning("캐릭터 이미지 내려받기 실패 (%s): HTTP %s", url, resp.status)
                return None
            data = await resp.content.read(MAX_DOWNLOAD_BYTES + 1)
        if len(data) > MAX_DOWNLOAD_BYTES:
            log.warning("캐릭터 이미지가 너무 큽니다 (%s)", url)
            return None
        return CharacterImage(await asyncio.to_thread(enlarge, data))
    except (aiohttp.ClientError, TimeoutError, OSError, ValueError) as e:
        log.warning("캐릭터 이미지 처리 실패 (%s): %s", url, e)
        return None
