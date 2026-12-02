# Best Buy Store Engine

Eine objektorientierte Konsolenanwendung in Python zum Verwalten eines Technikgeschäfts („Best Buy“), inklusive Lagerbestand, Produktstatus und interaktiver Bestellabwicklung.

## Projektstruktur

* `products.py` – Enthält die Klasse `Product` mit Preis-, Mengen- und Statuslogik (`activate`, `deactivate`, `buy`, `show` sowie Eingabevalidierung).
* `store.py` – Enthält die Klasse `Store`, die mehrere `Product`-Instanzen verwaltet (`add_product`, `remove_product`, `get_total_quantity`, `get_all_products`, `order`).
* `main.py` – Startet das Standard-Inventar und bietet ein interaktives CLI-Menü zum Auflisten von Produkten, Anzeigen der Gesamtmenge und Aufgeben von Bestellungen.

## Voraussetzungen

* Python 3.x (keine externen Drittanbieter-Pakete erforderlich)

## Starten der Anwendung

Repository klonen und in den Projektordner wechseln:

```bash
git clone https://github.com/maksschmidt86-spec/bestbuy.git
cd bestbuy
```

Anschließend die Benutzeroberfläche starten:

```bash
python3 main.py
```

## Menüfunktionen

Beim Start öffnet sich das Store-Menü mit folgenden Optionen:

1. **List all products in store** – Zeigt alle aktuell aktiven Produkte mit Name, Preis und Lagerbestand an.
2. **Show total amount in store** – Gibt die Gesamtzahl aller vorrätigen Artikel aus.
3. **Make an order** – Erlaubt das Hinzufügen mehrerer Produkte samt gewünschter Menge in eine Bestellung und berechnet den Gesamtpreis.
4. **Quit** – Beendet das Programm.

## Workflow & Qualitätscheck

Das Projekt wurde schrittweise über Git und GitHub entwickelt und mit `pylint` überprüft:

```bash
pylint --disable=W0311,W1514,C0114 main.py products.py store.py
```