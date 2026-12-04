"""SQLite 데이터베이스 연결과 테이블 정의."""

import sqlite3
from pathlib import Path

from ..core.paths import DATA_DIR

DB_FILE = DATA_DIR / "maple_priest.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS characters (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    guild_id         INTEGER NOT NULL,
    user_id          INTEGER NOT NULL,
    character_name   TEXT    NOT NULL,
    ocid             TEXT    NOT NULL,
    api_key          TEXT    NOT NULL,
    category_id      INTEGER NOT NULL,
    info_channel_id  INTEGER NOT NULL,
    created_at       TEXT    NOT NULL DEFAULT (datetime('now')),
    UNIQUE (guild_id, user_id, ocid)
);
-- 캐릭터 하나는 서버 안에서 한 사람만 등록할 수 있다.
CREATE UNIQUE INDEX IF NOT EXISTS characters_guild_ocid ON characters (guild_id, ocid);
"""


def connect(path: Path = DB_FILE) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
