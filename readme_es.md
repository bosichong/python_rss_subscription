# Lector RSS de Python

> Versión: 1.0.0

Lector de suscripciones RSS (GUI) escrito en Python con el módulo feedparser.

**Español**(este documento) | [Deutsch](readme_de.md) | [English](readme.md) | [Français](readme_fr.md) | [Italiano](readme_it.md) | [日本語](readme_ja.md) | [한국어](readme_ko.md) | [Português](readme_pt.md) | [Tiếng Việt](readme_vi.md) | [简体中文](readme_zh.md) | [繁體中文](readme_zh_TW.md)

## Características

- Suscripción a múltiples fuentes RSS
- Búsqueda concurrente de artículos para mayor eficiencia
- Mostrar tiempo relativo (p. ej. "hace 3 días", "hace 2 horas")
- Admite varios formatos de hora (RFC 2822, ISO 8601, etc.)
- Interfaz gráfica (GUI) con añadir/eliminar fuentes y actualizar bajo demanda
- Caché local de los resultados, duración configurable (1/2/3/5/10/24 horas)
- **Nunca busca automáticamente**: cuando la caché expira solo avisa "Caché expirada. Pulsa Actualizar para actualizar el RSS" — el usuario debe pulsar Actualizar para volver a buscar
- Estado de leído guardado localmente, vigente tras reiniciar
- La barra de herramientas superior centraliza la configuración: rango de tiempo de los artículos (últimos N días), hilos, tiempo de espera de la solicitud, duración de la caché
- Cambiar el rango de tiempo / la duración de la caché solo re-filtra y re-renderiza localmente, sin solicitudes de red
- La búsqueda guarda siempre los últimos 7 días de artículos (ventana de búsqueda separada de los días mostrados), así cambiar los días mostrados surte efecto inmediatamente
- Seleccionar un artículo en la lista lo marca como leído (las escrituras se debouncean)
- Los artículos con fechas ilegibles no se ocultan en silencio
- Interruptor "Solo no leídos" en la barra; cada fuente del panel izquierdo muestra un contador de no leídos (p. ej. `example.com (3)`)
- Las fuentes con fallos se resaltan en rojo en el panel izquierdo, con el recuento de fallos en la barra de estado
- Los registros de fallo se persisten (mensaje de error / hora / recuento consecutivo) y se ven tras reiniciar; el menú "Fallos de obtención" muestra los detalles; los registros se borran automáticamente al recuperar una fuente
- "Actualizar fuente" en el panel izquierdo: actualiza solo la fuente seleccionada sin tocar las demás
- Menú "Borrar lecturas": borra el conjunto de leídos para que todos los artículos vuelvan a mostrarse como no leídos
- Idioma de la interfaz entre 11: chino simplificado/tradicional, inglés, japonés, coreano, español, portugués, francés, alemán, italiano y vietnamita (desplegable de la barra; se detecta automáticamente del locale del sistema la primera vez, y se guarda en config.json)

## Internacionalización (i18n)

La IU admite 11 idiomas de serie, conmutables desde el desplegable de la barra. El idioma se detecta automáticamente del locale del sistema la primera vez y se guarda en `config.json` (campo `language`).

| Idioma | Documentación |
|---|---|
| Deutsch (`de_DE`) | [Deutsch](readme_de.md) |
| English (`en_US`) | [English](readme.md) |
| **Español (`es_ES`)** | **Español**(este documento) |
| Français (`fr_FR`) | [Français](readme_fr.md) |
| Italiano (`it_IT`) | [Italiano](readme_it.md) |
| 日本語 (`ja_JP`) | [日本語](readme_ja.md) |
| 한국어 (`ko_KR`) | [한국어](readme_ko.md) |
| Português (`pt_BR`) | [Português](readme_pt.md) |
| Tiếng Việt (`vi_VN`) | [Tiếng Việt](readme_vi.md) |
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md) |
| 繁體中文 (`zh_TW`) | [繁體中文](readme_zh_TW.md) |

Las claves de traducción ausentes retroceden a chino simplificado y luego inglés, así las traducciones parciales nunca crashean la app. Nuevas traducciones bienvenidas — véase Contribuir abajo.

## Captura de pantalla

![gui](gui.webp)

## Ejecución local

> Los pasos siguientes pueden entregarse directamente a un agente de IA: comprobar entorno → instalar dependencias → verificar.

**Requisitos previos**

- Python 3.8+ (comprobar con `python3 --version`)
- pip disponible (comprobar con `pip --version`)

