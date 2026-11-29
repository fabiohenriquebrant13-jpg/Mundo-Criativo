"""Blocos HTML da campanha "Natal em família" (usados por build_html.py quando NATAL = True)."""
import html
from urllib.parse import quote

WA = "https://wa.me/5531989630087"
EXT = 'target="_blank" rel="noopener"'
e = lambda s: html.escape(s, quote=True)


def zap(t):
    return e(f"{WA}?text={quote('Olá! Vim pelo site da Mundo Criativo e ' + t, safe='')}")


LARGURA = {"natal-familia": 1024, "natal-arvore": 1024, "natal-pisca": 1024, "natal-ela": 768,
           "natal-ele": 1024, "natal-criancas": 768, "natal-presentes": 1024}


def img(nome, sizes):
    """src + srcset + sizes para as fotos de Natal (480, 768 e original)."""
    w = LARGURA[nome]
    partes = [f"assets/natal/{nome}-480.webp 480w"]
    if w > 768:
        partes.append(f"assets/natal/{nome}-768.webp 768w")
    partes.append(f"assets/natal/{nome}.webp {w}w")
    return f'src="assets/natal/{nome}.webp" srcset="{", ".join(partes)}" sizes="{sizes}"'


def neve(n=36):
    flocos = []
    for i in range(n):
        left = (i * 37) % 100
        size = 3 + ((i * 7) % 6)
        delay = -((i * 1.7) % 14)
        dur = 9 + ((i * 5) % 9)
        drift = ((i % 5) - 2) * 14
        op = 0.45 + ((i * 3) % 5) / 10
        flocos.append(
            f'<span class="n-floco" style="left:{left}%;width:{size}px;height:{size}px;opacity:{op:.2f};'
            f'animation-delay:{delay:.1f}s;animation-duration:{dur}s;--drift:{drift}px"></span>')
    return f'<div class="n-neve" aria-hidden="true">{"".join(flocos)}</div>'


def luzes(n=22):
    return '<div class="n-luzes" aria-hidden="true">' + '<span class="n-lampada"></span>' * n + "</div>"


def hero(svg_zap):
    return f'''<section class="n-hero" id="inicio">
<img class="n-hero-foto" {img("natal-familia", "(max-width: 860px) 100vw, 70vw")} alt="Família reunida na sala abrindo presentes ao lado da árvore de Natal iluminada" width="1024" height="1024" fetchpriority="high" decoding="async"/>
<div class="n-hero-veu" aria-hidden="true"></div>
{luzes()}
{neve()}
<div class="container">
<h1 class="n-hero-titulo n-entra"><span class="script">Natal</span><span class="n-serifa">em <em>família</em></span></h1>
<p class="n-hero-lead n-entra">Um momento único no ano merece ser vivido de perto. Árvore montada, pisca-pisca aceso e um presente escolhido com carinho pra cada pessoa que você ama. Aqui na Mundo Criativo, em Santa Luzia, a gente ajuda com tudo isso. ✨</p>
<div class="n-hero-acoes n-entra">
<a class="n-btn n-btn-vermelho" href="{zap('quero ideias de presente de Natal. 🎄')}" {EXT}>{svg_zap} Quero ideias de presente</a>
<a class="n-btn n-btn-vidro" href="#natal-decoracao">Árvores e pisca-pisca</a>
</div>
<div class="n-contagem n-entra" id="n-contagem" aria-live="polite" hidden><span class="n-contagem-numero"></span><span class="n-contagem-texto"></span></div>
</div>
<div class="n-hero-chao" aria-hidden="true"></div>
</section>'''


ATALHOS = [
    ("#natal-decoracao", "Árvores de Natal", "O coração da casa no fim de ano.", "natal-arvore"),
    ("#natal-pisca", "Pisca-pisca", "Luz pra janela, árvore e fachada.", "natal-pisca"),
    ("#natal-ela", "Para Ela", "Perfumes, bijuterias e moda.", "natal-ela"),
    ("#natal-ele", "Para Ele", "Roupas, eletrônicos e perfumes.", "natal-ele"),
    ("#natal-criancas", "Para as Crianças", "Brinquedos e papelaria.", "natal-criancas"),
]

