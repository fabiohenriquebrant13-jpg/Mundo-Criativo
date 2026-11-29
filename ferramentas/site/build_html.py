"""Gera index.html do site estático da Mundo Criativo (rebranding 28/11/2026)."""
import html, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from urllib.parse import quote

OUT = sys.argv[1]
WA = "https://wa.me/5531989630087"
def zap(t): return f"{WA}?text={quote(t, safe='')}"
ZAP_GERAL = zap("Olá! Vim pelo site da Mundo Criativo e gostaria de saber mais sobre os produtos da loja.")
ZAP_HORARIO = zap("Olá! Vim pelo site da Mundo Criativo e gostaria de confirmar o horário de funcionamento da loja.")
ZAP_EQUIPE = zap("Olá! Vim pelo site da Mundo Criativo e gostaria de falar com a equipe.")
MAPA = "https://maps.app.goo.gl/sVd2ghnXdt7pekH78"
AVALIAR = "https://g.page/r/CR7fEZYd1xt9EBM/review"
INSTA = "https://www.instagram.com/mundocriativo_oficiall?utm_source=site"
TIKTOK = "https://www.tiktok.com/@mundo_criativooficial"
PINTEREST = "https://br.pinterest.com/mundocriativooficiall/"
EXT = 'target="_blank" rel="noopener"'
e = lambda s: html.escape(s, quote=True)

SVG_ZAP = '<svg class="icone-marca" viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16.02 3.2C9 3.2 3.3 8.9 3.3 15.92c0 2.24.58 4.43 1.69 6.36L3.2 28.8l6.68-1.74a12.72 12.72 0 0 0 6.1 1.55h.01c7.01 0 12.71-5.71 12.71-12.72 0-3.4-1.32-6.6-3.73-9.01A12.6 12.6 0 0 0 16.02 3.2Zm0 23.26h-.01a10.54 10.54 0 0 1-5.38-1.47l-.38-.22-3.96 1.03 1.06-3.86-.25-.4a10.56 10.56 0 0 1-1.62-5.62c0-5.82 4.73-10.56 10.55-10.56 2.82 0 5.47 1.1 7.46 3.09a10.47 10.47 0 0 1 3.09 7.47c0 5.82-4.74 10.55-10.56 10.55Zm5.79-7.89c-.32-.16-1.91-.94-2.2-1.05-.29-.11-.51-.16-.72.16-.21.32-.83 1.05-1.01 1.26-.19.21-.37.24-.69.08-.32-.16-1.34-.49-2.56-1.57-.95-.84-1.6-1.88-1.79-2.2-.19-.32-.02-.49.14-.65.15-.15.32-.37.48-.56.16-.19.21-.32.32-.53.11-.21.05-.4-.03-.56-.08-.16-.72-1.73-.99-2.38-.26-.62-.53-.54-.72-.55h-.61c-.21 0-.56.08-.85.4-.29.32-1.11 1.08-1.11 2.64 0 1.56 1.13 3.07 1.28 3.29.16.21 2.21 3.37 5.35 4.73.75.32 1.33.51 1.79.65.75.24 1.43.2 1.97.12.6-.09 1.91-.78 2.18-1.53.27-.75.27-1.4.19-1.53-.08-.13-.29-.21-.61-.37Z"/></svg>'
SVG_INSTA = '<svg class="icone-marca" viewBox="0 0 24 24" aria-hidden="true"><rect x="4.2" y="4.2" width="15.6" height="15.6" rx="4.4" fill="none" stroke="currentColor" stroke-width="1.9"/><circle cx="12" cy="12" r="3.7" fill="none" stroke="currentColor" stroke-width="1.9"/><circle cx="17.1" cy="6.9" r="1.05" fill="currentColor"/></svg>'
SVG_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.13 7-12a7 7 0 1 0-14 0c0 5.87 7 12 7 12Z" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.9"/><circle cx="12" cy="9" r="2.4" fill="none" stroke="currentColor" stroke-width="1.9"/></svg>'
SVG_RELOGIO = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M12 7.5v5l3.2 2" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.9"/></svg>'
SVG_BRILHO = '<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0c.8 6.2 5 10.9 12 12-7 1.1-11.2 5.8-12 12-.8-6.2-5-10.9-12-12 7-1.1 11.2-5.8 12-12z"/></svg>'
def lucide(paths): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>'
IC_SPARK = lucide('<path d="M9.94 14.06A2 2 0 0 0 8.5 12.6l-6.13-1.58a.5.5 0 0 1 0-.96L8.5 8.5a2 2 0 0 0 1.44-1.44l1.58-6.13a.5.5 0 0 1 .96 0L14.06 7.1a2 2 0 0 0 1.44 1.44l6.13 1.58a.5.5 0 0 1 0 .96L15.5 12.6a2 2 0 0 0-1.44 1.44l-1.58 6.13a.5.5 0 0 1-.96 0z"/><path d="M20 3v4"/><path d="M22 5h-4"/>')
IC_CHECK = lucide('<path d="M20 6 9 17l-5-5"/>')
IC_HEART = lucide('<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>')
IC_STORE = lucide('<path d="m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7"/><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><path d="M15 22v-4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4"/><path d="M2 7h20"/><path d="M22 7v3a2 2 0 0 1-2 2a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 16 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 12 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 8 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 4 12a2 2 0 0 1-2-2V7"/>')
IC_MENU = '<svg class="icone-abrir" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>'
IC_X = '<svg class="icone-fechar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>'

