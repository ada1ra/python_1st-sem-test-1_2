from src.checksum import modulo_11_checksum
import pytest

def test_good():
    assert modulo_11_checksum("0-306-40615-2")

def test_bad():
    assert not modulo_11_checksum("2-266-11156-3")

def test_with_x():
    assert modulo_11_checksum("0-9752298-0-X")

def test_non_string():
    with pytest.raises(TypeError):
        modulo_11_checksum(123)

def test_short_string():
    with pytest.raises(ValueError):
        modulo_11_checksum("123")

def test_x_in_wrong_position():
    with pytest.raises(ValueError):
        modulo_11_checksum("X306406152")
