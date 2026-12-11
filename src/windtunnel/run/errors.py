# free signals: https://194-242-56-10.sslip.io/m/gh
"""The Run layer's error, shared by Run and the data root resolution."""


class RunError(RuntimeError):
    """Run refuses or cannot complete a run; no run result is left."""