NATAL = True  # Campanha de Natal: True liga, False volta ao site normal
NAV = ([("#presentes", "Natal 🎄")] if NATAL else []) + [("#destaques", "Produtos"), ("#loja", "A loja"), ("#visite-nos", "Visite"), ("#avaliacoes", "Avaliações"), ("#duvidas", "Dúvidas")]

CATS = [
    ("Roupas", "Moda &amp; estilo", "Peças para todos os estilos e momentos.", "image-03-otimizada.webp", 256, 142, "#ff5c5c"),
    ("Eletrônicos", "Tecnologia", "Acessórios e itens para facilitar a sua rotina.", "image-04-otimizada.webp", 256, 212, "#40b3ff"),
    ("Papelaria", "Ideias que ganham vida", "Cadernos, canetas e materiais para criar.", "image-05-otimizada.webp", 256, 328, "#66d37e"),
    ("Promoções", "Oportunidades", "Confira as ofertas disponíveis na loja.", "image-06-otimizada.webp", 256, 256, "#ffe14c"),
    ("Brinquedos", "Diversão", "Presentes e diversão para diferentes idades.", "image-07-otimizada.webp", 256, 361, "#a56dff"),
    ("Avaliações", "Quem conhece, recomenda", "Veja o que nossos clientes dizem da loja.", "image-08-otimizada.webp", 256, 241, "#ffaf40"),
]

VALORES = [
    (IC_SPARK, "amarelo", "Criatividade acessível", "Produtos que dão vontade de criar, com preço que cabe no bolso."),
    (IC_CHECK, "azul", "Praticidade", "Encontre presentes, papelaria, roupas, brinquedos e muito mais em uma única loja."),
    (IC_HEART, "verde", "Atendimento humano", "Na loja ou no WhatsApp: vem cá que a gente te ajuda."),
    (IC_STORE, "laranja", "Tá aqui, é hoje", "Loja física em Santa Luzia: você leva na hora, sem esperar frete."),
]

REVIEWS = [
    ("Janaína Chagas Pereira dos Reis", "J", "", "31/12/2023", "Adorei o atendimento, pessoas super educadas e ótimos produtos."),
    ("Rayssa Silva", "R", "avatar-r", "30/12/2023", "Se você procura preço justo e variedade é o lugar certo!!! 🥰"),
    ("Luciana Alves de Oliveira", "L", "avatar-l", "30/12/2023", "Gostei muito da loja. Atendimento nota 10."),
    ("Viviane Silva supervisora pedagógica", "V", "", "Publicado no Google", "Loja muito boa. Variedade de produtos e atendimento diferenciado."),
    ("Lucilene Martins", "L", "", "Publicado no Google", "Ótima.Deus abençoe o ano de 2024"),
]

