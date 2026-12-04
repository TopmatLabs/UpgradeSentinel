"""Native Python bindings for upgrade-sentinel.

Example
-------
>>> import upgrade_sentinel as sentinel
>>> with open("old.wasm", "rb") as f:
...     old_wasm = f.read()
>>> with open("new.wasm", "rb") as f:
...     new_wasm = f.read()
>>> report = sentinel.compare_bytes(old_wasm, new_wasm)
>>> report["is_safe"]
True

Every comparison returns a plain ``dict`` matching the CLI's
``--format json`` report shape (see ``docs/`` in the main repository for
the full schema, or call ``upgrade_sentinel.report_schema()``
once that's wired up in a later pass). Failures raise `UpgradeSentinelError`,
never a bare string.
"""

from ._native import UpgradeSentinelError, compare_bytes, compare_files, engine_version

__all__ = [
    "UpgradeSentinelError",
    "compare_bytes",
    "compare_files",
    "engine_version",
    "__version__",
]

__version__ = "0.1.0"
