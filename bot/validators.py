VALID_SIDES = {"BUY", "SELL"}
VALID_TYPES = {"MARKET", "LIMIT", "STOP"}


def validate_symbol(v: str) -> str:
    s = v.upper().strip()
    if not s.isalnum() or len(s) < 4:
        raise ValueError(f"Invalid symbol '{v}'")
    return s


def validate_side(v: str) -> str:
    s = v.upper().strip()
    if s not in VALID_SIDES:
        raise ValueError(f"side must be BUY or SELL, got '{v}'")
    return s


def validate_order_type(v: str) -> str:
    t = v.upper().strip()
    if t not in VALID_TYPES:
        raise ValueError(f"order_type must be MARKET, LIMIT, or STOP, got '{v}'")
    return t


def validate_positive_float(v, name: str) -> float:
    try:
        f = float(v)
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be a number, got '{v}'")
    if f <= 0:
        raise ValueError(f"{name} must be > 0")
    return f