FAQ = [
    ("Vocês fazem atendimento pelo WhatsApp?", "Sim. Nossa equipe pode ajudar com produtos, disponibilidade e outras informações antes da sua visita."),
    ("Onde fica a Mundo Criativo?", "Estamos na R. Alto do Tanque, 1685 — Lj 01 — Nossa Sra. das Graças, Santa Luzia, MG — CEP 33030-120. Abra a rota pelo botão “Onde nos encontrar”."),
    ("Qual é o horário de funcionamento?", "De segunda a sábado, das 09h às 19h30, e aos domingos, das 09h às 12h. Em feriados, consulte a nossa equipe pelo WhatsApp antes da visita."),
    ("Quais produtos encontro na loja?", "Você encontra papelaria, presentes, roupas, brinquedos, eletrônicos, perfumaria, bijuterias, produtos para o lar e muito mais."),
    ("Como saber se um produto está disponível?", "Fale com nossa equipe pelo WhatsApp e consulte a disponibilidade do item que você procura."),
    ("Quais formas de pagamento são aceitas?", "Aceitamos Pix, dinheiro, cartão de débito e cartão de crédito."),
]

def cat_href(nome):
    return "#avaliacoes" if nome == "Avaliações" else zap(f"Olá! Vim pelo site da Mundo Criativo e gostaria de conhecer os produtos da categoria {nome}.")

faixa_items = "".join(
    f'<a class="faixa-item" href="#destaques" tabindex="-1"><img src="assets/{img}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"/><span>{n}</span></a>'
    for n, _, _, img, w, h, _ in CATS)

tiles = "\n".join(
    f'''<a class="tile" href="{e(cat_href(n))}" style="--tile:{cor}"{' ' + EXT if n != "Avaliações" else ""}>
<div class="tile-topo"><span class="tile-tag">{tag}</span><span class="tile-seta" aria-hidden="true">↗</span></div>
<div class="tile-visual"><img src="assets/{img}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"/></div>
<div class="tile-base"><h3>{n}</h3><p>{txt}</p></div>
</a>''' for n, tag, txt, img, w, h, cor in CATS)

valores = "\n".join(
    f'''<div class="valor sombra-{cor} reveal"><span class="valor-icone fundo-{cor}">{ic}</span><h3>{t}</h3><p>{txt}</p></div>'''
    for ic, cor, t, txt in VALORES)

reviews = "\n".join(
    f'''<article class="depo">
<div class="depo-topo"><span class="depo-avatar {av}" aria-hidden="true">{ini}</span><div><h3>{e(n)}</h3><div class="depo-meta"><span class="estrelas-google" role="img" aria-label="5 de 5 estrelas">★★★★★</span><span>{d}</span></div></div></div>
<p>“{e(t)}”</p>
</article>''' for n, ini, av, d, t in REVIEWS)

faq = "\n".join(f'<details class="faq-item"><summary>{e(p)}</summary><p>{e(r)}</p></details>' for p, r in FAQ)

nav_links = "".join(f'<a href="{h}">{l}</a>' for h, l in NAV)
footer_links = "".join(f'<a href="{h}">{l}</a>' for h, l in NAV)

HEAD = open(os.path.join(AQUI, "head.html"), encoding="utf-8").read()
if NATAL:
    HEAD = HEAD.replace('<link href="assets/site.min.css?v=20261128" rel="stylesheet"/>', '<link href="assets/site.min.css?v=20261129" rel="stylesheet"/>\n<link href="assets/natal.min.css?v=20261129" rel="stylesheet"/>')
    HEAD = HEAD.replace('<meta name="theme-color" content="#1f1f1f"/>', '<meta name="theme-color" content="#0c2219"/>')
import natal_html
HERO_NORMAL = None
HERO_NORMAL_TPL = f'''<section class="secao escura hero" id="inicio">
{SVG_BRILHO.format(cls="deco deco-amarelo hero-deco1")}
{SVG_BRILHO.format(cls="deco deco-azul hero-deco2")}
<span class="confete c1" aria-hidden="true"></span><span class="confete c2" aria-hidden="true"></span><span class="confete c3" aria-hidden="true"></span>
<div class="container hero-grid">
<div class="hero-texto">
<p class="eyebrow">{SVG_PIN} Santa Luzia · MG</p>
<h1 class="hero-titulo"><span class="script">Ative sua</span><span class="hero-titulo-forte">criatividade.</span></h1>
<p class="hero-lead">A loja de presentes, papelaria e acessórios mais criativa, e com os melhores preços, de Santa Luzia. Roupas, brinquedos, eletrônicos e muito mais num lugar só. ✨</p>
<div class="hero-acoes">
<a class="btn btn-zap" href="{e(ZAP_GERAL)}" {EXT}>{SVG_ZAP} Chama no WhatsApp</a>
<a class="btn btn-fantasma" href="#destaques">Ver categorias</a>
</div>
<ul class="hero-selos"><li>+3 anos em Santa Luzia</li><li>Loja familiar</li><li>Preço justo</li></ul>
</div>
<figure class="hero-foto-wrap">
<div class="hero-foto"><img src="assets/fachada-900.webp" srcset="assets/fachada-480.webp 480w, assets/fachada-900.webp 900w" sizes="(max-width: 860px) 100vw, 48vw" alt="Fachada da loja Mundo Criativo em Santa Luzia, com o letreiro colorido" width="900" height="720" fetchpriority="high" decoding="async"/></div>
<figcaption class="hero-carimbo">Onde cada visita é uma explosão de cores e alegria</figcaption>
</figure>
</div>
</section>'''

