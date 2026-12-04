"""Deprecated compatibility module; import from `dragino_lorawan` instead.

Will be removed in a future minor release.
"""

from .devices.cpl03lb.decode import decode_cpl03lb
from .devices.ldds75.decode import decode_ldds75
from .devices.lds02.decode import LDS02_MODE, LDS02_STATUS_MASK, decode_lds02
from .devices.lht52.decode import LHT52_MODEL, decode_lht52
from .devices.lht65.decode import decode_lht65
from .devices.lht65n.decode import LHT65N_MODEL, decode_lht65n
from .devices.lse01.decode import decode_lse01
from .devices.lt22222.decode import CHANNELS, decode_lt22222
from .devices.lwl02.decode import LWL02_MODE, LWL02_STATUS_MASK, decode_lwl02

__all__ = [
    "CHANNELS",
    "LDS02_MODE",
    "LDS02_STATUS_MASK",
    "LHT52_MODEL",
    "LHT65N_MODEL",
    "LWL02_MODE",
    "LWL02_STATUS_MASK",
    "decode_cpl03lb",
    "decode_ldds75",
    "decode_lds02",
    "decode_lht52",
    "decode_lht65",
    "decode_lht65n",
    "decode_lse01",
    "decode_lt22222",
    "decode_lwl02",
]
