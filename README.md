# Guia AI — MVP (Protótipo)

Protótipo do aplicativo **Guia AI** — plataforma de proteção financeira familiar para idosos.

## Requisitos atendidos (Aula 10 / Relatório)

| Requisito | Implementação |
|-----------|---------------|
| **XML para armazenamento** | Dados em `data/dados_guia_ai.xml` + persistência/exportação XML no app |
| **Mapa customizado da sede** | Aba "Sede" com Leaflet.js (adaptado do notebook Folium) |
| **Chatbot de atendimento** | Assistente com padrões NLTK adaptados para JavaScript |
| **GitHub Pages** | Deploy via branch `gh-pages` ou pasta `/docs` |

## Estrutura do projeto

```
guia-ai/
├── index.html              # MVP principal (GitHub Pages)
├── mapa_guia_ai.html       # Mapa standalone
├── data/
│   └── dados_guia_ai.xml   # Base XML de exemplo
├── scripts/
│   ├── mapa_guia_ai.py     # Gerador do mapa (Folium)
│   └── chatbot_guia_ai.py  # Chatbot console (NLTK)
└── README.md
```

## Publicar no GitHub Pages

1. Crie um repositório no GitHub (ex: `guia-ai-mvp`)
2. Envie os arquivos desta pasta
3. Em **Settings → Pages**, selecione:
   - Source: **Deploy from a branch**
   - Branch: **main** / pasta **/ (root)**
4. O link ficará: `https://SEU_USUARIO.github.io/guia-ai-mvp/`

## Testar localmente

Abra `index.html` no navegador ou use um servidor local:

```bash
cd guia-ai
python -m http.server 8080
# Acesse http://localhost:8080
```

> O servidor local é recomendado para carregar o XML inicial via `fetch`.

## Sede estratégica

- **Local:** Porto Maravilha, Rio de Janeiro — RJ
- **Coordenadas:** -22.8967, -43.1254
