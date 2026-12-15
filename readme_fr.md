# Lecteur RSS en Python

> Version : 1.0.0

Lecteur de flux RSS (interface graphique) écrit en Python avec le module feedparser.

**Français**(ce document) | [Deutsch](readme_de.md) | [English](readme.md) | [Español](readme_es.md) | [Italiano](readme_it.md) | [日本語](readme_ja.md) | [한국어](readme_ko.md) | [Português](readme_pt.md) | [Tiếng Việt](readme_vi.md) | [简体中文](readme_zh.md) | [繁體中文](readme_zh_TW.md)

## Fonctionnalités

- Abonnement à plusieurs sources RSS
- Récupération concurrente des articles pour plus d'efficacité
- Affichage de temps relatifs (ex. « il y a 3 jours », « il y a 2 heures »)
- Supporte plusieurs formats d'heure (RFC 2822, ISO 8601, etc.)
- Interface graphique (GUI) avec ajout/suppression de sources et actualisation à la demande
- Cache local des résultats, durée configurable (1/2/3/5/10/24 heures)
- **Ne récupère jamais automatiquement** : quand le cache expire, seul un message s'affiche « Cache expiré. Cliquez sur Actualiser pour mettre à jour. » — l'utilisateur doit cliquer sur Actualiser pour re-récupérer
- État de lecture enregistré localement, conservé au redémarrage
- La barre d'outils supérieure centralise la configuration : plage horaire des articles (les N derniers jours), parallélisme, délai de requête, durée du cache
- Changer la plage horaire / la durée du cache re-filtre et re-rend uniquement en local, sans requêtes réseau
- La récupération garde toujours les 7 derniers jours d'articles (fenêtre de récupération distincte des jours affichés), ainsi changer les jours affichés prend effet immédiatement
- Sélectionner un article dans la liste le marque comme lu (les écritures sont différées)
- Les articles dont la date n'est pas analysable ne sont pas masqués silencieusement
- Interrupteur « Non lus uniquement » dans la barre ; chaque source du panneau gauche affiche un compteur de non lus (ex. `example.com (3)`)
- Les sources en échec sont surlignées en rouge dans le panneau gauche, avec le total des échecs dans la barre d'état
- Les registres d'échec sont persistés (message d'erreur /heure / décompte consécutif) et visibles après redémarrage ; le menu « Échecs de récupération » affiche les détails ; les registres sont effacés automatiquement lorsqu'une source se rétablit
- « Actualiser la source » dans le panneau gauche : actualise uniquement la source sélectionnée sans toucher aux autres
- Menu « Effacer les marqueurs de lecture » : vide l'ensemble des lus pour que tous les articles s'affichent à nouveau comme non lus
- Langue de l'interface entre 11 : chinois simplifié/traditionnel, anglais, japonais, coréen, espagnol, portugais, français, allemand, italien et vietnamien (liste déroulante de la barre ; détectée automatiquement depuis le locale système au premier lancement, puis enregistrée dans config.json)

## Internationalisation (i18n)

L'interface supporte 11 langues par défaut, commutables via la liste déroulante de la barre. La langue est détectée automatiquement depuis le locale système au premier lancement et enregistrée dans `config.json` (champ `language`).

| Langue | Documentation |
|---|---|
| Deutsch (`de_DE`) | [Deutsch](readme_de.md) |
| English (`en_US`) | [English](readme.md) |
| Español (`es_ES`) | [Español](readme_es.md) |
| **Français (`fr_FR`)** | **Français**(ce document) |
| Italiano (`it_IT`) | [Italiano](readme_it.md) |
| 日本語 (`ja_JP`) | [日本語](readme_ja.md) |
| 한국어 (`ko_KR`) | [한국어](readme_ko.md) |
| Português (`pt_BR`) | [Português](readme_pt.md) |
| Tiếng Việt (`vi_VN`) | [Tiếng Việt](readme_vi.md) |
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md) |
| 繁體中文 (`zh_TW`) | [繁體中文](readme_zh_TW.md) |

Les clés de traduction manquantes rétrogradent vers le chinois simplifié puis l'anglais, donc les traductions partielles ne font jamais planter l'app. Nouvelles traductions bienvenues — voir Contribuer ci-dessous.

## Capture d'écran

![gui](gui.webp)

## Exécution locale

> Les étapes ci-dessous peuvent être transmises directement à un agent IA : vérifier l'environnement → installer les dépendances → vérifier.

**Prérequis**

- Python 3.8+ (vérifier avec `python3 --version`)
- pip disponible (vérifier avec `pip --version`)

**Étapes d'installation**

