# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""`windtunnel.components.strategy`, ADR 0008 row "Components".

See docs/adr/0008-architecture.md
"""

from windtunnel.components.strategy.pairs_trading import PairsTrading
from windtunnel.components.strategy.residual_pairs_trading import ResidualPairsTrading

__all__ = ["PairsTrading", "ResidualPairsTrading"]