PESSOAS = [
    ("natal-ela", "Para Ela", "Pra ela se sentir lembrada", "Mãe, esposa, avó, irmã, amiga: um mimo que combina com o jeitinho dela.",
     ["Perfumaria", "Bijuterias", "Roupas femininas", "Presentes"], "natal-ela",
     "Perfume, bijuterias, cachecol vermelho e presentes embrulhados ao lado da árvore", "quero ideias de presente de Natal para ela. 🎁", ""),
    ("natal-ele", "Para Ele", "Pra ele abrir com um sorriso", "Pai, marido, avô, irmão, amigo: presentes úteis e com estilo.",
     ["Roupas masculinas", "Eletrônicos", "Perfumaria", "Acessórios"], "natal-ele",
     "Camisa xadrez, fone de ouvido, relógio, carteira e perfume junto a um presente verde", "quero ideias de presente de Natal para ele. 🎁", "n-pessoa-verde"),
    ("natal-criancas", "Para as Crianças", "Pra criançada acordar correndo", "Filhos, sobrinhos, netos e afilhados: diversão que dura o ano todo.",
     ["Brinquedos", "Papelaria", "Roupas infantis", "Kits de colorir"], "natal-criancas",
     "Duas crianças de pijama vermelho abrindo presentes com ursinho, blocos e lápis de cor", "quero ideias de presente de Natal para as crianças. 🎁", "n-pessoa-dourado"),
]

PISCA = ["Colorido", "Branco quente", "Pra árvore", "Pra janela e fachada"]
FAIXAS = ["20", "30", "50", "100"]


