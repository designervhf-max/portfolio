# Portfólio · Victor H. Ferreira

Videomaker, editor de vídeo e motion designer em Belo Horizonte.

Site estático (HTML, CSS e JavaScript puros), em português e inglês.

## Como editar

Todo o conteúdo (textos, vídeos e projetos de design) fica em `tools/build.py`.
Depois de mudar algo, gere as páginas de novo:

```
python3 tools/build.py            # gera as páginas na raiz, prontas para publicar
python3 tools/build.py --preview  # gera uma cópia em site/ para abrir no navegador
```

- `assets/img`, `assets/video`, `assets/fonts`: imagens, vídeos e fontes
- `css/site.css`: visual
- `js/site.js`: vídeos, galeria e animações
