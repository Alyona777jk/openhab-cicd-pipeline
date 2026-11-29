import pytest
from light_logic import should_turn_on_light


def test_turn_on_when_dark():
    assert should_turn_on_light(lux=20.0, is_currently_on=False) is True


def test_do_not_retrigger_if_already_on():
    # Регресійний тест: запобігаємо спаму команд у MQTT, якщо світло вже увімкнено
    assert should_turn_on_light(lux=10.0, is_currently_on=True) is False


def test_do_not_turn_on_when_bright():
    assert should_turn_on_light(lux=150.0, is_currently_on=False) is False


def test_invalid_negative_lux():
    with pytest.raises(ValueError):
        should_turn_on_light(lux=-5.0, is_currently_on=False)
