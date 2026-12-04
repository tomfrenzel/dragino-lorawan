"""LHT52 device model."""

from typing import ClassVar

from ...device import DecoderProtocol, DraginoDevice


class LHT52(DraginoDevice):
    """Indoor temperature and humidity sensor with an optional DS18B20 probe."""

    identifiers = {"tts": ("dragino", "lht52")}
    model_name = "LHT52"
    _protocol: ClassVar[DecoderProtocol] = "lht52"
    _ports = (2, 5)

    @property
    def temperature(self) -> float | None:
        """Internal temperature in degrees Celsius."""
        return self._float("temperature")

    @property
    def humidity(self) -> float | None:
        """Relative humidity in percent."""
        return self._float("humidity")

    @property
    def external_temperature(self) -> float | None:
        """External probe temperature in degrees Celsius."""
        return self._float("external_temperature")

    @property
    def external_sensor_disconnected(self) -> bool | None:
        """Whether the external probe is disconnected."""
        return self._bool("external_sensor_disconnected")

    @property
    def battery_voltage(self) -> float | None:
        """Battery voltage in volts, from the periodic status report."""
        return self._float("battery_voltage")

    @property
    def firmware_version(self) -> str | None:
        """Firmware version from the device-status report."""
        return self._str("firmware_version", metadata=True)
