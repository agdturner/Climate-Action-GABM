"""Compatibility shim for renamed trait vocabulary module.

Prefer importing from :mod:`cag.abm.attributes.trait`.
This shim is temporary and kept for backward compatibility.
"""

from cag.abm.attributes.trait import *  # noqa: F401,F403
