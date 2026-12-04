"""LHT65N device model."""

from typing import ClassVar

from ...device import VENDOR_ID, DecoderProtocol
from ..lht65.model import LHT65


class LHT65N(LHT65):
    """Successor of the LHT65 with TMP117 and SHT31 probes and status reports."""

    identifiers = {
        "chirpstack": (VENDOR_ID, "f60ee224-4023-4574-8bcc-45e237c4c02b"),
    }
    model_name = "LHT65N"
    _protocol: ClassVar[DecoderProtocol] = "lht65n"
    _ports = (2, 5)

    @property
    def external_humidity(self) -> float | None:
        """External SHT31 probe relative humidity in percent."""
        return self._float("external_humidity")

    @property
    def firmware_version(self) -> str | None:
        """Firmware version from the device-status report."""
        return self._str("firmware_version", metadata=True)

    async def async_request_device_status(self) -> None:
        """Queue a device-information request for the next receive window."""
        await self.async_send_downlink(data=b"\x26\x01", f_port=2, wait_for_ack=False)
