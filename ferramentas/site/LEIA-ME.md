# Gerador do site (uso interno, fora do pacote público)

Gera o `index.html` do pacote a partir destes arquivos.

```
python3 build_html.py caminho/para/index.html
```

- `NATAL = True` no topo de `build_html.py` liga a campanha "Natal em família"; `False` volta ao site normal (em janeiro).
- `natal_html.py`: blocos de Natal. `head.html`: cabeçalho de SEO.
- Depois de gerar, copie o resultado também para `Mundo-Criativo-Site-Institucional.html`.
- CSS/JS de produção: `assets/site.min.css` (= mundo-identidade.css + base.css), `assets/natal.min.css`, `assets/app.min.js`.