HERO_HTML = natal_html.hero(SVG_ZAP) if NATAL else HERO_NORMAL_TPL
NATAL_SECOES = natal_html.secoes(SVG_ZAP) if NATAL else ''
page = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
{HEAD}
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>

<!-- ==============================================================
  CABEÇALHO / NAVEGAÇÃO
============================================================== -->
<header class="header">
<div class="header-inner">
<a class="marca" href="#inicio" aria-label="Mundo Criativo — início"><img class="marca-emblema" src="assets/mc-globo.webp" alt="" width="44" height="43"/><span class="marca-nome">Mundo Criativo</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu-principal" aria-label="Abrir menu">{IC_MENU}{IC_X}</button>
<nav class="nav" id="menu-principal" aria-label="Menu principal">
{nav_links}
<a class="btn btn-zap nav-zap" href="{e(ZAP_GERAL)}" {EXT}>{SVG_ZAP}Chama no WhatsApp</a>
</nav>
</div>
<div class="arco-iris" aria-hidden="true"></div>
</header>

<main id="conteudo">
<!-- ==============================================================
  HERO
============================================================== -->
{HERO_HTML}

<!-- FAIXA ROLANTE DE CATEGORIAS -->
<div class="faixa">
<div class="container">
<div class="faixa-wrap" role="group" aria-label="Categorias da loja">
<div class="faixa-trilho"><div class="faixa-set">{faixa_items}</div><div class="faixa-set" aria-hidden="true">{faixa_items}</div></div>
</div>
</div>
</div>

{NATAL_SECOES}
<!-- ==============================================================
  DIFERENCIAIS
============================================================== -->
<section class="secao clara" id="vantagens">
<div class="container">
<div class="cabecalho reveal">
<p class="eyebrow eyebrow-escuro">Por que a Mundo Criativo?</p>
<h2 class="titulo">Criatividade, praticidade e <span class="realce-azul">preço justo</span>.</h2>
</div>
<div class="valores-grid">
{valores}
</div>
</div>
</section>

<!-- ==============================================================
  CATEGORIAS / PRODUTOS
============================================================== -->
<section class="secao branca" id="destaques">
<div class="container">
<div class="cat-cabecalho reveal">
<div>
<p class="kicker">Destaques da loja</p>
<h2 class="cat-titulo">Um mundo de possibilidades<br/>para você explorar.</h2>
</div>
<p class="cat-copy">De <span class="txt-laranja">papelaria</span> a <span class="txt-roxo">brinquedos</span>, de <span class="txt-vermelho">roupas</span> a <span class="txt-azul">eletrônicos</span>: encontre produtos para o dia a dia, para presentear e para deixar cada momento mais criativo.</p>
</div>
<div class="tiles">
{tiles}
</div>
</div>
</section>

<!-- ==============================================================
  MUNDO CRIATIVO EM SANTA LUZIA
