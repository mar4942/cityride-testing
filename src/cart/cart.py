class ShoppingCart:
    def __init__(self):
        self._artikel = []
    def hinzufuegen(self, name, preis):
        self._artikel.append((name, preis))
    def anzahl(self):
        return len(self._artikel)
    def summe(self):
        return sum(preis for _, preis in self._artikel)