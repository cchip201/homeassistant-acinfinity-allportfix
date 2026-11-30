import pytest
from homeassistant.components.number.const import DEVICE_CLASS_UNITS

from custom_components.ac_infinity.number import (
    CONTROLLER_DESCRIPTIONS,
    DEVICE_DESCRIPTIONS,
)


# Home Assistant warns about a number entity whose unit is not valid for its device class and stops
# accepting it in 2027.5 (seen 2026-11-30 on the sunrise/sunset minutes entities, native unit None).
@pytest.mark.parametrize(
    "description",
    [*CONTROLLER_DESCRIPTIONS, *DEVICE_DESCRIPTIONS],
    ids=lambda d: str(d.key),
)
def test_unit_is_valid_for_device_class(description):
    if description.device_class is None:
        return
    allowed = DEVICE_CLASS_UNITS.get(description.device_class)
    assert allowed is not None, f"{description.key}: no unit table for {description.device_class}"
    assert description.native_unit_of_measurement in allowed, (
        f"{description.key}: unit {description.native_unit_of_measurement!r} "
        f"is not valid for {description.device_class}"
    )
