# Leitor RSS em Python

> Versão: 1.0.0

Leitor de assinaturas RSS (GUI) escrito em Python com o módulo feedparser.

**Português**(este documento) | [Deutsch](readme_de.md) | [English](readme.md) | [Español](readme_es.md) | [Français](readme_fr.md) | [Italiano](readme_it.md) | [日本語](readme_ja.md) | [한국어](readme_ko.md) | [Tiếng Việt](readme_vi.md) | [简体中文](readme_zh.md) | [繁體中文](readme_zh_TW.md)

## Recursos

- Assine múltiplas fontes RSS
- Busca de artigos em paralelo para maior eficiência
- Exibição de tempo relativo (ex.: "há 3 dias", "há 2 horas")
- Suporte a vários formatos de hora (RFC 2822, ISO 8601, etc.)
- Interface gráfica (GUI) com adicionar/excluir fontes e atualizar sob demanda
- Cache local dos resultados, duração configurável (1/2/3/5/10/24 horas)
- **Nunca busca sozinho**: quando o cache expira apenas avisa "Cache expirada. Clique em Atualizar para atualizar o RSS" — o usuário deve clicar em Atualizar para buscar de novo
- Estado de lido salvo localmente, válido após reiniciar
- A barra de ferramentas superior centraliza as configurações: intervalo de tempo dos artigos (últimos N dias), trabalhadores, tempo de espera da requisição, duração do cache
- Mudar o intervalo de tempo / a duração do cache apenas refiltra e rerenderiza localmente, sem requisições de rede
- A busca sempre mantém os últimos 7 dias de artigos (janela de busca separada dos dias exibidos), então mudar os dias exibidos surte efeito imediato
- Selecionar um artigo na lista o marca como lido (gravações com debounce)
- Artigos com datas ilegíveis não são ocultos silenciosamente
- Interruptor "Somente não lidos" na barra; cada fonte no painel esquerdo mostra uma contagem de não lidos (ex.: `example.com (3)`)
- Fontes com falhas ficam em vermelho no painel esquerdo, com o total de falhas no status bar
- Registros de falha persistidos (mensagem de erro / hora / contagem consecutiva) e visíveis após reiniciar; o menu "Falhas de busca" mostra detalhes; os registros são limpos automaticamente quando uma fonte se recupera
- "Atualizar fonte" no painel esquerdo: atualiza apenas a fonte selecionada, sem tocar nas outras
- Menu "Limpar marcações de leitura": limpa o conjunto de lidos para que todos os artigos apareçam como não lidos de novo
- Idioma da interface entre 11: chinês simplificado/tradicional, inglês, japonês, coreano, espanhol, português, francês, alemão, italiano e vietnamita (dropdown da barra; detectado automaticamente do locale do sistema na primeira execução, salvo em config.json)

## Internacionalização (i18n)

A interface suporta 11 idiomas nativamente, alternáveis pelo dropdown da barra. O idioma é detectado automaticamente do locale do sistema na primeira execução e salvo em `config.json` (campo `language`).

| Idioma | Documentação |
|---|---|
| Deutsch (`de_DE`) | [Deutsch](readme_de.md) |
| English (`en_US`) | [English](readme.md) |
| Español (`es_ES`) | [Español](readme_es.md) |
| Français (`fr_FR`) | [Français](readme_fr.md) |
| Italiano (`it_IT`) | [Italiano](readme_it.md) |
| 日本語 (`ja_JP`) | [日本語](readme_ja.md) |
| 한국어 (`ko_KR`) | [한국어](readme_ko.md) |
| **Português (`pt_BR`)** | **Português**(este documento) |
| Tiếng Việt (`vi_VN`) | [Tiếng Việt](readme_vi.md) |
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md) |
| 繁體中文 (`zh_TW`) | [繁體中文](readme_zh_TW.md) |

Chaves de tradução ausentes retrocedem para chinês simplificado e depois inglês, então traduções parciais nunca derrubam o app. Novas traduções são bem-vindas — veja Contribuir abaixo.

## Captura de tela

![gui](gui.webp)

## Execução local

> Os passos abaixo podem ser entregues diretamente a um agente de IA: verificar ambiente → instalar dependências → verificar.

**Pré-requisitos**

- Python 3.8+ (verificar com `python3 --version`)
- pip disponível (verificar com `pip --version`)

**Passos de instalação**

```bash
# 1. Clone o repositório
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. Instale as dependências
pip install -r requirements.txt
```

