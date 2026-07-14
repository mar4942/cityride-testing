from cart.cart import ShoppingCart

def test_artikel_hinzufuegen_erhoeht_anzahl():
    c = ShoppingCart()
    c.hinzufuegen("Apfel", 100)
    assert c.anzahl() == 1

def test_gesamtsumme():
    c = ShoppingCart()
    c.hinzufuegen("Apfel", 100)
    c.hinzufuegen("Brot", 250)
    assert c.summe() == 350

import pytest

def test_entfernen_nicht_vorhanden_wirft_exception():
    c = ShoppingCart()
    with pytest.raises(KeyError):
        c.entfernen("Milch")