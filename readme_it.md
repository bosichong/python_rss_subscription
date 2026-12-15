# Lettore RSS in Python

> Versione: 1.0.0

Lettore di feed RSS (GUI) scritto in Python con il modulo feedparser.

**Italiano**(questo documento) | [Deutsch](readme_de.md) | [English](readme.md) | [Español](readme_es.md) | [Français](readme_fr.md) | [日本語](readme_ja.md) | [한국어](readme_ko.md) | [Português](readme_pt.md) | [Tiếng Việt](readme_vi.md) | [简体中文](readme_zh.md) | [繁體中文](readme_zh_TW.md)

## Funzioni

- Iscrizione a più fonti RSS
- Recupero parallelo degli articoli per maggiore efficienza
- Visualizzazione di tempi relativi (es. «3 giorni fa», «2 ore fa»)
- Supporto a vari formati di ora (RFC 2822, ISO 8601, ecc.)
- Interfaccia grafica (GUI) con aggiunta/rimozione di fonti e aggiornamento a richiesta
- Cache locale dei risultati, durata configurabile (1/2/3/5/10/24 ore)
- **Non recupera mai automaticamente**: quando la cache scade mostra solo «Cache scaduta. Clicca Aggiorna per aggiornare.» — l'utente deve cliccare Aggiorna per recuperare di nuovo
- Stato di lettura salvato localmente, valido al riavvio
- La barra degli strumenti in alto centralizza la configurazione: intervallo di tempo degli articoli (ultimi N giorni), paralleismo, timeout della richiesta, durata della cache
- Cambiare l'intervallo di tempo / la durata della cache filtra e rirende solo localmente, senza richieste di rete
- Il recupero mantiene sempre gli ultimi 7 giorni di articoli (finestra di recupero separata dai giorni mostrati), quindi cambiare i giorni mostrati ha effetto immediato
- Selezionare un articolo nella lista lo segna come letto (le scritture sono debounce)
- Gli articoli con date non analizzabili non vengono nascosti silenziosamente
- Interruttore «Solo non letti» nella barra; ogni fonte nel pannello sinistro mostra un conteggio di non letti (es. `example.com (3)`)
- Le fonti fallite sono evidenziate in rosso nel pannello sinistro, con il totale dei fallimenti nella barra di stato
- I registri di fallimento sono persistiti (messaggio di errore /ora / conteggio consecutivo) e visibili al riavvio; il menu «Fallimenti recupero» mostra i dettagli; i registri vengono cancellati automaticamente quando una fonte si riprende
- «Aggiorna fonte» nel pannello sinistro: aggiorna solo la fonte selezionata senza toccare le altre
- Menu «Cancella segnalibri di lettura»: svuota l'insieme dei letti per far mostrare di nuovo tutti gli articoli come non letti
- Lingua dell'interfaccia tra 11: cinese semplificato/tradizionale, inglese, giapponese, coreano, spagnolo, portoghese, francese, tedesco, italiano e vietnamita (dropdown nella barra; rilevata automaticamente dal locale di sistema al primo avvio, poi salvata in config.json)

## Internazionalizzazione (i18n)

L'interfaccia supporta 11 lingue nativamente, commutabili tramite il dropdown nella barra. La lingua è rilevata automaticamente dal locale di sistema al primo avvio e salvata in `config.json` (campo `language`).

| Lingua | Documentazione |
|---|---|
| Deutsch (`de_DE`) | [Deutsch](readme_de.md) |
| English (`en_US`) | [English](readme.md) |
| Español (`es_ES`) | [Español](readme_es.md) |
| Français (`fr_FR`) | [Français](readme_fr.md) |
| **Italiano (`it_IT`)** | **Italiano**(questo documento) |
| 日本語 (`ja_JP`) | [日本語](readme_ja.md) |
| 한국어 (`ko_KR`) | [한국어](readme_ko.md) |
| Português (`pt_BR`) | [Português](readme_pt.md) |
| Tiếng Việt (`vi_VN`) | [Tiếng Việt](readme_vi.md) |
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md) |
| 繁體中文 (`zh_TW`) | [繁體中文](readme_zh_TW.md) |

Le chiavi di traduzione mancanti retrocedono al cinese semplificato e poi all'inglese, quindi le traduzioni parziali non fanno mai crashare l'app. Nuove traduzioni benvenute — vedi Contribuire sotto.

## Screenshot

![gui](gui.webp)

## Esecuzione locale

> I passi qui sotto possono essere trasmessi direttamente a un agente AI: verificare l'ambiente → installare le dipendenze → verificare.

**Prerequisiti**

- Python 3.8+ (verificare con `python3 --version`)
- pip disponibile (verificare con `pip --version`)

