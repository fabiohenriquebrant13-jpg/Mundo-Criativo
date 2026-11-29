MUNDO CRIATIVO | Site institucional — revisão visual 07/11/2026

Abra index.html para visualizar.

Modificações:
- Fundo inicial preto da marca, com a fachada real preservada em destaque.
- Retirada da etiqueta no início da seção hero; descrição ampliada.
- Botão do WhatsApp verde da identidade visual.
- Seis cartões de produtos inspirados no site de referência: cards amplos, etiquetas, ícones originais, cantos arredondados e seta de acesso.
- Cartões clicáveis, abrindo conversa da categoria no WhatsApp (Avaliações rola à seção de avaliações).
- Revisão de espaçamento desktop e mobile.
- Sessão de visita com verde como cor principal de realce.
- Bloco pós-avaliações redesenhado para incluir foto da loja e CTAs.
- Título "Nos acompanhe" ampliado e com contraste maior.

Arquivos: index.html (principal), Mundo-Criativo-Site-Institucional.html (cópia), assets/mundo-identidade.css (estilos), assets/ (imagens e fontes), manual PDF.

OBS: não foram adicionadas fotos de produtos não fornecidas; cada cartão utiliza um ícone original do site.
Não foi feita publicação no servidor do site oficial.

Atualização do cabeçalho:
- Fundo preto da marca (#1F1F1F), inclusive menu mobile.
- Nome, subtítulo e links em branco para contraste.
- Botão verde do WhatsApp preservado.

Atualização da fachada sem zoom:
- Retorna à imagem original otimizada, sem ampliação por recorte.
- Enquadramento integral no banner com object-fit: contain.
- Fundo discreto com desfoque apenas nas faixas laterais, para não deixar áreas vazias.
- Altura do banner ajustada também para telas menores.


Melhorias de acessibilidade, desempenho e SEO — 07/11/2026:
- Menu com aria-expanded, Escape e navegação de foco.
- Avaliações acessíveis por foco e setas; nomes dos cartões e contraste corrigidos.
- Imagens responsivas WebP com dimensões, logo menor e favicon.
- CSS e JavaScript legíveis em assets/base.css, assets/mundo-identidade.css e assets/app.js.
- Produção usa assets/site.min.css e assets/app.min.js (atualizar esses arquivos ao alterar suas fontes).
- URL oficial configurada: https://www.mundocriativooficiall.com.br/
- Endereço fornecido pelo responsável: R. Alto do Tanque, 1685 - Lj 01 - Nossa Sra. das Graças, Santa Luzia - MG, 33030-120.
- Canonical, compartilhamento e dados Store usam a URL oficial; dependem de o domínio estar conectado à hospedagem.
- Não foram alterados DNS nem serviço de hospedagem.


Correções de celular — logos e botões:
- Logos do cabeçalho, rodapé e Instagram mantêm altura automática e proporção original.
- Rodapé móvel com logo acima do texto; Instagram sem imagem sobreposta ao texto.
- WhatsApp no cabeçalho móvel usa ícone com nome acessível, sem invadir o nome da loja.
- Em celular/tablet até 768 px, atalhos sociais ficam no fluxo ao final da página, sem cobrir textos ou botões. Em desktop, atalhos flutuantes preservados.
- Testes em 320, 360, 375, 390, 414, 768 e 1440 px; axe-core sem violações nas leituras estabilizadas de 375 e 1440 px.

Correção do texto Nos acompanhe:
- Removido recorte herdado de cantos arredondados no contêiner da seção Instagram.
- Texto integral conferido em 375, 692 e 1440 px, sem alterar as imagens ou demais seções.

Avaliações reais adicionadas — consulta em 07/11/2026:
- Viviane Silva supervisora pedagógica: 5 estrelas; comentário transcrito do Google Maps.
- Lucilene Martins: 5 estrelas; comentário transcrito do Google Maps.
- Perfil conferido pelo endereço e telefone da loja. O Google exibia 4,9/5 e 18 avaliações na consulta; as notas públicas podem mudar.
- O site tem cinco comentários selecionados, não uma sincronização automática com o Google. As novas avaliações não exibem data exata porque o Google mostrou somente uma data relativa.


REBRANDING — Manual de Marca 2026 — 28/11/2026
Visual refeito a partir do Manual de Marca (mesmo protótipo aprovado no Floot).
Novo:
- Cabeçalho preto com emblema do globo (assets/mc-globo.webp), nome em Clicker Script com arco-íris e linha arco-íris.
- Hero "Ative sua criatividade." com foto da fachada em moldura arco-íris e selo amarelo.
- Seção de diferenciais: Criatividade acessível, Praticidade, Atendimento humano e "Tá aqui, é hoje".
- Seção "Nos acompanhe" escura e centralizada; rodapé com logo e assinatura "Qualquer coisa, tô aqui! 💛".
Mantido como na versão aprovada (a pedido do responsável):
- Faixa rolante de categorias e cartões de categorias (fundo bege, etiqueta, seta, ícone em círculo).
- Seções "Mundo Criativo em Santa Luzia", "Planeje sua visita", faixa amarela do Google, Avaliações e Dúvidas.
- Carrossel de avaliações agora com barra de rolagem visível.
- Até 768 px, o botão do WhatsApp fica no fim da página (não cobre textos nem botões).
Removidos do layout: faixa "Onde cada visita é uma explosão de cores e alegria" com foto (a frase virou o selo do hero) e o bloco de formas de pagamento da seção de vantagens (as formas de pagamento seguem nas Dúvidas).
Arquivos: assets/mundo-identidade.css (fontes locais + tokens), assets/base.css (layout), assets/app.js (menu, Esc, animação de entrada).
Produção: assets/site.min.css (= mundo-identidade.css + base.css) e assets/app.min.js — atualizar ao editar as fontes.
Testes locais em 375, 768 e 1440 px: sem rolagem horizontal, sem imagens quebradas, sem erros no console; menu móvel com aria-expanded, Esc e fechamento ao navegar; Dúvidas abrem e fecham.
Não foi feita publicação no servidor do site oficial.


CAMPANHA DE NATAL — "Natal em família" — 29/11/2026
Liga/desliga: em build_html.py (fora do pacote) a constante NATAL; no pacote, o modo Natal
corresponde a: topo .n-hero no lugar do hero normal, blocos .n-natal depois da faixa rolante,
link "Natal 🎄" no menu e assets/natal.min.css no <head>. Para voltar ao site normal em janeiro,
restaure o index.html do commit anterior à campanha (ou gere com NATAL = False).
Blocos: topo com família, neve e pisca-pisca + contagem regressiva (app.js); coleção (Árvores,
Pisca-pisca, Para Ela, Para Ele, Para as Crianças); árvores; pisca-pisca; presentes por pessoa;
amigo secreto (até R$ 20/30/50/100); mensagem final com aviso de horários de fim de ano.
Fotos em assets/natal/*.webp: geradas por IA, meramente ilustrativas (aviso no rodapé da campanha).
Fonte extra: Fraunces (OFL), local em assets/fonts/.
Polimento com as skills de design (29/11/2026):
- Emil Kowalski: botões e cartões afundam ao clicar (scale .97), efeitos de passar o mouse só em telas com ponteiro, curva ease-out forte, durações curtas.
- Impeccable: sem etiquetas acima dos títulos nas seções de Natal, check desenhado em SVG, sem vidro decorativo, seleção de texto nas cores da marca, etiquetas dos cartões de categoria com no mínimo 10 px.
- Taste: uma única entrada animada no topo (no lugar de cada bloco surgir ao rolar), fotos de Natal em 480/768/1024 px com srcset. copy-lint: 0 FAIL.
Mantidos por decisão de marca: brilho das lâmpadas do pisca-pisca, itálico serifado nos títulos de Natal, sombras deslocadas e etiquetas das seções aprovadas, 4 famílias de fonte durante a campanha.
No celular, a foto da família aparece inteira no topo e o texto fica abaixo.
Removida do rodapé e da mensagem final a frase "Qualquer coisa, tô aqui!" (pedido do responsável).
