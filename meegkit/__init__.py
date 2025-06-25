"""M/EEG denoising utilities in python."""
__version__ = "0.1.9"

from . import asr, cca, detrend, dss, lof, phase, ress, sns, star, tspca, utils

try:
    from . import trca
except ImportError:
    trca = None  # Or skip adding it to __all__

__all__ = ["asr", "cca", "detrend", "dss", "lof", "phase", "ress", "sns", "star",
           "tspca", "utils"]