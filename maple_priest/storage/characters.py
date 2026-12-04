"""등록된 캐릭터 저장/조회."""

import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class Character:
    id: int
    guild_id: int
    user_id: int
    character_name: str
    ocid: str
    api_key: str
    category_id: int
    info_channel_id: int
    created_at: str


class CharacterRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def find_by_ocid(self, guild_id: int, ocid: str) -> Character | None:
        """서버 안에서 이 캐릭터를 등록한 기록 (누가 등록했든)."""
        row = self.conn.execute(
            "SELECT * FROM characters WHERE guild_id = ? AND ocid = ?",
            (guild_id, ocid),
        ).fetchone()
        return Character(**row) if row else None

    def list_by_guild(self, guild_id: int) -> list[Character]:
        rows = self.conn.execute("SELECT * FROM characters WHERE guild_id = ? ORDER BY id", (guild_id,)).fetchall()
        return [Character(**row) for row in rows]

    def add(
        self,
        *,
        guild_id: int,
        user_id: int,
        character_name: str,
        ocid: str,
        api_key: str,
        category_id: int,
        info_channel_id: int,
    ) -> None:
        with self.conn:
            self.conn.execute(
                "INSERT INTO characters (guild_id, user_id, character_name, ocid, api_key, category_id, info_channel_id)"
                " VALUES (?, ?, ?, ?, ?, ?, ?)",
                (guild_id, user_id, character_name, ocid, api_key, category_id, info_channel_id),
            )
