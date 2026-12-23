"""Dataclasses and constants for DB rows."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any


def _row_keys(row: Any) -> set[str]:
    """Materialize column names.

    asyncpg.Record.keys() returns a one-shot iterator — reusing it for several
    ``\"col\" in keys`` checks silently drops later columns (festival posters/ages).
    """
    return set(row.keys())


@dataclass(slots=True)
class GuildConfig:
    guild_id: int
    timezone: str = "Europe/Moscow"
    birthday_channel_id: int | None = None
    events_channel_id: int | None = None
    quotes_channel_id: int | None = None
    fest_channel_id: int | None = None
    tgk_channel_id: int | None = None
    santa_channel_id: int | None = None
    statistics_enabled: bool = True
    personal_roles_enabled: bool = True
    rgb_enabled: bool = True
    birthday_announce_time: str = "09:00"
    birthday_reminder_days: int = 1
    event_reminder_minutes: int = 60
    rgb_interval_seconds: int = 10
    birthday_board_message_id: int | None = None
    birthday_star_role_id: int | None = None
    fest_staff_role_id: int | None = None
    fest_ping_role_id: int | None = None
    config_role_id: int | None = None
    fest_reminder_minutes: int = 60
    fest_presence_check: bool = True
    tarot_reset_minutes: int = 10
    tarot_show_meaning: bool = True
    events_public: bool = True
    fest_public: bool = True
    voice_chat_transcripts: bool = True
    voice_listen_channel_id: int | None = None
    voice_announce_channel_id: int | None = None
    tgk_board_message_id: int | None = None
    tgk_board_message_ids: list[int] | None = None
    tgk_list_role_id: int | None = None
    created_at: str | None = None
    updated_at: str | None = None

    @classmethod
    def _parse_tgk_board_message_ids(cls, row: Any) -> list[int] | None:
        keys = _row_keys(row)
        if "tgk_board_message_ids" in keys and row["tgk_board_message_ids"]:
            try:
                parsed = json.loads(row["tgk_board_message_ids"])
            except Exception:
                parsed = []
            if isinstance(parsed, list):
                ids = [int(value) for value in parsed if value]
                return ids or None
        legacy = row["tgk_board_message_id"] if "tgk_board_message_id" in keys else None
        return [int(legacy)] if legacy else None

    @classmethod
    def from_row(cls, row: Any) -> GuildConfig:
        keys = _row_keys(row)
        return cls(
            guild_id=row["guild_id"],
            timezone=row["timezone"],
            birthday_channel_id=row["birthday_channel_id"],
            events_channel_id=row["events_channel_id"],
            quotes_channel_id=row["quotes_channel_id"],
            fest_channel_id=row["fest_channel_id"] if "fest_channel_id" in keys else None,
            tgk_channel_id=row["tgk_channel_id"] if "tgk_channel_id" in keys else None,
            santa_channel_id=row["santa_channel_id"] if "santa_channel_id" in keys else None,
            statistics_enabled=bool(row["statistics_enabled"]),
            personal_roles_enabled=bool(row["personal_roles_enabled"]),
            rgb_enabled=bool(row["rgb_enabled"]),
            birthday_announce_time=row["birthday_announce_time"],
            birthday_reminder_days=row["birthday_reminder_days"],
            event_reminder_minutes=row["event_reminder_minutes"],
            rgb_interval_seconds=row["rgb_interval_seconds"],
            birthday_board_message_id=row["birthday_board_message_id"]
            if "birthday_board_message_id" in keys
            else None,
            birthday_star_role_id=row["birthday_star_role_id"]
            if "birthday_star_role_id" in keys
            else None,
            fest_staff_role_id=row["fest_staff_role_id"]
            if "fest_staff_role_id" in keys
            else None,
            fest_ping_role_id=row["fest_ping_role_id"]
            if "fest_ping_role_id" in keys
            else None,
            config_role_id=row["config_role_id"]
            if "config_role_id" in keys
            else None,
            fest_reminder_minutes=int(row["fest_reminder_minutes"])
            if "fest_reminder_minutes" in keys and row["fest_reminder_minutes"] is not None
            else 60,
            fest_presence_check=bool(row["fest_presence_check"])
            if "fest_presence_check" in keys
            else True,
            tarot_reset_minutes=int(row["tarot_reset_minutes"])
            if "tarot_reset_minutes" in keys and row["tarot_reset_minutes"]
            else 10,
            tarot_show_meaning=bool(row["tarot_show_meaning"])
            if "tarot_show_meaning" in keys
            else True,
            events_public=bool(row["events_public"])
            if "events_public" in keys
            else True,
            fest_public=bool(row["fest_public"])
            if "fest_public" in keys
            else True,
            voice_chat_transcripts=bool(row["voice_chat_transcripts"])
            if "voice_chat_transcripts" in keys
            else True,
            voice_listen_channel_id=row["voice_listen_channel_id"]
            if "voice_listen_channel_id" in keys
            else None,
            voice_announce_channel_id=row["voice_announce_channel_id"]
            if "voice_announce_channel_id" in keys
            else None,
            tgk_board_message_id=row["tgk_board_message_id"]
            if "tgk_board_message_id" in keys
            else None,
            tgk_board_message_ids=cls._parse_tgk_board_message_ids(row),
            tgk_list_role_id=row["tgk_list_role_id"]
            if "tgk_list_role_id" in keys
            else None,
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )


@dataclass(slots=True)
class Birthday:
    guild_id: int
    user_id: int
    day: int
    month: int
    year: int | None = None
    emoji: str = "👤"

    @classmethod
    def from_row(cls, row: Any) -> Birthday:
        keys = _row_keys(row)
        return cls(
            guild_id=row["guild_id"],
            user_id=row["user_id"],
            day=row["day"],
            month=row["month"],
            year=row["year"],
            emoji=row["emoji"] if "emoji" in keys and row["emoji"] else "👤",
        )


@dataclass(slots=True)
class Event:
    id: int
    guild_id: int
    title: str
    description: str
    starts_at: str
    max_participants: int | None
    channel_id: int | None
    organizer_id: int
    message_id: int | None
    status: str
    number: int = 0
    ping_role_id: int | None = None

    @classmethod
    def from_row(cls, row: Any) -> Event:
        keys = _row_keys(row)
        number = row["number"] if "number" in keys else None
        ping_role = row["ping_role_id"] if "ping_role_id" in keys else None
        return cls(
            id=row["id"],
            guild_id=row["guild_id"],
            title=row["title"],
            description=row["description"],
            starts_at=row["starts_at"],
            max_participants=row["max_participants"],
            channel_id=row["channel_id"],
            organizer_id=row["organizer_id"],
            message_id=row["message_id"],
            status=row["status"],
            number=int(number) if number else 0,
            ping_role_id=int(ping_role) if ping_role else None,
        )


@dataclass(slots=True)
class Quote:
    id: int
    guild_id: int
    content: str
    author_id: int
    channel_id: int | None
    message_id: int | None
    added_by: int
    created_at: str | None
    saved_at: str
    reactions_snapshot: str
    author_display: str | None = None
    posted_channel_id: int | None = None
    posted_message_id: int | None = None
    number: int = 0
    author_ids: list[int] = field(default_factory=list)

    def linked_author_ids(self) -> list[int]:
        ids: list[int] = []
        for value in self.author_ids:
            if value and value not in ids:
                ids.append(int(value))
        if self.author_id and self.author_id not in ids:
            ids.insert(0, int(self.author_id))
        return ids

    @classmethod
    def from_row(cls, row: Any) -> Quote:
        keys = _row_keys(row)
        number = row["number"] if "number" in keys else None
        raw_ids = row["author_ids"] if "author_ids" in keys else "[]"
        try:
            parsed = json.loads(raw_ids or "[]")
        except (TypeError, json.JSONDecodeError):
            parsed = []
        author_ids = []
        for value in parsed:
            try:
                author_id = int(value)
            except (TypeError, ValueError):
                continue
            if author_id and author_id not in author_ids:
                author_ids.append(author_id)
        return cls(
            id=row["id"],
            guild_id=row["guild_id"],
            content=row["content"],
            author_id=row["author_id"],
            channel_id=row["channel_id"],
            message_id=row["message_id"],
            added_by=row["added_by"],
            created_at=row["created_at"],
            saved_at=row["saved_at"],
            reactions_snapshot=row["reactions_snapshot"],
            author_display=row["author_display"] if "author_display" in keys else None,
            posted_channel_id=row["posted_channel_id"] if "posted_channel_id" in keys else None,
            posted_message_id=row["posted_message_id"] if "posted_message_id" in keys else None,
            number=int(number) if number else row["id"],
            author_ids=author_ids,
        )


@dataclass(slots=True)
class BirthdayStarGrant:
    guild_id: int
    user_id: int
    hidden_role_ids: str = "[]"
    granted_on: str | None = None

    @classmethod
    def from_row(cls, row: Any) -> BirthdayStarGrant:
        return cls(
            guild_id=row["guild_id"],
            user_id=row["user_id"],
            hidden_role_ids=row["hidden_role_ids"] or "[]",
            granted_on=row["granted_on"],
        )


@dataclass(slots=True)
class CustomRole:
    id: int
    guild_id: int
    role_id: int
    owner_id: int | None
    kind: str
    rgb_enabled: bool
    rgb_speed: float
    rgb_hue: float

    @classmethod
    def from_row(cls, row: Any) -> CustomRole:
        return cls(
            id=row["id"],
            guild_id=row["guild_id"],
            role_id=row["role_id"],
            owner_id=row["owner_id"],
            kind=row["kind"],
            rgb_enabled=bool(row["rgb_enabled"]),
            rgb_speed=float(row["rgb_speed"]),
            rgb_hue=float(row["rgb_hue"]),
        )


@dataclass(slots=True)
class Festival:
    id: int
    guild_id: int
    number: int
    starts_at: str
    channel_id: int | None
    message_id: int | None
    winner_user_id: int | None
    winner_film: str | None
    status: str
    reminder_sent: bool = False

    @classmethod
    def from_row(cls, row: Any) -> Festival:
        keys = _row_keys(row)
        return cls(
            id=row["id"],
            guild_id=row["guild_id"],
            number=row["number"],
            starts_at=row["starts_at"],
            channel_id=row["channel_id"],
            message_id=row["message_id"],
            winner_user_id=row["winner_user_id"],
            winner_film=row["winner_film"],
            status=row["status"],
            reminder_sent=bool(row["reminder_sent"]) if "reminder_sent" in keys else False,
        )


@dataclass(slots=True)
class FestivalFilm:
    festival_id: int
    user_id: int
    title: str
    image_url: str | None = None
    age_rating: str | None = None
    runtime_minutes: int | None = None

    @classmethod
    def from_row(cls, row: Any) -> FestivalFilm:
        keys = _row_keys(row)
        runtime = row["runtime_minutes"] if "runtime_minutes" in keys else None
        return cls(
            festival_id=row["festival_id"],
            user_id=row["user_id"],
            title=row["title"],
            image_url=row["image_url"] if "image_url" in keys else None,
            age_rating=row["age_rating"] if "age_rating" in keys else None,
            runtime_minutes=int(runtime) if runtime else None,
        )


@dataclass(slots=True)
class FestivalRatingLog:
    id: int
    festival_id: int
    user_id: int
    score: int
    created_at: str

    @classmethod
    def from_row(cls, row: Any) -> FestivalRatingLog:
        return cls(
            id=row["id"],
            festival_id=row["festival_id"],
            user_id=row["user_id"],
            score=row["score"],
            created_at=row["created_at"],
        )


@dataclass(slots=True)
class FestivalVoiceStats:
    user_id: int
    total_seconds: int
    max_continuous_seconds: int


@dataclass(slots=True)
class TgChannel:
    id: int
    guild_id: int
    user_id: int
    number: int
    title: str
    url: str
    image_url: str | None = None
    description: str | None = None
    telegram_chat_id: int | None = None

    @classmethod
    def from_row(cls, row: Any) -> TgChannel:
        keys = _row_keys(row)
        chat_id = row["telegram_chat_id"] if "telegram_chat_id" in keys else None
        return cls(
            id=row["id"],
            guild_id=row["guild_id"],
            user_id=row["user_id"],
            number=row["number"],
            title=row["title"],
            url=row["url"],
            image_url=row["image_url"] if "image_url" in keys else None,
            description=row["description"] if "description" in keys else None,
            telegram_chat_id=int(chat_id) if chat_id is not None else None,
        )


# Columns that /config may update (whitelist).
GUILD_CONFIG_FIELDS: frozenset[str] = frozenset(
    {
        "timezone",
        "birthday_channel_id",
        "events_channel_id",
        "quotes_channel_id",
        "fest_channel_id",
        "tgk_channel_id",
        "santa_channel_id",
        "statistics_enabled",
        "personal_roles_enabled",
        "rgb_enabled",
        "birthday_announce_time",
        "birthday_reminder_days",
        "event_reminder_minutes",
        "rgb_interval_seconds",
        "birthday_star_role_id",
        "fest_staff_role_id",
        "fest_ping_role_id",
        "config_role_id",
        "fest_reminder_minutes",
        "fest_presence_check",
        "tarot_reset_minutes",
        "tarot_show_meaning",
        "events_public",
        "fest_public",
        "voice_chat_transcripts",
        "voice_listen_channel_id",
        "voice_announce_channel_id",
        "tgk_board_message_id",
        "tgk_board_message_ids",
        "tgk_list_role_id",
    }
)


@dataclass(slots=True)
class SantaEvent:
    id: int
    guild_id: int
    number: int
    channel_id: int | None
    message_id: int | None
    drawn: bool
    created_at: str | None = None

    @classmethod
    def from_row(cls, row: Any) -> SantaEvent:
        return cls(
            id=row["id"],
            guild_id=row["guild_id"],
            number=int(row["number"]),
            channel_id=row["channel_id"],
            message_id=row["message_id"],
            drawn=bool(row["drawn"]),
            created_at=row["created_at"] if "created_at" in row.keys() else None,
        )


@dataclass(slots=True)
class SantaEntry:
    event_id: int
    user_id: int
    address: str
    wishlist_url: str
    updated_at: str | None = None

    @classmethod
    def from_row(cls, row: Any) -> SantaEntry:
        return cls(
            event_id=row["event_id"],
            user_id=row["user_id"],
            address=row["address"],
            wishlist_url=row["wishlist_url"],
            updated_at=row["updated_at"] if "updated_at" in row.keys() else None,
        )


@dataclass(slots=True)
class SantaAssignment:
    event_id: int
    giver_id: int
    receiver_id: int

    @classmethod
    def from_row(cls, row: Any) -> SantaAssignment:
        return cls(
            event_id=row["event_id"],
            giver_id=row["giver_id"],
            receiver_id=row["receiver_id"],
        )


@dataclass(slots=True)
class VoiceSnippet:
    id: int
    guild_id: int
    user_id: int
    text: str
    created_at: str
    processed: bool = False

    @classmethod
    def from_row(cls, row: Any) -> VoiceSnippet:
        return cls(
            id=row["id"],
            guild_id=row["guild_id"],
            user_id=row["user_id"],
            text=row["text"],
            created_at=row["created_at"],
            processed=bool(row["processed"]),
        )


@dataclass(slots=True)
class DailyTextLog:
    id: int
    guild_id: int
    user_id: int
    channel_id: int
    source: str
    text: str
    day: str
    created_at: str

    @classmethod
    def from_row(cls, row: Any) -> DailyTextLog:
        return cls(
            id=row["id"],
            guild_id=row["guild_id"],
            user_id=row["user_id"],
            channel_id=int(row["channel_id"] or 0),
            source=row["source"],
            text=row["text"],
            day=row["day"],
            created_at=row["created_at"],
        )


@dataclass(slots=True)
class VoiceDossierEntry:
    id: int
    guild_id: int
    user_id: int
    fact: str
    source_date: str
    created_at: str | None = None

    @classmethod
    def from_row(cls, row: Any) -> VoiceDossierEntry:
        return cls(
            id=row["id"],
            guild_id=row["guild_id"],
            user_id=row["user_id"],
            fact=row["fact"],
            source_date=row["source_date"],
            created_at=row["created_at"] if "created_at" in row.keys() else None,
        )
