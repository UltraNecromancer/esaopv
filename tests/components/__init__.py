# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Test components (ADR 0007, Test components), named by import path in run configs.

They have no runtime dependency on pytest and none on test cases or fixtures in
`tests/`, enforced by an import-linter contract, so moving them to
`src/windtunnel/testing/` later is a pure file move.
"""