**Passi di installazione**

```bash
# 1. Clona il repository
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. Installa le dipendenze
pip install -r requirements.txt
```

**Lista di verifica dell'agente** (conferma ogni passo prima di continuare):

- [ ] `python3 --version` gira
- [ ] `pip install -r requirements.txt` senza errori (installa feedparser, requests)
- [ ] `python3 -c "import feedparser, requests"` senza errori
- [ ] Avviare `python3 gui.py` apre la finestra (primo avvio crea `config.json` con il blog dell'autore come fonte predefinita)

**Problemi comuni**:

- pip lento: aggiungi `-i https://pypi.tuna.tsinghua.edu.cn/simple` (specchio cinese)
- tkinter mancante (Linux): `sudo apt install python3-tk`
- Dopo il primo avvio ricorda all'umano: cliccare su «Aggiorna» per recuperare articoli, e aggiungere le proprie fonti con «＋ Aggiungi» nel pannello sinistro

### Avviare il programma

```bash
  python gui.py
```

Oppure semplicemente un doppio clic su uno script di avvio (passa alla directory del progetto; nome ed estensione adattati per sistema):

- Windows: doppio clic su `rss-Windows.bat`
- macOS: doppio clic su `rss-Mac.command`
- Linux: doppio clic su `rss-Linux.sh` (già eseguibile)

## Uso

1. Il primo avvio crea `config.json` automaticamente (fonti predefinite includono il blog dell'autore https://www.suiyan.cc/feed.xml)
2. Poi aggiungi o rimuovi le tue fonti RSS con «＋ Aggiungi» nel pannello sinistro; la configurazione si salva da sola in `config.json` (file locale, non versionato)
3. Dopo il primo avvio, clicca su «Aggiorna» per recuperare gli articoli

### Operazione della GUI

- Barra degli strumenti in alto: aggiorna, ultimi N giorni, paralleismo, timeout della richiesta (secondi), durata della cache (ore), ricerca, cambio lingua
- Barra dei menu: File (Aggiorna articoli / Mostra tutti gli articoli / Fallimenti recupero / Cancella segnalibri di lettura / Esci), Aiuto (Info)
- All'avvio gli articoli dalla cache si caricano automaticamente, mostrando l'ora di recupero e di scadenza
- Cliccare su una fonte nel pannello sinistro mostra solo i suoi articoli; clicca «Mostra tutto» per ripristinare
- La lista delle fonti è ordinata per l'ora dell'articolo più recente di ogni sito, più recente prima
- «＋ Aggiungi» nel pannello sinistro aggiunge fonti in batch (una per riga, o separate da virgole), «Elimina» rimuove la fonte selezionata, «Aggiorna fonte» aggiorna solo la selezionata
- Doppio clic su un articolo per aprirlo nel browser e segnarlo come letto

## Struttura del progetto

```
.
├── gui.py            # Programma principale della GUI
├── rss_core.py       # Modulo RSS centrale
├── i18n.py           # Modulo di internazionalizzazione (11 lingue)
├── config.json       # File di configurazione
├── requirements.txt  # Dipendenze
├── rss-Windows.bat     # Avvio Windows
├── rss-Mac.command     # Avvio macOS
├── rss-Linux.sh       # Avvio Linux
├── gui.webp          # Screenshot
├── rss.png           # Icona dell'app
├── zs.jpg            # Immagine di donazione (originale; anche incorporata in base64 in gui.py, non richiesta all'esecuzione)
├── readme.md         # Documento (inglese, predefinito)
├── readme_zh.md      # Documento (cinese semplificato)
├── readme_zh_TW.md   # Documento (cinese tradizionale)
├── readme_ja.md      # Documento (giapponese)
├── readme_ko.md      # Documento (coreano)
├── readme_es.md      # Documento (spagnolo)
├── readme_pt.md      # Documento (portoghese)
├── readme_fr.md      # Documento (francese)
├── readme_de.md      # Documento (tedesco)
├── readme_it.md      # Documento (italiano, questo file)
└── readme_vi.md      # Documento (vietnamita)
```

## Dipendenze

- feedparser >= 6.0.0
- requests >= 2.25.0

## Autore

- Autore: J.sky
- Blog: https://www.suiyan.cc

## Donazione

Se questo progetto ti ha aiutato, le donazioni sono benvenute:

![Donazione](zs.jpg)

## Contribuire

Pull requests benvenuti: correzioni di bug, miglioramenti UX e nuove funzionalità. Benvenute anche nuove traduzioni — aggiungi un blocco di lingua a i18n.py (le chiavi mancanti retrocedono al cinese). Apri pure un Issue per primo per spiegare la tua idea.
