"""Enum helpers for CAG attribute IDs."""

from enum import EnumMeta
import warnings


class KeywordFriendlyEnumMeta(EnumMeta):
    """Allow (temporarily) legacy single-keyword constructor calls for Enum IDs."""

    def __call__(cls, *args, **kwargs):
        if kwargs and not args and len(kwargs) == 1:
            keyword_name = next(iter(kwargs))
            warnings.warn(
                (
                    f"{cls.__name__} keyword constructor '{keyword_name}=' is deprecated; "
                    f"use positional construction like {cls.__name__}(<id>) instead."
                ),
                DeprecationWarning,
                stacklevel=2,
            )
            args = (next(iter(kwargs.values())),)
            kwargs = {}
        return super().__call__(*args, **kwargs)