def secoes(svg_zap):
    atalhos = "\n".join(
        f'<a class="n-atalho" href="{h}"><span class="n-atalho-foto"><img {img(im, "(max-width: 600px) 50vw, (max-width: 1100px) 33vw, 240px")} alt="" width="1024" height="1024" loading="lazy" decoding="async"/></span>'
        f'<span class="n-atalho-titulo">{t}</span><span class="n-atalho-texto">{tx}</span><span class="n-atalho-link">Ver opções <span aria-hidden="true">→</span></span></a>'
        for h, t, tx, im in ATALHOS)
    pessoas = "\n".join(
        f'''<article class="n-pessoa {cls}" id="{pid}">
<figure class="n-pessoa-foto"><img {img(im, "(max-width: 960px) 100vw, 380px")} alt="{e(alt)}" width="1024" height="1024" loading="lazy" decoding="async"/><figcaption class="n-pessoa-rotulo">{rot}</figcaption></figure>
<div class="n-pessoa-corpo"><h3>{tit}</h3><p>{tx}</p><ul class="n-tags">{''.join(f'<li>{t}</li>' for t in tags)}</ul>
<a class="n-btn n-btn-zap" href="{zap(msg)}" {EXT}>{svg_zap} Gostei, quero ver opções</a></div>
</article>''' for pid, rot, tit, tx, tags, im, alt, msg, cls in PESSOAS)
    pisca = "".join(f'<a class="n-opcao" href="{zap("quero ver pisca-pisca " + p.lower() + ". ✨")}" {EXT}>{p}</a>' for p in PISCA)
    precos = "".join(f'<a class="n-preco" href="{zap(f"quero ideias de presente de amigo secreto até R$ {v}. 🎁")}" {EXT}>Até R$ {v}</a>' for v in FAIXAS)
    return f'''<div class="n-natal">
<!-- NATAL · coleção -->
<section class="n-colecao" aria-labelledby="natal-comecar">
<div class="container">
<div class="n-cabecalho"><h2 class="n-titulo" id="natal-comecar">Tudo pro seu Natal, <em>num lugar só</em></h2><p class="n-subtitulo">Da árvore ao último laço do presente. Escolha por onde começar.</p></div>
<div class="n-atalhos">
{atalhos}
</div>
</div>
</section>

<!-- NATAL · árvores -->
<section class="n-decoracao" id="natal-decoracao">
<div class="container n-split">
<figure class="n-split-foto"><img {img("natal-arvore", "(max-width: 860px) 100vw, 560px")} alt="Árvore de Natal decorada e iluminada com presentes embaixo" width="1024" height="1024" loading="lazy" decoding="async"/><figcaption>A árvore é o coração da casa</figcaption></figure>
<div class="n-split-texto">
<h2 class="n-titulo">Monte a árvore <em>que a sua família</em> vai lembrar</h2>
<p>Árvore, bolas, laços, ponteira e tudo o que falta pra montar junto, do jeito de vocês. Conta o espaço da sua sala e a gente sugere o tamanho e as cores que combinam.</p>
<ul class="n-checks"><li>Árvores de Natal de vários tamanhos</li><li>Bolas, enfeites, laços e ponteiras</li><li>Ajuda pra escolher pelo WhatsApp</li></ul>
<div class="n-acoes">
<a class="n-btn n-btn-vermelho" href="{zap('quero ver as opções de árvore de Natal. 🎄')}" {EXT}>{svg_zap} Ver árvores de Natal</a>
<a class="n-btn n-btn-linha" href="{zap('quero ver enfeites e bolas de Natal. 🎄')}" {EXT}>Ver enfeites</a>
</div>
</div>
</div>
</section>

<!-- NATAL · pisca-pisca -->
<section class="n-pisca" id="natal-pisca">
{luzes(26)}
{neve(20)}
<div class="container n-split n-split-invertido">
<figure class="n-split-foto"><img {img("natal-pisca", "(max-width: 860px) 100vw, 560px")} alt="Pisca-pisca colorido contornando uma janela com neve lá fora" width="1024" height="1024" loading="lazy" decoding="async"/></figure>
<div class="n-split-texto">
<h2 class="n-titulo n-titulo-claro">Pisca-pisca pra <em>acender</em> a casa toda</h2>
<p>Na árvore, na janela, na varanda ou na fachada: o pisca-pisca é o que faz a casa avisar a rua que o Natal chegou. Escolha o tipo e a gente mostra o que tem na loja.</p>
<div class="n-opcoes">{pisca}</div>
</div>
</div>
</section>

<!-- NATAL · presentes por pessoa -->
<section class="n-pessoas-secao" id="presentes">
<div class="container">
<div class="n-cabecalho"><h2 class="n-titulo">Um presente <em>pra cada pessoa</em> que você ama</h2><p class="n-subtitulo">Escolha pra quem é e a nossa equipe manda sugestões direto no WhatsApp.</p></div>
<div class="n-pessoas">
{pessoas}
</div>
</div>
</section>

<!-- NATAL · amigo secreto -->
<section class="n-amigo" aria-labelledby="amigo-secreto-titulo">
{neve(24)}
<div class="container">
<img class="n-amigo-img" {img("natal-presentes", "(max-width: 860px) 260px, 380px")} alt="" width="1024" height="1024" loading="lazy" decoding="async"/>
<div class="n-amigo-texto">
<h2 class="n-titulo n-titulo-claro" id="amigo-secreto-titulo">Amigo secreto? <em>A gente resolve.</em></h2>
<p>Diz quanto quer gastar e a gente separa ideias certeiras. Vale pra lembrancinha também. 💛</p>
<div class="n-precos">{precos}</div>
</div>
</div>
</section>

<!-- NATAL · mensagem -->
<section class="n-mensagem">
{neve(16)}
<div class="container">
<p class="n-mensagem-texto">“O melhor do Natal é <em>estar junto.</em> O presente é só o laço.”</p>
<p class="n-aviso">🎄 Fim de ano: confirme pelo <a href="{zap('quero saber os horários de fim de ano da loja.')}" {EXT}>WhatsApp</a> os horários especiais de dezembro e dos feriados. Imagens meramente ilustrativas.</p>
</div>
</section>
</div>'''
