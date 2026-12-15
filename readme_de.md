# Python RSS-Leser

> Version: 1.0.0

RSS-Abonnement-Leser (GUI), geschrieben in Python mit dem feedparser-Modul.

**Deutsch**(dieses Dokument) | [English](readme.md) | [Español](readme_es.md) | [Français](readme_fr.md) | [Italiano](readme_it.md) | [日本語](readme_ja.md) | [한국어](readme_ko.md) | [Português](readme_pt.md) | [Tiếng Việt](readme_vi.md) | [简体中文](readme_zh.md) | [繁體中文](readme_zh_TW.md)

## Funktionen

- Abonnieren mehrerer RSS-Feeds
- Gleichzeitiges Abrufen von Artikeln für mehr Effizienz
- Anzeige relativer Zeiten (z. B. „vor 3 Tagen", „vor 2 Stunden")
- Unterstützung mehrerer Zeitformate (RFC 2822, ISO 8601 usw.)
- Grafische Oberfläche (GUI) mit Hinzufügen/Löschen von Feeds und Abrufen auf Anfrage
- Lokaler Cache der Abruf-Ergebnisse, cache-Dauer konfigurierbar (1/2/3/5/10/24 Stunden)
- **Ruft nie automatisch ab**: Wenn der Cache abläuft, wird nur „Cache abgelaufen. Klicken Sie auf Aktualisieren zum Aktualisieren." angezeigt — der Benutzer muss auf Aktualisieren klicken, um neu abzurufen
- Lesestatus wird lokal gespeichert und übersteht Neustarts
- Die obere Werkzeugleiste zentralisiert die Konfiguration: Zeitraum der Artikel (letzte N Tage), Gleichzeitigkeit, Anfrage-Timeout, cache-Dauer
- Änderung des Zeitraums / der cache-Dauer filtert und rendert nur lokal neu, ohne Netzwerkanfragen
- Beim Abrufen werden immer die letzten 7 Tage der Artikel behalten (Abruffenster getrennt von angezeigten Tagen), beim Wechsel der angezeigten Tage wirkt das sofort
- Ein Artikel in der Liste wird beim Auswählen als gelesen markiert (Schreibungen werden entprellt)
- Artikel mit nicht analysierbaren Datumsangaben werden nicht stillschweigend ausgeblendet
- Schalter „Nur ungelesen" in der Leiste; jeder Feed im linken Panel zeigt eine ungelesenen-Zählung (z. B. `example.com (3)`)
- Fehlgeschlagene Feeds werden im linken Panel rot hervorgehoben, mit Fehlzahl in der Statusleiste
- Fehlprotokolle werden persistiert (Fehlermeldung / Zeit / aufeinanderfolgende Anzahl) und nach Neustart sichtbar; das Menü „Fehler beim Abrufen" zeigt Details; Protokolle werden automatisch gelöscht, sobald ein Feed sich erholt
- „Feed aktualisieren" im linken Panel: aktualisiert nur den ausgewählten Feed, ohne die anderen zu berühren
- Menü „Gelesenes löschen": leert die Menge der Gelesenen, damit alle Artikel wieder als ungelesen angezeigt werden
- Oberflächensprache unter 11: vereinfachtes/traditionelles Chinesisch, Englisch, Japanisch, Koreanisch, Spanisch, Portugiesisch, Französisch, Deutsch, Italienisch und Vietnamesisch (Dropdown in der Leiste; beim ersten Start automatisch aus dem System-locale erkannt, dann in config.json gespeichert)

## Internationalisierung (i18n)

Die Oberfläche unterstützt standardmäßig 11 Sprachen, umschaltbar über den Dropdown in der Leiste. Die Sprache wird beim ersten Start automatisch aus dem System-locale erkannt und in `config.json` (Feld `language`) gespeichert.

| Sprache | Dokumentation |
|---|---|
| **Deutsch (`de_DE`)** | **Deutsch**(dieses Dokument) |
| English (`en_US`) | [English](readme.md) |
| Español (`es_ES`) | [Español](readme_es.md) |
| Français (`fr_FR`) | [Français](readme_fr.md) |
| Italiano (`it_IT`) | [Italiano](readme_it.md) |
| 日本語 (`ja_JP`) | [日本語](readme_ja.md) |
| 한국어 (`ko_KR`) | [한국어](readme_ko.md) |
| Português (`pt_BR`) | [Português](readme_pt.md) |
| Tiếng Việt (`vi_VN`) | [Tiếng Việt](readme_vi.md) |
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md) |
| 繁體中文 (`zh_TW`) | [繁體中文](readme_zh_TW.md) |

Fehlende Übersetzungsschlüsseln fallen auf vereinfachtes Chinesisch und dann Englisch zurück, daher bringen teilweise Übersetzungen die App nie zum Absturz. Neue Übersetzungen willkommen — siehe Beitragen unten.

## Screenshot

![gui](gui.webp)

## Lokales Ausführen

> Die folgenden Schritte können direkt an einen KI-Agenten übergeben werden: Umgebung prüfen → Abhängigkeiten installieren → prüfen.

**Voraussetzungen**

- Python 3.8+ (prüfen mit `python3 --version`)
- pip verfügbar (prüfen mit `pip --version`)

