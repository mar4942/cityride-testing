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