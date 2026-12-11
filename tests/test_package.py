# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Smoke test for the package layout."""

import windtunnel


def test_package_is_importable() -> None:
    assert windtunnel.__name__ == "windtunnel"
