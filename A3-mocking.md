# A3 – Mocking: Begründung

Gemockt wurde die Systemuhr (`datetime.now`), von der der Happy-Hour-Rabatt
abhängt. Ohne Mock wäre das Testergebnis nicht deterministisch – derselbe Test
würde je nach realer Uhrzeit mal bestehen und mal fehlschlagen, was einen
zuverlässigen, jederzeit wiederholbaren Test unmöglich macht. Durch das
Einschleusen einer festen Uhrzeit (14:30 bzw. 10:00) lassen sich beide
Fälle Happy Hour und außerhalb gezielt und reproduzierbar prüfen.

Zeit ist eine klassische "unangenehme" Abhängigkeit (wie Netzwerk, Zufall
oder DB): extern, nicht kontrollierbar und veränderlich. Genau solche
Abhängigkeiten mockt man, um die eigene Logik isoliert zu testen.