**Installationsschritte**

```bash
# 1. Repository klonen
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. Abhängigkeiten installieren
pip install -r requirements.txt
```

**Prüfliste des Agenten** (jeden Schritt bestätigen, dann weiter):

- [ ] `python3 --version` läuft
- [ ] `pip install -r requirements.txt` ohne Fehler (installiert feedparser, requests)
- [ ] `python3 -c "import feedparser, requests"` ohne Fehler
- [ ] `python3 gui.py` startet: Das Fenster öffnet sich (beim ersten Lauf wird `config.json` mit dem Blog des Autors als Standardfeed angelegt)

**Häufige Probleme**:

- Langsamer pip: `-i https://pypi.tuna.tsinghua.edu.cn/simple` hinzufügen (China-Spiegel)
- tkinter fehlend (Linux): `sudo apt install python3-tk`
- Nach dem ersten Lauf den Menschen daran erinnern: auf „Aktualisieren" klicken, um Artikel abzurufen, und eigene Feeds über „＋ Hinzufügen" im linken Panel abonnieren

### Das Programm starten

```bash
  python gui.py
```

Oder einfach per Doppelklick auf einen Startskript (wechselt automatisch in das Projektverzeichnis; Name und Endung an das System angepasst):

- Windows: `rss-Windows.bat` doppelklicken
- macOS: `rss-Mac.command` doppelklicken
- Linux: `rss-Linux.sh` doppelklicken (berechtigt)

## Verwendung

1. Beim ersten Lauf wird `config.json` automatisch angelegt (Standardfeeds enthalten den Blog des Autors https://www.suiyan.cc/feed.xml)
2. Danach eigene RSS-Feeds über „＋ Hinzufügen" im linken Panel hinzufügen/löschen; die Konfiguration speichert automatisch in `config.json` (lokale Datei, nicht versioniert)
3. Nach dem ersten Start auf „Aktualisieren" klicken, um Artikel abzurufen

### GUI-Bedienung

- Obere Werkzeugleiste: aktualisieren, letzte N Tage, Gleichzeitigkeit, Anfrage-Timeout (Sekunden), cache-Dauer (Stunden), suchen, Sprachwechsel
- Menüleiste: Datei (Artikel aktualisieren / Alle Artikel anzeigen / Fehler beim Abrufen / Gelesenes löschen / Beenden), Hilfe (Info)
- Beim Öffnen werden cached Artikel automatisch geladen, mit Abrufzeit und Ablaufzeit des Cache
- Klick auf einen Feed im linken Panel zeigt nur dessen Artikel; „Alle anzeigen" stellt wieder her
- Die Feed-Liste wird nach der neuesten Artikelzeit jeder Site sortiert, neueste zuerst
- „＋ Hinzufügen" im linken Panel fügt Feeds stapelweise hinzu (eine pro Zeile, oder durch Kommas getrennt), „Löschen" entfernt den ausgewählten Feed, „Feed aktualisieren" aktualisiert nur den ausgewählten
- Doppelklick auf einen Artikel öffnet ihn im Browser und markiert ihn als gelesen

## Projektstruktur

```
.
├── gui.py            # GUI-Hauptprogramm
├── rss_core.py       # Core-RSS-Modul
├── i18n.py           # Internationalisierungsmodul (11 Sprachen)
├── config.json       # Konfigurationsdatei
├── requirements.txt  # Abhängigkeiten
├── rss-Windows.bat     # Windows-Starter
├── rss-Mac.command     # macOS-Starter
├── rss-Linux.sh       # Linux-Starter
├── gui.webp          # Screenshot
├── rss.png           # App-Symbol
├── zs.jpg            # Spendenbild (Original; auch als base64 in gui.py eingebettet, wird beim Laufen nicht benötigt)
├── readme.md         # Dokument (Englisch, Standard)
├── readme_zh.md      # Dokument (Vereinfachtes Chinesisch)
├── readme_zh_TW.md   # Dokument (Traditionelles Chinesisch)
├── readme_ja.md      # Dokument (Japanisch)
├── readme_ko.md      # Dokument (Koreanisch)
├── readme_es.md      # Dokument (Spanisch)
├── readme_pt.md      # Dokument (Portugiesisch)
├── readme_fr.md      # Dokument (Französisch)
├── readme_de.md      # Dokument (Deutsch, diese Datei)
├── readme_it.md      # Dokument (Italienisch)
└── readme_vi.md      # Dokument (Vietnamesisch)
```

## Abhängigkeiten

- feedparser >= 6.0.0
- requests >= 2.25.0

## Autor

- Autor: J.sky
- Blog: https://www.suiyan.cc

## Spende

Wenn dieses Projekt Ihnen geholfen hat, sind Spenden willkommen:

![Spende](zs.jpg)

## Beitragen

Pull requests willkommen: Fehlerbehebungen, UX-Verbesserungen und neue Funktionen. Neue Übersetzungen ebenfalls willkommen — fügen Sie einfach einen Sprachblock zu i18n.py hinzu (fehlende Schlüssel fallen auf Chinesisch zurück). Gerne zuerst ein Issue eröffnen, um die Idee zu beschreiben.