**Lista de verificação do agente** (confirme cada passo antes de continuar):

- [ ] `python3 --version` funciona
- [ ] `pip install -r requirements.txt` sem erros (instala feedparser, requests)
- [ ] `python3 -c "import feedparser, requests"` sem erros
- [ ] Executar `python3 gui.py` abre a janela (primeira execução cria `config.json` com o blog do autor como fonte padrão)

**Problemas comuns**:

- pip lento: adicione `-i https://pypi.tuna.tsinghua.edu.cn/simple` (espelho da China)
- tkinter ausente (Linux): `sudo apt install python3-tk`
- Após a primeira execução, avise o humano: clique no botão "Atualizar" para buscar artigos e adicione suas próprias fontes com "＋ Adicionar" no painel esquerdo

### Iniciar o programa

```bash
  python gui.py
```

Ou simplesmente dê um duplo clique em um script de inicialização (muda para o diretório do projeto; nome e extensão adaptados por SO):

- Windows: duplo clique em `rss-Windows.bat`
- macOS: duplo clique em `rss-Mac.command`
- Linux: duplo clique em `rss-Linux.sh` (já executável)

## Uso

1. A primeira execução cria `config.json` automaticamente (fontes padrão incluem o blog do autor https://www.suiyan.cc/feed.xml)
2. Depois, adicione ou remova suas próprias fontes RSS com "＋ Adicionar" no painel esquerdo; a configuração salva sozinha em `config.json` (arquivo local, não versionado)
3. Após a primeira execução, clique no botão "Atualizar" para buscar artigos

### Operação da GUI

- Barra de ferramentas superior: atualizar, últimos N dias, trabalhadores, tempo de espera da requisição (segundos), duração do cache (horas), busca, troca de idioma
- Barra de menus: Arquivo (Atualizar artigos / Mostrar todos os artigos / Falhas de busca / Limpar marcações de leitura / Sair), Ajuda (Sobre)
- Ao abrir, os artigos do cache são carregados automaticamente, mostrando o horário de busca e de expiração
- Clicar em uma fonte no painel esquerdo mostra apenas os artigos dela; clique em "Mostrar tudo" para restaurar
- A lista de fontes é ordenada pelo horário do artigo mais recente de cada site, mais recente primeiro
- "＋ Adicionar" no painel esquerdo adiciona fontes em lote (uma por linha, ou separadas por vírgulas), "Excluir" remove a fonte selecionada, "Atualizar fonte" atualiza apenas a selecionada
- Duplo clique em um artigo para abri-lo no navegador e marcá-lo como lido

## Estrutura do projeto

```
.
├── gui.py            # Programa principal da GUI
├── rss_core.py       # Módulo RSS central
├── i18n.py           # Módulo de internacionalização (11 idiomas)
├── config.json       # Arquivo de configuração
├── requirements.txt  # Dependências
├── rss-Windows.bat     # Inicializador Windows
├── rss-Mac.command     # Inicializador macOS
├── rss-Linux.sh       # Inicializador Linux
├── gui.webp          # Captura de tela
├── rss.png           # Ícone do app
├── zs.jpg            # Código de doação (imagem original; também embutida em base64 em gui.py, não necessária em execução)
├── readme.md         # Documento (inglês, padrão)
├── readme_zh.md      # Documento (chinês simplificado)
├── readme_zh_TW.md   # Documento (chinês tradicional)
├── readme_ja.md      # Documento (japonês)
├── readme_ko.md      # Documento (coreano)
├── readme_es.md      # Documento (espanhol)
├── readme_pt.md      # Documento (português, este arquivo)
├── readme_fr.md      # Documento (francês)
├── readme_de.md      # Documento (alemão)
├── readme_it.md      # Documento (italiano)
└── readme_vi.md      # Documento (vietnamita)
```

## Dependências

- feedparser >= 6.0.0
- requests >= 2.25.0

## Autor

- Autor: J.sky
- Blog: https://www.suiyan.cc

## Doação

Se este projeto ajudou você, doações são bem-vindas:

![Doação](zs.jpg)

## Contribuir

Pull requests são bem-vindos: correções de bugs, melhorias de UX e novos recursos. Novas traduções também são bem-vindas — adicione um bloco de idioma ao i18n.py (chaves ausentes retrocedem para chinês). Sinta-se à vontade para abrir um Issue primeiro para explicar sua ideia.