============================================================== -->
<section class="secao sobre" id="loja">
<div class="container sobre-grid">
<div class="sobre-texto reveal">
<p class="kicker">Mundo Criativo em Santa Luzia</p>
<h2 class="sobre-titulo">Uma loja feita para você e toda a sua família.</h2>
<p><strong>A Mundo Criativo é uma loja familiar em Santa Luzia, MG, há mais de três anos fazendo parte do dia a dia de nossos clientes.</strong></p>
<p>Aqui você encontra papelaria, presentes, brinquedos, bijuterias, perfumaria, roupas masculinas, femininas e infantis, roupas de cama, produtos para o lar e muito mais. Tudo em um só lugar.</p>
<p>Trabalhamos com <strong>atendimento personalizado, variedade e preços acessíveis</strong>, buscando a cada dia evoluir nosso atendimento, ampliar nossas opções e tornar cada visita ainda mais especial.</p>
<p><strong>Venha conhecer a Mundo Criativo e descubra uma loja cheia de cores, novidades e opções para você e sua família.</strong></p>
<div class="sobre-stats"><div>+3 anos no mercado</div><div>Loja familiar</div><div>Atendimento personalizado</div><div>Preços acessíveis</div></div>
<div class="sobre-acoes">
<a class="btn2 btn2-zap" href="{e(ZAP_GERAL)}" {EXT}>{SVG_ZAP} Falar com a gente no WhatsApp</a>
<a class="btn2 btn2-mapa" href="{MAPA}" {EXT}>{SVG_PIN} Onde nos encontrar</a>
<a class="btn2 btn2-escuro" href="{e(INSTA)}" {EXT}><span class="insta-badge">{SVG_INSTA}</span> Conhecer o Instagram ↗</a>
</div>
</div>
<figure class="foto-loja reveal">
<img src="assets/image-09-otimizada.webp" alt="Fachada da loja Mundo Criativo em Santa Luzia, Minas Gerais" width="685" height="1326" loading="lazy" decoding="async"/>
<figcaption class="foto-selo"><small>Nossa loja física</small><b>Santa Luzia · MG</b></figcaption>
</figure>
</div>
</section>

<!-- ==============================================================
  PLANEJE SUA VISITA
============================================================== -->
<section class="secao visita" id="visite-nos">
<div class="container visita-grid">
<div class="visita-box visita-texto reveal">
<p class="kicker">Visite a Mundo Criativo</p>
<h2>Planeje sua visita.</h2>
<p>Estamos na R. Alto do Tanque, 1685 — Lj 01 — Nossa Sra. das Graças, Santa Luzia, MG — CEP 33030-120. Confira nossos horários e abra a rota no Google Maps para chegar até a loja com facilidade.</p>
<div class="visita-acoes">
<a class="btn2 btn2-zap" href="{MAPA}" {EXT}>{SVG_PIN} Onde nos encontrar</a>
<a class="btn2 btn2-linha" href="{e(ZAP_HORARIO)}" {EXT}>Confirmar pelo WhatsApp</a>
</div>
</div>
<div class="visita-box horarios reveal" aria-label="Horário de funcionamento da Mundo Criativo">
<div class="horarios-topo"><span class="horarios-icone">{SVG_RELOGIO}</span><strong>Horário de funcionamento</strong></div>
<dl>
<div class="hora-linha"><dt>Segunda a sábado</dt><dd>09h às 19h30</dd></div>
<div class="hora-linha"><dt>Domingo</dt><dd>09h às 12h</dd></div>
</dl>
<p class="hora-nota">Em feriados, consulte a nossa equipe pelo WhatsApp antes da visita.</p>
</div>
</div>
</section>

<!-- AVALIE NO GOOGLE -->
<section class="google-faixa" aria-label="Avalie a Mundo Criativo no Google">
<div class="container">
<div class="google-box reveal">
<div>
<h2>Já conhece a Mundo Criativo?</h2>
<p>Conte como foi sua experiência e ajude outras pessoas a conhecerem nossa loja.</p>
<span class="estrelas-google" aria-hidden="true">★★★★★</span>
<small>Sua opinião faz a diferença</small>
</div>
<a class="btn2 btn2-escuro" href="{AVALIAR}" {EXT}>★ Avaliar no Google</a>
</div>
</div>
</section>

<!-- ==============================================================
  AVALIAÇÕES