```bash
# 1. Cloner le dépôt
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. Installer les dépendances
pip install -r requirements.txt
```

**Liste de vérification de l'agent** (confirmer chaque étape avant de continuer) :

- [ ] `python3 --version` s'exécute
- [ ] `pip install -r requirements.txt` sans erreur (installe feedparser, requests)
- [ ] `python3 -c "import feedparser, requests"` sans erreur
- [ ] Lancer `python3 gui.py` : la fenêtre s'ouvre (premier lancement crée `config.json` avec le blog de l'auteur en source par défaut)

**Problèmes courants** :

- pip lent : ajouter `-i https://pypi.tuna.tsinghua.edu.cn/simple` (miroir de Chine)
- tkinter absent (Linux) : `sudo apt install python3-tk`
- Après le premier lancement, rappeler à l'humain : cliquer sur « Actualiser » pour récupérer les articles, et ajouter ses propres sources avec « ＋ Ajouter » dans le panneau gauche

### Lancer le programme

```bash
  python gui.py
```

Ou simplement double-cliquer sur un script de lancement (se place dans le répertoire du projet ; nom et extension adaptés selon le système) :

- Windows : double-cliquer sur `rss-Windows.bat`
- macOS : double-cliquer sur `rss-Mac.command`
- Linux : double-cliquer sur `rss-Linux.sh` (déjà exécutable)

## Utilisation

1. Le premier lancement crée `config.json` automatiquement (sources par défaut incluant le blog de l'auteur https://www.suiyan.cc/feed.xml)
2. Ensuite, ajoutez ou supprimez vos propres sources RSS avec « ＋ Ajouter » dans le panneau gauche ; la configuration s'enregistre automatiquement dans `config.json` (fichier local, non versionné)
3. Après le premier lancement, cliquez sur « Actualiser » pour récupérer les articles

### Utilisation de la GUI

- Barre d'outils supérieure : actualiser, les N derniers jours, parallélisme, délai de requête (secondes), durée du cache (heures), recherche, changement de langue
- Barre de menus : Fichier (Actualiser les articles / Afficher tous les articles / Échecs de récupération / Effacer les marqueurs de lecture / Quitter), Aide (À propos)
- Au démarrage, les articles du cache se chargent automatiquement, montrant l'heure de récupération et d'expiration
- Cliquer sur une source dans le panneau gauche n'affiche que ses articles ; cliquer sur « Tout afficher » rétablit
- La liste des sources est triée par l'heure du dernier article de chaque site, la plus récente en premier
- « ＋ Ajouter » dans le panneau gauche ajoute les sources par lots (une par ligne, ou séparées par des virgules), « Supprimer » retire la source sélectionnée, « Actualiser la source » actualise uniquement la sélectionnée
- Double-cliquer sur un article l'ouvre dans le navigateur et le marque comme lu

## Structure du projet

```
.
├── gui.py            # Programme principal de la GUI
├── rss_core.py       # Module RSS cœur
├── i18n.py           # Module d'internationalisation (11 langues)
├── config.json       # Fichier de configuration
├── requirements.txt  # Dépendances
├── rss-Windows.bat     # Lanceur Windows
├── rss-Mac.command     # Lanceur macOS
├── rss-Linux.sh       # Lanceur Linux
├── gui.webp          # Capture d'écran
├── rss.png           # Icône de l'app
├── zs.jpg            # Image de don (originale ; aussi intégrée en base64 dans gui.py, non requise à l'exécution)
├── readme.md         # Document (anglais, par défaut)
├── readme_zh.md      # Document (chinois simplifié)
├── readme_zh_TW.md   # Document (chinois traditionnel)
├── readme_ja.md      # Document (japonais)
├── readme_ko.md      # Document (coréen)
├── readme_es.md      # Document (espagnol)
├── readme_pt.md      # Document (portugais)
├── readme_fr.md      # Document (français, ce fichier)
├── readme_de.md      # Document (allemand)
├── readme_it.md      # Document (italien)
└── readme_vi.md      # Document (vietnamien)
```

## Dépendances

- feedparser >= 6.0.0
- requests >= 2.25.0

## Auteur

- Auteur : J.sky
- Blog : https://www.suiyan.cc

## Don

Si ce projet vous a aidé, les dons sont les bienvenus :

![Don](zs.jpg)

## Contribuer

Les pull requests sont les bienvenues : corrections de bugs, améliorations d'UX, nouvelles fonctions. Les nouvelles traductions sont aussi bienvenues — ajoutez simplement un bloc de langue à i18n.py (les clés manquantes rétrogradent vers le chinois). N'hésitez pas à ouvrir un Issue d'abord pour expliquer votre idée.
