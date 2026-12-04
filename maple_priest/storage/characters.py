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

    def find(self, guild_id: int, user_id: int, ocid: str) -> Character | None:
        row = self.conn.execute(
            "SELECT * FROM characters WHERE guild_id = ? AND user_id = ? AND ocid = ?",
            (guild_id, user_id, ocid),
        ).fetchone()
        return Character(**row) if row else None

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