============================================================== -->
<section class="secao branca" id="avaliacoes">
<div class="container">
<div class="reviews-intro reveal">
<span class="estrelas-google estrelas-grandes" aria-hidden="true">★★★★★</span>
<p class="kicker">Avaliações reais no Google</p>
<h2>A experiência de quem já conhece a Mundo Criativo.</h2>
<p>Atendimento, variedade e preço justo fazem parte do que nossos clientes destacam. Veja alguns comentários publicados no Google.</p>
</div>
<div class="carrossel" role="region" aria-label="Comentários de clientes no Google — role para o lado para ver mais" tabindex="0">
{reviews}
</div>
<div class="reviews-cta reveal">
<div class="reviews-cta-texto"><strong>Já comprou com a gente?</strong><span>Conte como foi sua experiência e ajude outras pessoas a conhecerem nossa loja.</span></div>
<div class="reviews-cta-acoes">
<a class="btn2 btn2-escuro" href="{AVALIAR}" {EXT}>★ Avaliar a Mundo Criativo no Google</a>
<a class="btn2 btn2-zap" href="{e(ZAP_EQUIPE)}" {EXT}>{SVG_ZAP} Falar conosco</a>
</div>
<div class="reviews-cta-foto" aria-hidden="true"><img src="assets/fachada-hero-nova-otimizada.webp" alt="" width="669" height="1025" loading="lazy" decoding="async"/></div>
</div>
</div>
</section>

<!-- ==============================================================
  REDES SOCIAIS
============================================================== -->
<section class="secao escura redes" id="instagram">
{SVG_BRILHO.format(cls="deco deco-amarelo redes-deco1")}
{SVG_BRILHO.format(cls="deco deco-verde redes-deco2")}
<div class="container redes-inner reveal">
<p class="eyebrow">Nos acompanhe</p>
<h2 class="titulo titulo-claro">Um pouquinho da Mundo Criativo <span class="realce-amarelo">todo dia</span>.</h2>
<p class="redes-lead">Novidades, achadinhos, ideias de presente e os bastidores da loja. Vem seguir a gente!</p>
<a class="handle" href="{e(INSTA)}" {EXT}>@mundocriativo_oficiall ↗</a>
<div class="redes-links"><a href="{e(INSTA)}" {EXT}>Instagram</a><a href="{TIKTOK}" {EXT}>TikTok</a><a href="{PINTEREST}" {EXT}>Pinterest</a></div>
</div>
</section>

<!-- ==============================================================
  DÚVIDAS FREQUENTES
============================================================== -->
<section class="secao branca" id="duvidas">
<div class="container">
<div class="faq-topo reveal">
<p class="kicker">Dúvidas frequentes</p>
<h2>Antes de visitar ou comprar.</h2>
<p>Algumas respostas rápidas para facilitar seu contato com a Mundo Criativo.</p>
</div>
<div class="faq-lista">
{faq}
</div>
<div class="faq-cta">
<div><strong>Ainda ficou com alguma dúvida?</strong><span>Fale diretamente com a nossa equipe.</span></div>
<a class="btn2 btn2-zap" href="{e(ZAP_GERAL)}" {EXT}>Falar no WhatsApp</a>
</div>
</div>
</section>
</main>

<!-- ==============================================================
  RODAPÉ
============================================================== -->
<footer class="footer">
<div class="arco-iris" aria-hidden="true"></div>
<div class="container footer-grid">
<div class="footer-marca">
<img src="assets/image-01-otimizada.webp" alt="Mundo Criativo — Papelaria, roupas e utensílios" width="600" height="465" loading="lazy" decoding="async"/>
</div>
<div class="footer-col"><h3>Navegue</h3>{footer_links}</div>
<div class="footer-col"><h3>Contato</h3>
<a href="{e(ZAP_GERAL)}" {EXT}>WhatsApp (31) 98963-0087</a>
<a href="{MAPA}" {EXT}>R. Alto do Tanque, 1685 — Santa Luzia/MG</a>
<a href="{e(INSTA)}" {EXT}>Instagram</a>
<a href="{TIKTOK}" {EXT}>TikTok</a>
<a href="{PINTEREST}" {EXT}>Pinterest</a>
</div>
</div>
<a class="zap-flutuante" href="{e(ZAP_GERAL)}" {EXT} aria-label="Conversar no WhatsApp">{SVG_ZAP}</a>
<p class="footer-base">© <time id="ano">2026</time> Mundo Criativo · Santa Luzia/MG · <span class="slogan">Ative sua criatividade</span></p>
</footer>

<script src="assets/app.min.js?v=20261129" defer></script>
</body>
</html>
'''
open(OUT, "w", encoding="utf-8").write(page)
print("ok", len(page))
