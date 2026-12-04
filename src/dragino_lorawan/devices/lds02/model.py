"""LDS02 device model."""

from typing import ClassVar

from ...device import VENDOR_ID, DecoderProtocol
from ..contact import ContactDevice
from .decode import LDS02_MODE, LDS02_STATUS_MASK


class LDS02(ContactDevice):
    """Door sensor."""

    identifiers = {
        "tts": ("dragino", "lds02"),
        "chirpstack": (VENDOR_ID, "55deef19-c13c-4b69-a10d-2e89f6398a02"),
    }
    model_name = "LDS02"
    mode = LDS02_MODE
    status_mask = LDS02_STATUS_MASK
    _protocol: ClassVar[DecoderProtocol] = "lds02"
