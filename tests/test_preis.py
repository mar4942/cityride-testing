import pytest
from cart.preis import Preisrechner

def test_rabatt_10_prozent():
    assert Preisrechner().rabatt(1000, 10) == 900

def test_rabatt_0_prozent():
    assert Preisrechner().rabatt(1000, 0) == 1000

def test_ungueltiger_prozent_wirft_exception():   # Exception-Test
    with pytest.raises(ValueError):
        Preisrechner().rabatt(1000, 150)