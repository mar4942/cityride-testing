# CityRide — Testing (Einsendeaufgabe TST-E1)

Praktische Testerfahrung an einem selbst gewählten Projekt (CityRide-Umfeld).
Sprache: Python. Getestet mit pytest; Mocking über unittest.mock.

## Abgabe-Übersicht

### A1 — Unit-Tests inkl. Exception
Unit-Tests für eigenen Code (Preisrechner mit Rabattlogik), darunter ein Test,
der eine Exception prüft (ungültiger Prozentwert -> ValueError).
- Code: `src/cart/preis.py`
- Tests: `tests/test_preis.py`

### A2 — TDD Shopping Cart (Git-History)
Ein Warenkorb, entwickelt im TDD-Modus. Bewertet wird der Weg: pro Feature die
Folge red -> green -> refactor als einzelne Commits mit Zeitstempeln.
Umgesetzte Grundfunktionen: Artikel hinzufügen, Gesamtsumme, Artikel entfernen
(inkl. Exception bei nicht vorhandenem Artikel).
- Code: `src/cart/cart.py`
- Tests: `tests/test_cart.py`
- Nachweis: die vollständige Git-History dieses Repos (`git log --oneline`)

### A3 — Mocking
Anwendungsfall mit einer gemockten "unangenehmen" Abhängigkeit: die Systemuhr.
Ein zeitabhängiger Happy-Hour-Rabatt (14–15 Uhr, 20 %) wird getestet, indem die
Uhr durch einen Mock ersetzt wird — dadurch sind beide Fälle (Happy Hour /
außerhalb) deterministisch prüfbar.
- Code: `src/cart/rabatt.py`
- Tests: `tests/test_rabatt.py`
- Begründung: `A3-mocking.md`

(Variante A4 Mutation Testing wurde nicht gewählt.)

## Ausführen

    python -m venv .venv
    .venv\Scripts\activate          # Windows
    pip install pytest
    pytest -q

## Projektstruktur

    src/cart/    -> Produktivcode (preis, cart, rabatt)
    tests/       -> pytest-Tests (test_preis, test_cart, test_rabatt)
    A3-mocking.md -> Begründung der Mock-Wahl