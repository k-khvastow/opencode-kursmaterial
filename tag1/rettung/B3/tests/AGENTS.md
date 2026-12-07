# tests/: gilt für Tests
- Jeder Fix startet mit einem roten Test, der den Fehler zeigt.
- Erwartete Werte kommen aus `docs/richtlinien/`, nie aus der aktuellen Ausgabe des Codes.
- Testdaten synthetisch über `tests/conftest.py`, nie aus `data/`.
