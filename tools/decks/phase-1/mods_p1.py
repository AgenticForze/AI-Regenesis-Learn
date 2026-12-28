"""Phase 1 deck modules (collected by deck.py)."""
from p1_a import MODULES_A, TITLE_VIZ  # noqa: F401
try:
    from p1_b import MODULES_B  # noqa: F401
except ModuleNotFoundError:
    pass
try:
    from p1_c import MODULES_C  # noqa: F401
except ModuleNotFoundError:
    pass
