"""Basic unit conversion."""

_LENGTH = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "inch": 0.0254,
    "ft": 0.3048,
    "mile": 1609.344,
}


def convert_length(value: float, source: str, target: str) -> float:
    try:
        return value * _LENGTH[source] / _LENGTH[target]
    except KeyError as exc:
        raise ValueError("Unsupported length unit.") from exc


def convert_temperature(value: float, source: str, target: str) -> float:
    if source == target and source in {"C", "F", "K"}:
        return value

    if source == "C":
        kelvin = value + 273.15
    elif source == "F":
        kelvin = (value - 32) * 5 / 9 + 273.15
    elif source == "K":
        kelvin = value
    else:
        raise ValueError("Unsupported temperature unit.")

    if target == "C":
        return kelvin - 273.15
    if target == "F":
        return (kelvin - 273.15) * 9 / 5 + 32
    if target == "K":
        return kelvin

    raise ValueError("Unsupported temperature unit.")
