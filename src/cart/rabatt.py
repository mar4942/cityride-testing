from datetime import datetime

class HappyHourRabatt:
    def __init__(self, uhr=datetime.now):
        # "uhr" ist die Abhängigkeit zur echten Zeit.
        # Standard: die echte Uhr. Im Test wird sie durch einen Mock ersetzt.
        self._uhr = uhr

    def ist_happy_hour(self) -> bool:
        stunde = self._uhr().hour
        return 14 <= stunde < 15

    def preis_mit_rabatt(self, summe: int) -> int:
        if self.ist_happy_hour():
            return summe - (summe * 20) // 100   # 20% Rabatt
        return summe