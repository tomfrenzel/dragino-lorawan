"""Deprecated compatibility module; import from `dragino_lorawan` instead.

Will be removed in a future minor release.
"""

from .device import VENDOR_ID
from .devices.contact import ContactDevice
from .devices.cpl03lb.model import CPL03LB
from .devices.ldds75.model import LDDS75
from .devices.lds02.model import LDS02
from .devices.lht52.model import LHT52
from .devices.lht65.model import LHT65
from .devices.lht65n.model import LHT65N
from .devices.lse01.model import LSE01
from .devices.lt22222.model import LT22222
from .devices.lwl02.model import LWL02

__all__ = [
    "CPL03LB",
    "LDDS75",
    "LDS02",
    "LHT52",
    "LHT65",
    "LHT65N",
    "LSE01",
    "LT22222",
    "LWL02",
    "VENDOR_ID",
    "ContactDevice",
]
