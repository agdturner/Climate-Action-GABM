"""Enum helpers for CAG attribute IDs."""

from enum import EnumMeta


class KeywordFriendlyEnumMeta(EnumMeta):
    """Allow legacy single-keyword constructor calls for Enum-backed IDs."""

    def __call__(cls, *args, **kwargs):
        if kwargs and not args and len(kwargs) == 1:
            args = (next(iter(kwargs.values())),)
            kwargs = {}
        return super().__call__(*args, **kwargs)
