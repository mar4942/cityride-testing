from datetime import datetime
from unittest.mock import Mock
from cart.rabatt import HappyHourRabatt

def test_happy_hour_gibt_rabatt():
    # Mock-Uhr, die 14:30 Uhr vortäuscht -> Happy Hour
    fake_uhr = Mock(return_value=datetime(2025, 1, 1, 14, 30))
    rabatt = HappyHourRabatt(uhr=fake_uhr)
    assert rabatt.preis_mit_rabatt(1000) == 800   # 20% Rabatt

def test_ausserhalb_happy_hour_kein_rabatt():
    # Mock-Uhr, die 10:00 Uhr vortäuscht -> keine Happy Hour
    fake_uhr = Mock(return_value=datetime(2025, 1, 1, 10, 0))
    rabatt = HappyHourRabatt(uhr=fake_uhr)
    assert rabatt.preis_mit_rabatt(1000) == 1000  # kein Rabatt

def test_uhr_wird_aufgerufen():
    # verifiziert die Interaktion: die Zeit-Abhängigkeit wird benutzt
    fake_uhr = Mock(return_value=datetime(2025, 1, 1, 14, 30))
    rabatt = HappyHourRabatt(uhr=fake_uhr)
    rabatt.ist_happy_hour()
    fake_uhr.assert_called()   # wurde die Uhr überhaupt abgefragt?