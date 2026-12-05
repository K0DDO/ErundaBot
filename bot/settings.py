"""Runtime settings from environment."""

from __future__ import annotations

import os

# Discord snowflake of @k0ddo — required for owner-only ACL.
OWNER_USER_ID = int(os.getenv("OWNER_USER_ID", "0") or "0")
# Ерундульки: soundboard + festival numbering continues from 29.
HOME_GUILD_ID = int(
    os.getenv("HOME_GUILD_ID", "1497627892589531202") or "1497627892589531202"
)
# Owner DM when VPS root used space reaches this many GiB (30G disk → ~5G free).
DISK_ALERT_USED_GIB = float(os.getenv("DISK_ALERT_USED_GIB", "25") or "25")
DISK_ALERT_PATH = os.getenv("DISK_ALERT_PATH", "/") or "/"


def is_home_guild(guild_id: int) -> bool:
    return int(guild_id) == HOME_GUILD_ID
