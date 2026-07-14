class Preisrechner:
    def rabatt(self, betrag: int, prozent: int) -> int:
        if prozent < 0 or prozent > 100:
            raise ValueError("Prozent muss zwischen 0 und 100 liegen")
        return betrag - (betrag * prozent) // 100