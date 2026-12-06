import pytest

from main import bagi, kali, kurang, tambah


def test_tambah():
    assert tambah(1, 2) == 3
    assert tambah(-1, 5) == 4


def test_kurang():
    assert kurang(5, 3) == 2
    assert kurang(0, 4) == -4


def test_kali():
    assert kali(3, 4) == 12
    assert kali(5, 0) == 0


def test_bagi():
    assert bagi(10, 2) == 5


def test_bagi_nol():
    with pytest.raises(ValueError):
        bagi(10, 0)
