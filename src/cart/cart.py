class ShoppingCart:
    def __init__(self):
        self._artikel = []
    def hinzufuegen(self, name, preis):
        self._artikel.append((name, preis))
    def anzahl(self): #Grün
        return len(self._artikel)
    def summe(self):
        return sum(preis for _, preis in self._artikel)
    def entfernen(self, name):
        # sucht den Artikel und entfernt ihn; wirft KeyError, wenn nicht vorhanden
        for i, (n, _) in enumerate(self._artikel):
            if n == name:
                del self._artikel[i]
                return
        raise KeyError(f"Artikel '{name}' nicht im Warenkorb")