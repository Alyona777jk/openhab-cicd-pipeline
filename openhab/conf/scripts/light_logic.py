def should_turn_on_light(lux: float, is_currently_on: bool, threshold: float = 50.0) -> bool:
    """Визначає, чи потрібно вмикати світло на основі рівня освітленості."""
    if lux < 0:
        raise ValueError("Рівень освітленості не може бути від'ємним")
    return lux < threshold and not is_currently_on