**Pasos de instalación**

```bash
# 1. Clonar el repositorio
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. Instalar dependencias
pip install -r requirements.txt
```

**Lista de verificación del agente** (confirmar cada paso antes de continuar):

- [ ] `python3 --version` se ejecuta
- [ ] `pip install -r requirements.txt` sin errores (instala feedparser, requests)
- [ ] `python3 -c "import feedparser, requests"` sin errores
- [ ] Ejecutar `python3 gui.py` abre la ventana (primera ejecución crea `config.json` con el blog del autor de fuente por defecto)

**Problemas comunes**:

- pip lento: añadir `-i https://pypi.tuna.tsinghua.edu.cn/simple` (espejo de China)
- tkinter ausente (Linux): `sudo apt install python3-tk`
- Tras la primera ejecución recuerda al humano: pulsar el botón "Actualizar" para buscar artículos, y añadir sus propias fuentes con "＋ Añadir" en el panel izquierdo

### Iniciar el programa

```bash
  python gui.py
```

O simplemente haga doble clic en un script de arranque (cambia al directorio del proyecto solo; nombre y extensión adaptados por SO):

- Windows: doble clic en `rss-Windows.bat`
- macOS: doble clic en `rss-Mac.command`
- Linux: doble clic en `rss-Linux.sh` (ya ejecutable)

## Uso

1. La primera ejecución crea `config.json` automáticamente (fuentes por defecto incluyen el blog del autor https://www.suiyan.cc/feed.xml)
2. Luego añada o elimine sus propias fuentes RSS con "＋ Añadir" en el panel izquierdo; la configuración se guarda sola en `config.json` (archivo local, no versionado)
3. Tras el primer arranque, pulse el botón "Actualizar" para buscar artículos

### Operación de la GUI

- Barra de herramientas superior: actualizar, últimos N días, hilos, tiempo de espera de solicitud (segundos), duración de caché (horas), búsqueda, cambio de idioma
- Barra de menús: Archivo (Actualizar artículos / Mostrar todos los artículos / Fallos de obtención / Borrar lecturas / Salir), Ayuda (Acerca de)
- Al arrancar se cargan automáticamente los artículos de la caché, mostrando la hora de búsqueda y de caducidad
- Pulsar una fuente del panel izquierdo muestra solo sus artículos; pulse "Mostrar todo" para restaurar
- La lista de fuentes se ordena por la hora del artículo más reciente de cada sitio, primero el más reciente
- "＋ Añadir" en el panel izquierdo añade fuentes por lotes (una por línea, o separadas por comas), "Eliminar" borra la fuente seleccionada, "Actualizar fuente" actualiza solo la seleccionada
- Doble clic en un artículo para abrirlo en el navegador y marcarlo como leído

## Estructura del proyecto

```
.
├── gui.py            # Programa principal de la GUI
├── rss_core.py       # Módulo RSS central
├── i18n.py           # Módulo de internacionalización (11 idiomas)
├── config.json       # Archivo de configuración
├── requirements.txt  # Dependencias
├── rss-Windows.bat     # Arranque Windows
├── rss-Mac.command     # Arranque macOS
├── rss-Linux.sh       # Arranque Linux
├── gui.webp          # Captura de pantalla
├── rss.png           # Icono de la app
├── zs.jpg            # Código de donación (imagen original; también incrustada en base64 en gui.py, no hace falta en ejecución)
├── readme.md         # Documento (inglés, por defecto)
├── readme_zh.md      # Documento (chino simplificado)
├── readme_zh_TW.md   # Documento (chino tradicional)
├── readme_ja.md      # Documento (japonés)
├── readme_ko.md      # Documento (coreano)
├── readme_es.md      # Documento (español, este archivo)
├── readme_pt.md      # Documento (portugués)
├── readme_fr.md      # Documento (francés)
├── readme_de.md      # Documento (alemán)
├── readme_it.md      # Documento (italiano)
└── readme_vi.md      # Documento (vietnamita)
```

## Dependencias

- feedparser >= 6.0.0
- requests >= 2.25.0

## Autor

- Autor: J.sky
- Blog: https://www.suiyan.cc

## Donación

Si este proyecto le ayuda, donaciones son bienvenidas:

![Donación](zs.jpg)

## Contribuir

Pull requests bienvenidos: correcciones de errores, mejoras de UX y nuevas funciones. Nuevas traducciones también bienvenidas — añada un bloque de idioma a i18n.py (las claves faltantes retroceden al chino). Primero puede abrir un Issue para explicar su idea.
