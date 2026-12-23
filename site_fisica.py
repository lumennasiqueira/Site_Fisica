#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GERADOR DO SITE DE FÍSICA  (bilíngue: Português / English)
==========================================================

Como usar:
    1. Edite a PARTE 1 (conteúdo) abaixo — textos, novidades, publicações...
    2. Rode no terminal:   python3 site_fisica.py
    3. Abra o arquivo index.html que aparece na mesma pasta.

Só usa a biblioteca padrão do Python (nada para instalar).

IDIOMAS
    No topo do site há um seletor "Português | English". Cada texto aqui pode ser:
      • uma string simples          → aparece igual nos dois idiomas
            "titulo": "[SEU NOME]"
      • um dicionário pt/en          → cada idioma mostra a sua versão
            "titulo": {"pt": "Física Básica", "en": "Basic Physics"}
    Se faltar o "en", o site mostra o texto em português também no inglês.
    O site abre no idioma do navegador da pessoa e lembra a última escolha.

Dicas:
    • Nos textos você pode usar HTML simples: <em>itálico</em>, <strong>negrito</strong>,
      <a href="https://...">link</a>.
    • Links internos para outras páginas do site usam "#id-da-pagina", ex.: "#astrofisica".
    • Os textos DENTRO das figuras ficam em inglês nos dois idiomas.
"""

import json
import math
import random
from pathlib import Path


# ╔══════════════════════════════════════════════════════════════════════╗
# ║  PARTE 1 — CONTEÚDO DO SITE  (edite aqui)                            ║
# ╚══════════════════════════════════════════════════════════════════════╝

SITE = {
    "titulo": {"pt": "Condensado de Bose-Astro", "en": "Bose-Astro Condensate"},
    "titulo_aba_navegador": {"pt": "Condensado de Bose-Astro", "en": "Bose-Astro Condensate"},
    "rotulo": {"pt": "Física · pesquisa e ensino", "en": "Physics · research and teaching"},
    "universidade": {"pt": "Universidade Federal do Ceará", "en": "Federal University of Ceará"},
    "programa": {"pt": "PPGFis/UFC", "en": "PPGFis/UFC"},
    "ano": "2026",
    "idioma_padrao": "navegador",   # "pt", "en" ou "navegador" (segue o idioma do navegador)
    "arquivo_saida": "index.html",
}

# Cores do site (hexadecimal). O gradiente do cabeçalho vai de grad_inicio a grad_fim.
CORES = {
    "roxo_escuro": "#3A1070",
    "roxo_medio": "#6B35C0",
    "roxo_claro": "#A07FD8",
    "azul_escuro": "#1A3A8C",
    "azul_medio": "#2B5FD9",
    "fundo": "#FFFFFF",
    "fundo_suave": "#F6F3FD",
    "texto": "#1B1530",
    "texto_suave": "#5E5478",
    "borda": "#E6E0F5",
    "grad_inicio": "#3A1070",
    "grad_fim": "#1A3A8C",
}

# Autores — aparecem no Início, no Contato, no cabeçalho, no menu e no rodapé.
AUTORES = [
    {
        "nome": "Emanoel Messias de Lima Barbosa",
        "inicial": "E",                                   # letra do círculo (ou iniciais)
        "descricao": {"pt": "Doutorando em Física · Teoria da Matéria Condensada",
                      "en": "PhD student in Physics · Condensed Matter Theory"},
        "email": "[emanoel@fisica.ufc.br]",
        "lattes": "http://lattes.cnpq.br/3222221230802573",                                    # "" para esconder
        "orcid": "https://orcid.org/0009-0000-3084-005X",
    },
    {
        "nome": "Lumenna da Silva Siqueira",
        "inicial": "L",
        "descricao": {"pt": "[Doutoranda em Física · Astrofísica]",
                      "en": "[PhD student in Physics · Astrophysics]"},
        "email": "[lumenna@fisica.ufc.br]",
        "lattes": "https://lattes.cnpq.br/2642554611596178",
        "orcid": "https://orcid.org/0009-0008-7024-2802",
    },
]

# Texto de apresentação (página Início)
SOBRE = {
    "titulo": {"pt": "Olá, que bom ter você por aqui!",
               "en": "Hi, we're glad you're here!"},
    "destaque": {
        "pt": ("Somos Lumenna e Emanoel, doutorandos em Física na "
               "Universidade Federal do Ceará. Criamos este espaço para reunir o que estudamos, "
               "pesquisamos e ensinamos."),
        "en": ("We are Lumenna and Emanoel, PhD students in Physics at "
               "Federal University of Ceará. We built this space to gather what we study, research "
               "and teach."),
    },
    "paragrafos": [
        {"pt": "[Conte um pouco da história de vocês: como começou o interesse pela física, o que os "
               "motivou a criar o site e para quem ele foi pensado — estudantes, professores ou curiosos.]",
         "en": "[Tell a bit of your story: how your interest in physics began, what led you to create "
               "this site and who it is for — students, teachers or curious readers.]"},
        {"pt": "[Um parágrafo sobre o que vocês pesquisam hoje, em linguagem simples: matéria condensada, "
               "astrofísica e a produção de materiais para o ensino.]",
         "en": "[A paragraph about what you research today, in plain language: condensed matter, "
               "astrophysics and teaching materials.]"},
    ],
}

# Novidades — a PRIMEIRA da lista é a mais recente (fica no topo, com bolinha cheia).
# Formato: (data, texto, link opcional) — link = (texto do link, "#pagina" ou URL) ou None
NOVIDADES = [
    ({"pt": "dez 2026", "en": "Dec 2026"},
     {"pt": "O site está no ar! Aos poucos vamos reunir aqui notas, artigos e ferramentas.",
      "en": "The site is live! Little by little we'll gather notes, papers and tools here."},
     None),
    ({"pt": "[mês ano]", "en": "[month year]"},
     {"pt": "[Artigo submetido / aceito em …]", "en": "[Paper submitted / accepted in …]"},
     ({"pt": "Ver publicações", "en": "See publications"}, "#materia-condensada")),
    ({"pt": "[mês ano]", "en": "[month year]"},
     {"pt": "[Apresentação em evento, seminário ou escola de verão.]",
      "en": "[Talk at a conference, seminar or summer school.]"},
     None),
    ({"pt": "[mês ano]", "en": "[month year]"},
     {"pt": "[Nova nota de aula publicada.]", "en": "[New lecture note published.]"},
     ({"pt": "Ler em Física Básica", "en": "Read in Basic Physics"}, "#fisica-basica")),
]

# ── Exemplo de simulação para usar num bloco "html" de subpágina ──
# Textos do controle em dois idiomas: use <span data-l="pt">…</span><span data-l="en">…</span>.
# Textos desenhados dentro da figura ficam em inglês.
SIMULACAO_PENDULO = """
<div class="sim" id="sim-pendulo">
  <canvas class="sim-tela" role="img" aria-label="Simple pendulum animation"></canvas>
  <div class="sim-controles">
    <label><span><span data-l="pt">Comprimento</span><span data-l="en">Length</span> L</span>
      <output id="pend-Lv">1.0 m</output><input type="range" id="pend-L" min="0.2" max="2.5" step="0.1" value="1.0"></label>
    <label><span><span data-l="pt">Amplitude</span><span data-l="en">Amplitude</span> θ₀</span>
      <output id="pend-Av">15°</output><input type="range" id="pend-A" min="2" max="30" step="1" value="15"></label>
    <p class="sim-resultado"><span data-l="pt">Período</span><span data-l="en">Period</span>
      T ≈ 2π√(L/g) = <strong id="pend-T">2.01 s</strong></p>
    <button type="button" class="sim-botao" id="pend-pausa"><span data-l="pt">Pausar</span><span data-l="en">Pause</span></button>
  </div>
</div>
<script>
{
  const box = document.getElementById('sim-pendulo');
  const cv = box.querySelector('canvas'), ctx = cv.getContext('2d');
  const inL = document.getElementById('pend-L'), inA = document.getElementById('pend-A');
  const g = 9.81;
  let rodando = !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  let t = 0, antes = performance.now();
  const botao = document.getElementById('pend-pausa');
  const rotuloBotao = () => botao.innerHTML = rodando
    ? '<span data-l="pt">Pausar</span><span data-l="en">Pause</span>'
    : '<span data-l="pt">Continuar</span><span data-l="en">Play</span>';
  botao.addEventListener('click', () => { rodando = !rodando; rotuloBotao(); });
  rotuloBotao();
  const quadro = (agora) => {
    if (rodando) t += (agora - antes) / 1000;
    antes = agora;
    const W = cv.clientWidth, H = cv.clientHeight;
    if (W && H) {
      const dpr = window.devicePixelRatio || 1;
      if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) {
        cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const L = +inL.value, A = +inA.value * Math.PI / 180, w = Math.sqrt(g / L);
      document.getElementById('pend-Lv').textContent = L.toFixed(1) + ' m';
      document.getElementById('pend-Av').textContent = inA.value + '°';
      document.getElementById('pend-T').textContent = (2 * Math.PI / w).toFixed(2) + ' s';
      const th = A * Math.cos(w * t);
      const px = W / 2, py = 24, escala = (H - 70) / 2.5, r = L * escala;
      const bx = px + r * Math.sin(th), by = py + r * Math.cos(th);
      ctx.clearRect(0, 0, W, H);
      ctx.fillStyle = '#E6E0F5'; ctx.fillRect(px - 60, py - 8, 120, 8);
      ctx.setLineDash([4, 5]); ctx.strokeStyle = '#A07FD8'; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, py + r + 20); ctx.stroke();
      ctx.beginPath(); ctx.arc(px, py, r, Math.PI / 2 - A, Math.PI / 2 + A); ctx.stroke();
      ctx.setLineDash([]); ctx.strokeStyle = '#3A1070'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(bx, by); ctx.stroke();
      const grad = ctx.createRadialGradient(bx - 5, by - 5, 2, bx, by, 16);
      grad.addColorStop(0, '#9fc0ff'); grad.addColorStop(1, '#2B5FD9');
      ctx.fillStyle = grad; ctx.beginPath(); ctx.arc(bx, by, 14, 0, 2 * Math.PI); ctx.fill();
      ctx.fillStyle = '#5E5478'; ctx.font = 'italic 15px Georgia, serif';
      ctx.fillText('L', (px + bx) / 2 + 8, (py + by) / 2);
      ctx.fillText('g = 9.81 m/s²', 12, H - 12);
    }
    requestAnimationFrame(quadro);
  };
  requestAnimationFrame(quadro);
}
</script>
"""

# Páginas internas. Cada página tem seções; cada seção é de um tipo:
#   "lista"  → itens com: rotulo, titulo, link, texto, estado
#   "pubs"   → publicações numeradas com: titulo, autores, ref, links, estado
#              links = {"PDF": url, ...}  ou  [({"pt": "...", "en": "..."}, url), ...]
# "estado" é opcional: (texto, "amarelo") ou (texto, "verde")
# O "id" vira o endereço da página (#id): só minúsculas, números e hífens.
PAGINAS = [
    {
        "id": "fisica-basica",
        "titulo": {"pt": "Física Básica", "en": "Basic Physics"},
        "resumo_inicio": {"pt": "[Notas de aula, revisões e textos didáticos.]",
                          "en": "[Lecture notes, reviews and teaching texts.]"},
        "introducao": {"pt": "[O que você compartilha aqui: notas de aula, revisões de Mecânica, "
                             "Eletromagnetismo, Termodinâmica, Óptica e Mecânica Quântica introdutória.]",
                       "en": "[What you share here: lecture notes and reviews of Mechanics, "
                             "Electromagnetism, Thermodynamics, Optics and introductory Quantum Mechanics.]"},
        "secoes": [
            {
                "titulo": {"pt": "Notas e textos", "en": "Notes and texts"},
                "tipo": "lista",
                "itens": [
                    # ── ITEM 1: agora com subpágina ─────────────────────────
                    {"rotulo": {"pt": "Mecânica Clássica", "en": "Classical Mechanics"},
                     "titulo": {"pt": "[Título da nota ou texto]", "en": "[Title of the note]"},
                     "texto": {"pt": "[Uma ou duas linhas sobre o conteúdo.]",
                               "en": "[One or two lines about the content.]"},
                     "subpagina": {                                   # ◄ ENTRA AQUI
                         "id": "nota-mecanica-classica",              # endereço: #nota-mecanica-classica
                         "introducao": {"pt": "[Parágrafo de abertura da nota.]",
                                        "en": "[Opening paragraph of the note.]"},
                         "conteudo": [
                             {"tipo": "titulo", "texto": {"pt": "Leis de Newton", "en": "Newton's laws"}},
                             {"tipo": "texto",  "texto": {"pt": "[Texto da nota…]",
                                                         "en": "[Note text…]"}},
                             {"tipo": "lista",  "itens": [
                                 {"pt": "[Primeiro ponto]", "en": "[First point]"},
                                 {"pt": "[Segundo ponto]",  "en": "[Second point]"},
                             ]},
                         ],
                     }},            
                    {"rotulo": {"pt": "Eletromagnetismo", "en": "Electromagnetism"},
                     "titulo": {"pt": "[Título da nota ou texto]", "en": "[Title of the note]"},
                     "link": "#",
                     "texto": {"pt": "[Uma ou duas linhas sobre o conteúdo.]",
                               "en": "[One or two lines about the content.]"}},
                    {"rotulo": {"pt": "Mecânica Quântica", "en": "Quantum Mechanics"},
                     "titulo": {"pt": "[Título da nota ou texto]", "en": "[Title of the note]"},
                     "link": "#",
                     "texto": {"pt": "[Uma ou duas linhas sobre o conteúdo.]",
                               "en": "[One or two lines about the content.]"}},
                ],
            },
        ],
    },
    {
        "id": "materia-condensada",
        "titulo": {"pt": "Matéria Condensada", "en": "Condensed Matter"},
        "resumo_inicio": {"pt": "[Nossas publicações e projetos de pesquisa.]",
                          "en": "[Our publications and research projects.]"},
        "introducao": {"pt": "[Temas de pesquisa: materiais 2D, estrutura eletrônica, propriedades "
                             "topológicas, transporte quântico, plasmons e strain.]",
                       "en": "[Research topics: 2D materials, electronic structure, topological "
                             "properties, quantum transport, plasmons and strain.]"},
        "secoes": [
            {
                "titulo": {"pt": "Publicações", "en": "Publications"},
                "tipo": "pubs",
                "itens": [
                    # Título de artigo costuma ser um só (em inglês) → string simples
                    {"titulo": "[Paper title]", "autores": "[Author A, Author B and Author C]",
                     "ref": "<em>[Journal]</em> [volume], [page] ([year])",
                     "links": {"PDF": "#", "arXiv": "#", "DOI": "#"}},
                    {"titulo": "[Work title]", "autores": "[Authors]",
                     "ref": {"pt": "[Breve descrição: pergunta, método e estado atual.]",
                             "en": "[Short description: question, method and current status.]"},
                     "estado": ({"pt": "em preparação", "en": "in preparation"}, "amarelo")},
                    {"titulo": {"pt": "Effects of strain in α − T3 lattice and its nanoribbons", "en": "Effects of strain in α − T3 lattice and its nanoribbons"},
                     "autores": {"pt": "Emanoel Messias de Lima Barbosa · orientação de Gil de Aquino Farias",
                                 "en": "Emanoel Messias de Lima Barbosa · advised by Gil de Aquino Farias"},
                     "ref": {"pt": "Universidade Federal do Ceará, 2025", "en": "Federal University of Ceará, 2025"},
                     # links também aceitam lista de pares, com nome bilíngue:
                     "links": [({"pt": "Repositório", "en": "Repository"}, "http://repositorio.ufc.br/handle/riufc/85072")],
                     "estado": ({"pt": "dissertação", "en": "MSc thesis"}, "verde")},
                    
                ],
            },
            {
                "titulo": {"pt": "Projetos", "en": "Projects"},
                "tipo": "lista",
                "itens": [
                    {"rotulo": {"pt": "Projeto", "en": "Project"},
                     "titulo": {"pt": "[Nome do projeto de pesquisa]", "en": "[Research project name]"},
                     "texto": {"pt": "[Objetivos, metodologia e colaboradores.]",
                               "en": "[Goals, methods and collaborators.]"}},
                    {"rotulo": {"pt": "Financiamento", "en": "Funding"},
                     "titulo": {"pt": "[Agência — edital / número do projeto]",
                                "en": "[Agency — call / grant number]"},
                     "texto": {"pt": "[Título do projeto financiado, período e breve descrição.]",
                               "en": "[Funded project title, period and short description.]"}},
                ],
            },
        ],
    },
    {
        "id": "astrofisica",
        "titulo": {"pt": "Astrofísica", "en": "Astrophysics"},
        "resumo_inicio": {"pt": "[Artigos, dados e código sobre curvas de luz.]",
                          "en": "[Papers, data and code on light curves.]"},
        "introducao": {"pt": "[Linhas de pesquisa: fotometria de trânsitos, planetas circumbinários, "
                             "análise de curvas de luz e modelagem de sistemas estelares.]",
                       "en": "[Research lines: transit photometry, circumbinary planets, "
                             "light-curve analysis and modelling of stellar systems.]"},
        "secoes": [
            {
                "titulo": {"pt": "Publicações", "en": "Publications"},
                "tipo": "pubs",
                "itens": [
                    {"titulo": "[Paper title]", "autores": "[Authors]",
                     "ref": "<em>[Journal]</em> [volume], [page] ([year])",
                     "links": {"PDF": "#", "arXiv": "#", "DOI": "#"}},
                    {"titulo": {"pt": "[Título do TCC]", "en": "[Undergraduate thesis title]"},
                    "autores": {"pt": "[Seu nome] · orientação de [orientador(a)]",
                                "en": "[Your name] · advised by [advisor]"},
                    "ref": {"pt": "Trabalho de Conclusão de Curso, [Universidade], [ano]",
                            "en": "Undergraduate thesis, [University], [year]"},
                    "links": {"PDF": "arquivos/tcc.pdf"},       
                    "estado": ({"pt": "TCC", "en": "BSc thesis"}, "verde")},
                    {"titulo": {"pt": "Detrending Kepler-35 light curve with Wotan algorithms: a benchmark for the PLATO mission", "en": "Detrending Kepler-35 light curve with Wotan algorithms: a benchmark for the PLATO mission"},
                     "autores": {"pt": "Lumenna da Silva Siqueira · orientação de Daniel Brito de Freitas",
                                 "en": "Lumenna da Silva Siqueira · advised by Daniel Brito de Freitas"},
                     "ref": {"pt": "Universidade Federal do Ceará, 2026", "en": "Federal University of Ceará, 2026"},
                     # links também aceitam lista de pares, com nome bilíngue:
                     "links": [({"pt": "Repositório", "en": "Repository"}, "http://repositorio.ufc.br/handle/riufc/87384")],
                     "estado": ({"pt": "dissertação", "en": "MSc thesis"}, "verde")},
                ],
            },
            {
                "titulo": {"pt": "Dados e código", "en": "Data and code"},
                "tipo": "lista",
                "itens": [
                    {"rotulo": {"pt": "Código aberto", "en": "Open source"},
                     "titulo": "[Repository name]", "link": "#",
                     "texto": {"pt": "[O que o código faz, linguagem principal e licença.]",
                               "en": "[What the code does, main language and license.]"}},
                    {"rotulo": {"pt": "Conjunto de dados", "en": "Dataset"},
                     "titulo": "[Dataset name]", "link": "#",
                     "texto": {"pt": "[Fonte, missão espacial, número de objetos, formato e período coberto.]",
                               "en": "[Source, space mission, number of objects, format and time span.]"}},
                ],
            },
        ],
    },
    {
        "id": "ferramentas",
        "titulo": {"pt": "Ferramentas Educativas", "en": "Teaching Tools"},
        "resumo_inicio": {"pt": "[Simulações e materiais interativos.]",
                          "en": "[Simulations and interactive materials.]"},
        "introducao": {"pt": "[Simulações, aplicativos e materiais interativos que estamos preparando "
                             "para o ensino de física.]",
                       "en": "[Simulations, apps and interactive materials we are preparing "
                             "for physics teaching.]"},
        "secoes": [
            {
                "titulo": "",                 # sem título de seção
                "tipo": "lista",
                "itens": [                   
                    {"titulo": {"pt": "Pêndulo simples", "en": "Simple pendulum"},
                     "estado": ({"pt": "disponível", "en": "available"}, "verde"),
                     "texto": {"pt": "Simulação interativa: mude o comprimento e veja o período mudar.",
                               "en": "Interactive simulation: change the length and watch the period change."},
                     "subpagina": {
                         "id": "pendulo-simples",
                         "introducao": {"pt": "Arraste os controles.", "en": "Drag the controls."},
                         "conteudo": [
                             {"tipo": "html", "html": SIMULACAO_PENDULO},
                             {"tipo": "titulo", "texto": {"pt": "O que observar", "en": "What to notice"}},
                             {"tipo": "lista", "itens": [
                                 {"pt": "O período cresce com a raiz do comprimento.",
                                  "en": "The period grows with the square root of the length."},
                             ]},
                         ],
                     }},
                    {"titulo": {"pt": "RabiscoMath", "en": "RabiscoMath"},
                     "estado": ({"pt": "em breve", "en": "coming soon"}, "amarelo"),
                     "texto": {"pt": "[O que faz, para quem é e em que nível de ensino.]",
                               "en": "[What it does, who it is for and at what level.]"}},
                    {"titulo": {"pt": "[Nome da ferramenta]", "en": "[Tool name]"},
                     "estado": ({"pt": "em breve", "en": "coming soon"}, "amarelo"),
                     "texto": {"pt": "[Descrição da ferramenta.]", "en": "[Tool description.]"}},
                    {"titulo": {"pt": "[Nome da ferramenta]", "en": "[Tool name]"},
                     "estado": ({"pt": "em breve", "en": "coming soon"}, "amarelo"),
                     "texto": {"pt": "[Descrição da ferramenta.]", "en": "[Tool description.]"}},
                ],
            },
        ],
    },
]

CONTATO = {
    "introducao": {"pt": "Quer colaborar, sugerir uma ferramenta ou tirar uma dúvida? Escreva para a gente.",
                   "en": "Want to collaborate, suggest a tool or ask a question? Drop us a line."},
}

# Textos fixos da interface (menus, botões, títulos de seção)
UI = {
    "inicio": {"pt": "Início", "en": "Home"},
    "contato": {"pt": "Contato", "en": "Contact"},
    "navegacao": {"pt": "Navegação", "en": "Navigation"},
    "novidades": {"pt": "Novidades", "en": "News"},
    "novidades_sub": {"pt": "O que tem acontecido por aqui.", "en": "What's been happening."},
    "comece": {"pt": "Por onde começar", "en": "Where to start"},
    "enviar_email": {"pt": "Enviar e-mail", "en": "Send e-mail"},
    "email": {"pt": "e-mail", "en": "e-mail"},
    "abrir": {"pt": "Abrir", "en": "Open"},
    "voltar": {"pt": "Voltar para", "en": "Back to"},
}

# Figuras do cabeçalho (True/False para mostrar ou esconder cada uma)
FIGURAS = {
    "materia_condensada": True,
    "astrofisica": True,
    "onda": True,
    "atomo": True,
}


def _n(v):
    """Formata número com no máx. 1 casa decimal, sem zeros sobrando."""
    return f"{v:.1f}".rstrip("0").rstrip(".")


def figura_materia_condensada(a=24.0):
    """Rede α-T3 vista por uma 'lente' + cones de Dirac com banda plana.
    a = tamanho da aresta do hexágono (menor → mais átomos)."""
    cx0, cy0, R = 170, 160, 138
    ligacoes, ligacoes_hub = set(), []
    sitio_a, sitio_b, sitio_c = set(), set(), set()

    def vertice(cx, cy, k):
        ang = math.radians(90 + 60 * k)
        return (round(cx + a * math.cos(ang), 1), round(cy - a * math.sin(ang), 1))

    for j in range(-9, 10):
        for i in range(-9, 10):
            cx = cx0 + i * math.sqrt(3) * a + (j % 2) * math.sqrt(3) * a / 2
            cy = cy0 + j * 1.5 * a
            if math.hypot(cx - cx0, cy - cy0) > R + a:
                continue
            vs = [vertice(cx, cy, k) for k in range(6)]
            for k in range(6):
                ligacoes.add(tuple(sorted([vs[k], vs[(k + 1) % 6]])))
            for k in (0, 2, 4):
                sitio_a.add(vs[k])
            centro = (round(cx, 1), round(cy, 1))
            for k in (1, 3, 5):
                sitio_b.add(vs[k])
                ligacoes_hub.append((centro, vs[k]))
            sitio_c.add(centro)

    def caminho_linhas(pares):
        return "".join(f"M{_n(p[0])} {_n(p[1])}L{_n(q[0])} {_n(q[1])}" for p, q in pares)

    def caminho_pontos(pontos):
        return "".join(f"M{_n(x)} {_n(y)}h0" for x, y in sorted(pontos))

    X, Y, w, h, e = 330, 262, 52, 66, 13   # cones de Dirac
    return f'''<svg class="hero-arte" viewBox="0 0 420 360" role="img" aria-label="Alpha-T3 lattice seen through a lens, and Dirac cones with a flat band">
<defs><clipPath id="lente"><circle cx="{cx0}" cy="{cy0}" r="{R}"/></clipPath>
<radialGradient id="lenteFundo" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity=".02"/></radialGradient>
<linearGradient id="coneSup" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#9fc0ff" stop-opacity=".15"/><stop offset="1" stop-color="#9fc0ff" stop-opacity=".55"/></linearGradient>
<linearGradient id="coneInf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9b2f2" stop-opacity=".15"/><stop offset="1" stop-color="#c9b2f2" stop-opacity=".55"/></linearGradient></defs>
<circle cx="{cx0}" cy="{cy0}" r="{R}" fill="url(#lenteFundo)"/>
<g clip-path="url(#lente)">
<path stroke="#fff" stroke-opacity=".55" stroke-width="1.6" d="{caminho_linhas(sorted(ligacoes))}"/>
<path stroke="#ffd98a" stroke-opacity=".45" stroke-width="1" stroke-dasharray="3 3" d="{caminho_linhas(ligacoes_hub)}"/>
<path stroke="#ffffff" stroke-width="7.2" stroke-linecap="round" d="{caminho_pontos(sitio_a)}"/>
<path stroke="#8fb4ff" stroke-width="7.2" stroke-linecap="round" d="{caminho_pontos(sitio_b)}"/>
<path stroke="#ffd98a" stroke-width="6" stroke-linecap="round" d="{caminho_pontos(sitio_c)}"/>
</g>
<circle cx="{cx0}" cy="{cy0}" r="{R}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
<circle cx="{cx0}" cy="{cy0}" r="{R + 6}" fill="none" stroke="#fff" stroke-opacity=".15" stroke-width="1"/>
<ellipse cx="{X}" cy="{Y + 5}" rx="78" ry="70" fill="#1b0f3d" fill-opacity=".55"/>
<path d="M{X - w} {Y + h} L{X} {Y} L{X + w} {Y + h} A{w} {e} 0 0 1 {X - w} {Y + h}Z" fill="url(#coneInf)" stroke="#fff" stroke-opacity=".7" stroke-width="1.4"/>
<ellipse cx="{X}" cy="{Y}" rx="70" ry="15" fill="#ffd98a" fill-opacity=".18" stroke="#ffd98a" stroke-opacity=".85" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M{X - w} {Y - h} L{X} {Y} L{X + w} {Y - h}" fill="url(#coneSup)" stroke="#fff" stroke-opacity=".8" stroke-width="1.4"/>
<ellipse cx="{X}" cy="{Y - h}" rx="{w}" ry="{e}" fill="#9fc0ff" fill-opacity=".35" stroke="#fff" stroke-opacity=".85" stroke-width="1.4"/>
<circle cx="{X}" cy="{Y}" r="3.2" fill="#fff"/>
<text x="14" y="344" class="eq">E(k) = ± ħv<tspan dy="3" font-size="9">F</tspan><tspan dy="-3">|k|, 0</tspan></text>
</svg>'''


def figura_astrofisica(semente=7):
    """Binária com planeta circumbinário em órbita + curva de luz com eclipses e trânsito."""
    rnd = random.Random(semente)
    estrelas = "".join(
        f'<circle cx="{rnd.uniform(8, 412):.0f}" cy="{rnd.uniform(8, 215):.0f}" '
        f'r="{rnd.choice([0.8, 1, 1.2, 1.6])}" opacity="{rnd.uniform(.3, .85):.2f}"/>'
        for _ in range(38))

    # galáxia espiral (dois braços)
    bracos = ""
    for fase in (0, math.pi):
        pts = []
        for i in range(40):
            t = i * 0.12
            r = 3 + 5.2 * t
            pts.append((360 + r * math.cos(t + fase), 52 + 0.55 * r * math.sin(t + fase)))
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        bracos += f'<path d="{d}" fill="none" stroke="#e5dcff" stroke-opacity=".55" stroke-width="1.4" stroke-linecap="round"/>'

    # curva de luz: eclipse primário, secundário e trânsito do planeta
    x0, x1, yb = 40, 390, 262

    def fluxo(x):
        d = 42 * math.exp(-((x - 120) / 7.5) ** 2)     # eclipse primário
        d += 16 * math.exp(-((x - 255) / 7.5) ** 2)    # eclipse secundário
        if 340 <= x <= 356:                            # trânsito do planeta
            d += 11 * min(1, (x - 340) / 3, (356 - x) / 3)
        return yb + d

    pontos, x = [], x0 + 6
    while x <= x1 - 4:
        pontos.append((x, fluxo(x) + rnd.gauss(0, 1.6)))
        x += 3.4
    dados = "".join(f"M{x:.0f} {y:.1f}h0" for x, y in pontos)
    modelo = "M" + " L".join(f"{x} {fluxo(x):.1f}" for x in range(x0 + 6, x1 - 4, 2))

    OX, OY = 200, 128
    orbita = f"M{OX + 150} {OY} A150 44 0 1 1 {OX - 150} {OY} A150 44 0 1 1 {OX + 150} {OY}"
    return f'''<svg class="hero-arte" viewBox="0 0 420 360" role="img" aria-label="Binary stars with an orbiting circumbinary planet, and a light curve showing eclipses and a transit">
<defs><radialGradient id="brilho"><stop offset="0" stop-color="#ffe7b0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe7b0" stop-opacity="0"/></radialGradient>
<radialGradient id="estA" cx="38%" cy="35%"><stop offset="0" stop-color="#fffaf0"/><stop offset=".6" stop-color="#ffd98a"/><stop offset="1" stop-color="#f2a65a"/></radialGradient>
<radialGradient id="estB" cx="38%" cy="35%"><stop offset="0" stop-color="#fff1e6"/><stop offset=".6" stop-color="#ffb07a"/><stop offset="1" stop-color="#e06d4f"/></radialGradient>
<radialGradient id="planeta" cx="35%" cy="30%"><stop offset="0" stop-color="#d6e4ff"/><stop offset=".55" stop-color="#6090ef"/><stop offset="1" stop-color="#1a3a8c"/></radialGradient>
<radialGradient id="galaxia"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#c9b2f2" stop-opacity="0"/></radialGradient></defs>
<g fill="#fff">{estrelas}</g>
<g transform="rotate(-20 360 52)"><ellipse cx="360" cy="52" rx="30" ry="16" fill="url(#galaxia)" opacity=".5"/>{bracos}<circle cx="360" cy="52" r="3" fill="#fff"/></g>
<g transform="rotate(-10 {OX} {OY})">
<ellipse cx="{OX}" cy="{OY}" rx="150" ry="44" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.3" stroke-dasharray="4 5"/>
<ellipse cx="{OX}" cy="{OY}" rx="34" ry="10" fill="none" stroke="#ffd98a" stroke-opacity=".5" stroke-width="1"/>
</g>
<circle cx="{OX}" cy="{OY}" r="70" fill="url(#brilho)"/>
<g><animateTransform attributeName="transform" type="rotate" from="0 {OX} {OY}" to="360 {OX} {OY}" dur="12s" repeatCount="indefinite"/>
<circle cx="{OX - 14}" cy="{OY}" r="17" fill="url(#estA)"/><circle cx="{OX + 30}" cy="{OY}" r="10" fill="url(#estB)"/></g>
<g transform="rotate(-10 {OX} {OY})"><circle r="8" fill="url(#planeta)" stroke="#fff" stroke-opacity=".5" stroke-width=".8"><animateMotion dur="30s" repeatCount="indefinite" path="{orbita}"/></circle></g>
<rect x="26" y="226" width="378" height="112" rx="10" fill="#0e0a2a" fill-opacity=".38" stroke="#fff" stroke-opacity=".18"/>
<line x1="{x0}" y1="330" x2="{x1}" y2="330" stroke="#fff" stroke-opacity=".4"/><line x1="{x0}" y1="236" x2="{x0}" y2="330" stroke="#fff" stroke-opacity=".4"/>
<path stroke="#dfe8ff" stroke-opacity=".85" stroke-width="3" stroke-linecap="round" d="{dados}"/>
<path d="{modelo}" fill="none" stroke="#ffd98a" stroke-width="1.6" stroke-opacity=".9"/>
<text x="44" y="248" class="eq">ΔF/F</text><text x="386" y="347" class="eq" text-anchor="end">time</text>
</svg>'''


def figura_onda():
    """Pacote de onda gaussiano que atravessa a base do cabeçalho."""
    pts = []
    for x in range(0, 1441, 6):
        y = 30 + 20 * math.exp(-((x - 720) / 330) ** 2) * math.sin(2 * math.pi * x / 80)
        pts.append(f"{x} {y:.1f}")
    return ('<svg class="onda" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true">'
            '<path d="M' + " L".join(pts) + '"/></svg>')


def figura_atomo():
    return '''<svg class="atomo" viewBox="0 0 80 80" aria-hidden="true">
<g fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="1.6">
<ellipse cx="40" cy="40" rx="35" ry="12"/>
<ellipse cx="40" cy="40" rx="35" ry="12" transform="rotate(60 40 40)"/>
<ellipse cx="40" cy="40" rx="35" ry="12" transform="rotate(120 40 40)"/></g>
<circle cx="40" cy="40" r="5.5" fill="#ffd98a"/>
<circle r="3.3" fill="#8fb4ff"><animateMotion dur="4s" repeatCount="indefinite" path="M75 40 A35 12 0 1 1 5 40 A35 12 0 1 1 75 40"/></circle>
</svg>'''


# ╔══════════════════════════════════════════════════════════════════════╗
# ║  PARTE 3 — MONTAGEM DO HTML  (normalmente não precisa mexer)         ║
# ╚══════════════════════════════════════════════════════════════════════╝

CSS = """
:root {
  color-scheme: light;
  --roxo-escuro: %(roxo_escuro)s; --roxo-medio: %(roxo_medio)s; --roxo-claro: %(roxo_claro)s;
  --azul-escuro: %(azul_escuro)s; --azul-medio: %(azul_medio)s;
  --fundo: %(fundo)s; --fundo-suave: %(fundo_suave)s;
  --texto: %(texto)s; --texto-suave: %(texto_suave)s; --borda: %(borda)s;
  --grad: linear-gradient(140deg, %(grad_inicio)s 0%%, %(grad_fim)s 100%%);
  --serif: 'Source Serif 4', Georgia, serif;
}
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; } }
* { margin: 0; padding: 0; box-sizing: border-box; min-width: 0; }
html { scroll-behavior: smooth; }
body { font-family: 'Inter', system-ui, sans-serif; font-size: 16.5px; background: var(--fundo); color: var(--texto); line-height: 1.65; overflow-x: clip; }
a { color: var(--roxo-medio); text-underline-offset: 3px; }
a:hover { color: var(--azul-medio); }
a:focus-visible, button:focus-visible { outline: 2px solid var(--azul-medio); outline-offset: 3px; border-radius: 4px; }
.wrap { max-width: 1080px; margin: 0 auto; padding: 0 clamp(1.1rem, 4vw, 2rem); }
h1, h2, h3 { font-family: var(--serif); font-weight: 600; line-height: 1.2; color: var(--roxo-escuro); }

/* barra do topo */
.topo { position: sticky; top: 0; z-index: 40; background: rgba(255,255,255,0.92); backdrop-filter: blur(8px); border-bottom: 1px solid var(--borda); }
.topo .wrap { display: flex; align-items: center; justify-content: space-between; height: 60px; }
.marca { display: flex; align-items: center; gap: 0.6rem; text-decoration: none; color: var(--roxo-escuro); font-family: var(--serif); font-weight: 600; font-size: 1.08rem; }
.marca svg { width: 26px; height: 26px; flex-shrink: 0; }
.marca span { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.menu-btn { display: flex; align-items: center; gap: 0.45rem; font: inherit; font-size: 0.92rem; font-weight: 500; color: var(--texto); background: none; border: 1px solid transparent; border-radius: 999px; padding: 0.45rem 0.6rem 0.45rem 0.9rem; min-height: 44px; cursor: pointer; }
.menu-btn:hover { background: var(--fundo-suave); border-color: var(--borda); }
.menu-btn svg { width: 22px; height: 22px; }

/* menu lateral (gaveta à direita) */
.cortina { position: fixed; inset: 0; background: rgba(20, 10, 45, 0.35); opacity: 0; pointer-events: none; transition: opacity 0.25s; z-index: 60; }
.cortina.aberta { opacity: 1; pointer-events: auto; }
.gaveta { position: fixed; top: 0; right: 0; bottom: 0; z-index: 70; width: min(320px, 86vw); background: var(--fundo); transform: translateX(100%%); visibility: hidden; transition: transform 0.28s ease, visibility 0s linear 0.28s; display: flex; flex-direction: column; padding: 1rem 1.25rem 1.5rem; overflow-y: auto; }
.gaveta.aberta { transform: none; visibility: visible; transition: transform 0.28s ease; box-shadow: -12px 0 40px rgba(20, 10, 45, 0.18); }
.gaveta-topo { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; }
.gaveta-topo span { font-size: 0.85rem; color: var(--texto-suave); }
.fechar { font: inherit; font-size: 1.6rem; line-height: 1; background: none; border: 0; width: 44px; height: 44px; border-radius: 50%%; cursor: pointer; color: var(--texto); }
.fechar:hover { background: var(--fundo-suave); }
.menu-links { display: flex; flex-direction: column; }
.menu-links a { display: block; padding: 0.8rem 0.75rem; border-radius: 8px; text-decoration: none; color: var(--texto); font-size: 1.02rem; border-left: 3px solid transparent; }
.menu-links a:hover { background: var(--fundo-suave); color: var(--roxo-medio); }
.menu-links a.atual { color: var(--roxo-medio); font-weight: 600; border-left-color: var(--roxo-medio); background: var(--fundo-suave); }
.menu-sep { height: 1px; background: var(--borda); margin: 0.6rem 0.75rem; }
.gaveta-rodape { margin-top: auto; padding: 1.25rem 0.75rem 0; font-size: 0.85rem; color: var(--texto-suave); }

/* cabeçalho com figura (só no Início) */
.hero-wrap { background: var(--grad); color: #fff; padding: 2.5rem 1.5rem 3.25rem; text-align: center; position: relative; overflow: hidden; }
.hero-wrap::before { content: ''; position: absolute; inset: 0; pointer-events: none; background-image: radial-gradient(circle, rgba(255,255,255,0.20) 1px, transparent 1px), radial-gradient(circle, rgba(255,255,255,0.10) 1.5px, transparent 1.5px); background-size: 42px 42px, 73px 73px; background-position: 0 0, 21px 21px; }
body:not([data-view="inicio"]) .hero-wrap { display: none; }
.hero { position: relative; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 520px) minmax(0, 1fr); align-items: center; gap: clamp(1rem, 2.5vw, 2.5rem); max-width: 1240px; margin: 0 auto; }
.hero.sem-figuras { grid-template-columns: minmax(0, 1fr); }
.hero-arte { display: block; width: 100%%; max-width: 400px; height: auto; justify-self: center; filter: drop-shadow(0 8px 24px rgba(10, 4, 40, 0.35)); }
.hero-arte .eq { font-family: var(--serif); font-style: italic; font-size: 15px; fill: #fff; fill-opacity: 0.72; }
.atomo { display: block; width: 72px; height: 72px; margin: 0 auto 0.9rem; }
.header-label { font-size: 0.85rem; opacity: 0.7; margin-bottom: 0.5rem; }
.site-title { font-family: var(--serif); color: #fff; font-size: clamp(1.9rem, 4.6vw, 2.9rem); line-height: 1.1; margin-bottom: 0.7rem; text-wrap: balance; }
.header-authors { font-size: 1rem; opacity: 0.9; }
.header-inst { font-size: 0.85rem; opacity: 0.65; }
.onda { position: absolute; left: 0; right: 0; bottom: 4px; width: 100%%; height: 46px; pointer-events: none; }
.onda path { fill: none; stroke: #fff; stroke-opacity: 0.32; stroke-width: 1.5; vector-effect: non-scaling-stroke; }
@media (max-width: 900px) {
  .hero { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); }
  .hero .header-content { grid-column: 1 / -1; order: -1; }
}

/* páginas */
.view { display: none; }
.view.ativa { display: block; animation: surge 0.3s ease both; }
@keyframes surge { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }

/* início */
.inicio-grade { display: grid; grid-template-columns: minmax(0, 1.55fr) minmax(0, 1fr); gap: clamp(2rem, 5vw, 4rem); padding-top: clamp(2.25rem, 5vw, 3.5rem); }
.sobre h2 { font-size: clamp(1.6rem, 3vw, 2.05rem); margin-bottom: 1rem; }
.sobre p { margin-bottom: 1rem; max-width: 64ch; }
.sobre .lead { font-size: 1.12rem; }
.sobre p:not(.lead) { color: var(--texto-suave); }
.autores { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1rem; margin-top: 1.75rem; }
.autor { display: flex; gap: 0.9rem; align-items: flex-start; }
.foto { flex-shrink: 0; width: 64px; height: 64px; border-radius: 50%%; background: var(--grad); color: #fff; display: grid; place-items: center; font-family: var(--serif); font-size: 1.5rem; }
.autor h3 { font-size: 1.05rem; color: var(--texto); margin-bottom: 0.1rem; }
.autor p { font-size: 0.88rem; color: var(--texto-suave); line-height: 1.5; margin: 0; }
.autor .links { margin-top: 0.3rem; font-size: 0.85rem; }
.novidades { background: var(--fundo-suave); border-radius: 14px; padding: 1.5rem 1.5rem 1.25rem; align-self: start; }
.novidades h2 { font-size: 1.35rem; margin-bottom: 0.25rem; }
.novidades .sub { font-size: 0.85rem; color: var(--texto-suave); margin-bottom: 0.9rem; }
.feed { list-style: none; }
.feed li { position: relative; padding: 0 0 1.05rem 1.2rem; border-left: 2px solid var(--borda); margin-left: 0.3rem; }
.feed li:last-child { padding-bottom: 0.2rem; }
.feed li::before { content: ''; position: absolute; left: -7px; top: 0.45rem; width: 12px; height: 12px; border-radius: 50%%; background: var(--fundo); border: 2px solid var(--roxo-medio); }
.feed li:first-child::before { background: var(--roxo-medio); }
.feed time { display: block; font-size: 0.8rem; font-weight: 600; color: var(--roxo-medio); white-space: nowrap; }
.feed p { font-size: 0.93rem; line-height: 1.5; }
.comece { padding-top: clamp(2.5rem, 5vw, 3.75rem); }
.comece h2 { font-size: 1.45rem; margin-bottom: 1rem; }
.areas { list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 0 2rem; }
.areas a { display: block; padding: 1rem 0; border-top: 1px solid var(--borda); text-decoration: none; color: var(--texto); }
.areas a strong { display: block; font-family: var(--serif); font-size: 1.12rem; color: var(--roxo-escuro); }
.areas a strong::after { content: ' →'; color: var(--roxo-claro); }
.areas a:hover strong { color: var(--azul-medio); }
.areas a span { font-size: 0.9rem; color: var(--texto-suave); }
@media (max-width: 820px) { .inicio-grade { grid-template-columns: minmax(0, 1fr); } }

/* páginas internas */
.pag-topo { background: var(--fundo-suave); border-bottom: 1px solid var(--borda); padding: clamp(1.75rem, 4vw, 2.75rem) 0 clamp(1.5rem, 3vw, 2.25rem); }
.migalha { font-size: 0.85rem; color: var(--texto-suave); margin-bottom: 0.4rem; }
.pag-topo h1 { font-size: clamp(1.9rem, 4vw, 2.6rem); margin-bottom: 0.5rem; }
.pag-topo p.lead { max-width: 66ch; color: var(--texto-suave); font-size: 1.05rem; }
.pag-corpo { padding-top: clamp(1.75rem, 4vw, 2.5rem); }
.pag-corpo > * { max-width: 820px; }
.pag-corpo > .contato-grade { max-width: none; }
.pag-corpo h2 { font-size: 1.3rem; margin: 2rem 0 0.4rem; }
.pag-corpo h2:first-child { margin-top: 0; }
.lista { list-style: none; }
.lista li { padding: 1.05rem 0; border-bottom: 1px solid var(--borda); }
.rotulo { display: inline-block; font-size: 0.78rem; font-weight: 600; color: var(--azul-medio); margin-bottom: 0.15rem; }
.lista .tit { display: block; font-family: var(--serif); font-size: 1.12rem; font-weight: 600; color: var(--texto); text-decoration: none; }
a.tit:hover { color: var(--roxo-medio); text-decoration: underline; }
.lista p { font-size: 0.93rem; color: var(--texto-suave); }
.pubs { list-style: none; counter-reset: pub; }
.pubs li { position: relative; padding: 1.05rem 0 1.05rem 2.4rem; border-bottom: 1px solid var(--borda); counter-increment: pub; }
.pubs li::before { content: '[' counter(pub) ']'; position: absolute; left: 0; top: 1.1rem; font-size: 0.85rem; color: var(--texto-suave); }
.pub-tit { font-family: var(--serif); font-size: 1.08rem; font-weight: 600; }
.pub-aut { font-size: 0.92rem; }
.pub-ref { font-size: 0.9rem; color: var(--texto-suave); }
.pub-links { margin-top: 0.3rem; font-size: 0.85rem; display: flex; flex-wrap: wrap; gap: 0.35rem; }
.pub-links a { text-decoration: none; border: 1px solid var(--borda); border-radius: 999px; padding: 0.1rem 0.7rem; }
.pub-links a:hover { border-color: var(--roxo-claro); background: var(--fundo-suave); }
.estado { display: inline-block; font-family: 'Inter', system-ui, sans-serif; font-size: 0.75rem; font-weight: 600; padding: 0.05rem 0.6rem; border-radius: 999px; background: #FFF4D9; color: #7A5200; vertical-align: 2px; margin-left: 0.35rem; white-space: nowrap; }
.estado.verde { background: #E3F4EA; color: #1E6B3A; }
.contato-grade { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1.25rem; }
.contato-card { border: 1px solid var(--borda); border-radius: 14px; padding: 1.25rem 1.4rem; }
.contato-card h2 { margin: 0 0 0.3rem; font-size: 1.15rem; }
.contato-card p { font-size: 0.93rem; color: var(--texto-suave); }
.contato-card .email { color: var(--texto); font-weight: 500; overflow-wrap: anywhere; }

/* rodapé */
footer { margin-top: clamp(3rem, 6vw, 4.5rem); border-top: 1px solid var(--borda); padding: 1.75rem 0 2.25rem; font-size: 0.86rem; color: var(--texto-suave); }
footer .wrap { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0.75rem; }
footer nav { display: flex; flex-wrap: wrap; gap: 1rem; }
footer a { color: var(--texto-suave); }
"""


CSS_IDIOMA = """
/* subpáginas e simulações */
.abrir { white-space: nowrap; font-weight: 500; }
.pag-corpo .texto { margin: 0.5rem 0 1rem; }
.marcadores { margin: 0.5rem 0 1rem 1.2rem; }
.marcadores li { margin-bottom: 0.4rem; }
.voltar { margin-top: 2.5rem; font-size: 0.95rem; }
.pag-topo h1 .estado { font-size: 0.8rem; vertical-align: 0.5em; }
.sim { border: 1px solid var(--borda); border-radius: 14px; overflow: hidden; margin-bottom: 1.5rem; background: var(--fundo); }
.sim-tela { display: block; width: 100%; height: 320px; background: var(--fundo-suave); }
.sim-controles { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 0.75rem 1.5rem; padding: 1rem 1.25rem 1.25rem; align-items: center; }
.sim-controles label { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 0.2rem 0.75rem; font-size: 0.9rem; color: var(--texto-suave); }
.sim-controles input[type=range] { grid-column: 1 / -1; width: 100%; accent-color: var(--roxo-medio); min-height: 32px; }
.sim-controles output { font-variant-numeric: tabular-nums; color: var(--texto); font-weight: 500; white-space: nowrap; }
.sim-resultado { font-size: 0.95rem; }
.sim-resultado strong { color: var(--roxo-medio); white-space: nowrap; }
.sim-botao { justify-self: start; font: inherit; font-size: 0.9rem; border: 1px solid var(--borda); background: var(--fundo); border-radius: 999px; padding: 0.4rem 1.1rem; min-height: 40px; cursor: pointer; }
.sim-botao:hover { border-color: var(--roxo-claro); color: var(--roxo-medio); }
.lista .tit a { color: inherit; text-decoration: none; }
.lista .tit a:hover { color: var(--roxo-medio); text-decoration: underline; }

/* idioma: mostra só os textos do idioma escolhido */
html[lang="en"] [data-l="pt"], html:not([lang="en"]) [data-l="en"] { display: none !important; }
.topo-acoes { display: flex; align-items: center; gap: 0.4rem; }
.idioma { display: flex; border: 1px solid var(--borda); border-radius: 999px; padding: 3px; background: var(--fundo); }
.idioma button { font: inherit; font-size: 0.82rem; font-weight: 500; color: var(--texto-suave); background: none; border: 0; border-radius: 999px; padding: 0.3rem 0.75rem; min-height: 36px; cursor: pointer; }
.idioma button:hover { color: var(--roxo-medio); }
.idioma button[aria-pressed="true"] { background: var(--roxo-medio); color: #fff; }
.idioma .curto { display: none; }
@media (max-width: 600px) {
  .idioma .longo { display: none; }
  .idioma .curto { display: inline; }
  .idioma button { padding: 0.3rem 0.6rem; }
  .menu-btn .rotulo-menu { display: none; }
}
"""

JS = """
{
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('.hero-wrap svg').forEach(s => { try { s.pauseAnimations(); } catch (e) {} });
  }

  // ── Idioma (Português / English) ──
  const TITULOS = %(titulos)s;
  const PADRAO = %(padrao)s;
  const botoesIdioma = document.querySelectorAll('.idioma button');
  const aplicarIdioma = (l) => {
    document.documentElement.lang = l === 'en' ? 'en' : 'pt-BR';
    botoesIdioma.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
    document.title = TITULOS[l];
    document.querySelectorAll('[data-aria-pt]').forEach(el =>
      el.setAttribute('aria-label', el.dataset[l === 'en' ? 'ariaEn' : 'ariaPt']));
  };
  let idioma = PADRAO;
  try { idioma = localStorage.getItem('idioma') || idioma; } catch (e) {}
  if (idioma === 'navegador') idioma = (navigator.language || 'pt').toLowerCase().startsWith('pt') ? 'pt' : 'en';
  aplicarIdioma(idioma);
  botoesIdioma.forEach(b => b.addEventListener('click', () => {
    aplicarIdioma(b.dataset.lang);
    try { localStorage.setItem('idioma', b.dataset.lang); } catch (e) {}
  }));

  // ── Menu lateral (três pontinhos) ──
  const menu = document.getElementById('menu');
  const cortina = document.getElementById('cortina');
  const botao = document.getElementById('abrirMenu');
  const abrirMenu = () => {
    menu.classList.add('aberta'); cortina.classList.add('aberta');
    menu.inert = false; botao.setAttribute('aria-expanded', 'true');
    document.getElementById('fecharMenu').focus();
  };
  const fecharMenu = (devolverFoco) => {
    menu.classList.remove('aberta'); cortina.classList.remove('aberta');
    menu.inert = true; botao.setAttribute('aria-expanded', 'false');
    if (devolverFoco) botao.focus();
  };
  botao.addEventListener('click', abrirMenu);
  document.getElementById('fecharMenu').addEventListener('click', () => fecharMenu(true));
  cortina.addEventListener('click', () => fecharMenu(true));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.classList.contains('aberta')) fecharMenu(true); });

  // ── Troca de páginas pelo endereço (#inicio, #fisica-basica, …) ──
  const views = [...document.querySelectorAll('.view')];
  const mostrar = () => {
    const nome = (location.hash || '#inicio').slice(1);
    const alvo = views.find(v => v.dataset.view === nome) || views[0];
    views.forEach(v => v.classList.toggle('ativa', v === alvo));
    document.body.dataset.view = alvo.dataset.view;
    const doMenu = alvo.dataset.pai || alvo.dataset.view;
    document.querySelectorAll('.menu-links a').forEach(a =>
      a.classList.toggle('atual', a.getAttribute('href') === '#' + doMenu));
    fecharMenu(false);
    window.scrollTo(0, 0);
  };
  window.addEventListener('hashchange', mostrar);
  mostrar();
}
"""

ICONE_ATOMO = ('<svg viewBox="0 0 80 80" aria-hidden="true"><g fill="none" stroke="#6B35C0" stroke-width="5">'
               '<ellipse cx="40" cy="40" rx="34" ry="12"/><ellipse cx="40" cy="40" rx="34" ry="12" transform="rotate(60 40 40)"/>'
               '<ellipse cx="40" cy="40" rx="34" ry="12" transform="rotate(120 40 40)"/></g>'
               '<circle cx="40" cy="40" r="7" fill="#2B5FD9"/></svg>')
ICONE_PONTOS = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="5" r="2" fill="currentColor"/>'
                '<circle cx="12" cy="12" r="2" fill="currentColor"/><circle cx="12" cy="19" r="2" fill="currentColor"/></svg>')


def T(v):
    """Texto bilíngue: string → igual nos dois idiomas; {"pt":…, "en":…} → um span por idioma."""
    if isinstance(v, dict):
        pt = v.get("pt", "")
        en = v.get("en", pt)
        if pt == en:
            return pt
        return f'<span data-l="pt">{pt}</span><span data-l="en">{en}</span>'
    return v if v is not None else ""


def texto_puro(v, idioma):
    """Versão sem HTML de um texto bilíngue (para o título da aba do navegador)."""
    if isinstance(v, dict):
        return v.get(idioma, v.get("pt", ""))
    return v


def nomes_autores():
    nomes = [T(a["nome"]) for a in AUTORES]
    return nomes[0] if len(nomes) == 1 else " &amp; ".join([", ".join(nomes[:-1]), nomes[-1]])


def links_perfil(autor, incluir_email=True):
    partes = []
    if autor.get("lattes"):
        partes.append(f'<a href="{autor["lattes"]}">Lattes</a>')
    if autor.get("orcid"):
        partes.append(f'<a href="{autor["orcid"]}">ORCID</a>')
    if incluir_email and autor.get("email"):
        partes.append(f'<a href="#contato">{T(UI["email"])}</a>')
    return " · ".join(partes)


def selo(estado):
    if not estado:
        return ""
    texto, cor = estado
    classe = "estado verde" if cor == "verde" else "estado"
    return f' <span class="{classe}">{T(texto)}</span>'


def render_topo():
    return f'''<div class="topo"><div class="wrap">
  <a class="marca" href="#inicio">{ICONE_ATOMO}<span>{T(SITE["titulo"])}</span></a>
  <div class="topo-acoes">
    <div class="idioma" role="group" aria-label="Idioma / Language">
      <button type="button" data-lang="pt" aria-pressed="true"><span class="longo">Português</span><span class="curto">PT</span></button>
      <button type="button" data-lang="en" aria-pressed="false"><span class="longo">English</span><span class="curto">EN</span></button>
    </div>
    <button class="menu-btn" id="abrirMenu" aria-expanded="false" aria-controls="menu" aria-label="Menu"><span class="rotulo-menu">Menu</span> {ICONE_PONTOS}</button>
  </div>
</div></div>'''


def render_menu():
    links = "\n    ".join(f'<a href="#{p["id"]}">{T(p["titulo"])}</a>' for p in PAGINAS)
    return f'''<div class="cortina" id="cortina"></div>
<aside class="gaveta" id="menu" aria-label="Menu" inert>
  <div class="gaveta-topo"><span>{T(UI["navegacao"])}</span><button class="fechar" id="fecharMenu" aria-label="Fechar menu" data-aria-pt="Fechar menu" data-aria-en="Close menu">×</button></div>
  <nav class="menu-links">
    <a href="#inicio">{T(UI["inicio"])}</a>
    <div class="menu-sep"></div>
    {links}
    <div class="menu-sep"></div>
    <a href="#contato">{T(UI["contato"])}</a>
  </nav>
  <div class="gaveta-rodape">{nomes_autores()}<br>{T(SITE["universidade"])}</div>
</aside>'''


def render_cabecalho():
    cm = figura_materia_condensada() if FIGURAS["materia_condensada"] else ""
    astro = figura_astrofisica() if FIGURAS["astrofisica"] else ""
    sem = "" if (cm or astro) else " sem-figuras"
    return f'''<header class="hero-wrap">
  <div class="hero{sem}">
    {cm}
    <div class="header-content">
      {figura_atomo() if FIGURAS["atomo"] else ""}
      <p class="header-label">{T(SITE["rotulo"])}</p>
      <h1 class="site-title">{T(SITE["titulo"])}</h1>
      <p class="header-authors">{nomes_autores()}</p>
      <p class="header-inst">{T(SITE["universidade"])} · {T(SITE["programa"])}</p>
    </div>
    {astro}
  </div>
  {figura_onda() if FIGURAS["onda"] else ""}
</header>'''


def render_inicio():
    paragrafos = "\n      ".join(f"<p>{T(p)}</p>" for p in SOBRE["paragrafos"])
    autores = "\n        ".join(
        f'''<div class="autor"><div class="foto">{a["inicial"]}</div><div>
          <h3>{T(a["nome"])}</h3><p>{T(a["descricao"])}</p><p class="links">{links_perfil(a)}</p></div></div>'''
        for a in AUTORES)
    novidades = []
    for data, texto, link in NOVIDADES:
        extra = f' <a href="{link[1]}">{T(link[0])}</a>' if link else ""
        novidades.append(f"<li><time>{T(data)}</time><p>{T(texto)}{extra}</p></li>")
    areas = "\n      ".join(
        f'<li><a href="#{p["id"]}"><strong>{T(p["titulo"])}</strong><span>{T(p.get("resumo_inicio", ""))}</span></a></li>'
        for p in PAGINAS)
    return f'''<section class="view" data-view="inicio">
  <div class="wrap inicio-grade">
    <div class="sobre">
      <h2>{T(SOBRE["titulo"])}</h2>
      <p class="lead">{T(SOBRE["destaque"])}</p>
      {paragrafos}
      <div class="autores">
        {autores}
      </div>
    </div>
    <aside class="novidades" aria-labelledby="tit-novidades">
      <h2 id="tit-novidades">{T(UI["novidades"])}</h2>
      <p class="sub">{T(UI["novidades_sub"])}</p>
      <ol class="feed">
        {"".join(novidades)}
      </ol>
    </aside>
  </div>
  <div class="wrap comece">
    <h2>{T(UI["comece"])}</h2>
    <ul class="areas">
      {areas}
    </ul>
  </div>
</section>'''


def render_secao(secao):
    titulo = f'<h2>{T(secao["titulo"])}</h2>' if secao.get("titulo") else ""
    itens = []
    if secao["tipo"] == "pubs":
        for it in secao["itens"]:
            pares = it.get("links", {})
            pares = pares.items() if isinstance(pares, dict) else pares
            links = "".join(f'<a href="{url}">{T(nome)}</a>' for nome, url in pares)
            links = f'<p class="pub-links">{links}</p>' if links else ""
            itens.append(f'''<li><p class="pub-tit">{T(it["titulo"])}{selo(it.get("estado"))}</p>
        <p class="pub-aut">{T(it.get("autores", ""))}</p><p class="pub-ref">{T(it.get("ref", ""))}</p>{links}</li>''')
        return f'{titulo}\n    <ol class="pubs">\n      ' + "\n      ".join(itens) + "\n    </ol>"
    for it in secao["itens"]:
        rot = f'<span class="rotulo">{T(it["rotulo"])}</span>' if it.get("rotulo") else ""
        if it.get("subpagina"):
            alvo = "#" + it["subpagina"]["id"]
            tit = f'<span class="tit"><a href="{alvo}">{T(it["titulo"])}</a>{selo(it.get("estado"))}</span>'
            txt = f'<p>{T(it.get("texto", ""))} <a class="abrir" href="{alvo}">{T(UI["abrir"])} →</a></p>'
            itens.append(f"<li>{rot}{tit}{txt}</li>")
            continue
        if it.get("link"):
            tit = f'<span class="tit"><a href="{it["link"]}">{T(it["titulo"])}</a>{selo(it.get("estado"))}</span>'
        else:
            tit = f'<span class="tit">{T(it["titulo"])}{selo(it.get("estado"))}</span>'
        txt = f'<p>{T(it["texto"])}</p>' if it.get("texto") else ""
        itens.append(f"<li>{rot}{tit}{txt}</li>")
    return f'{titulo}\n    <ul class="lista">\n      ' + "\n      ".join(itens) + "\n    </ul>"


def render_pagina(pagina_id, titulo, introducao, corpo):
    return f'''<section class="view" data-view="{pagina_id}">
  <div class="pag-topo"><div class="wrap">
    <p class="migalha"><a href="#inicio">{T(UI["inicio"])}</a> / {T(titulo)}</p>
    <h1>{T(titulo)}</h1>
    <p class="lead">{T(introducao)}</p>
  </div></div>
  <div class="wrap pag-corpo">
    {corpo}
  </div>
</section>'''


def coletar_subpaginas():
    """Acha todos os itens com 'subpagina' → lista de (página-mãe, item)."""
    achados = []
    for p in PAGINAS:
        for sec in p["secoes"]:
            for it in sec.get("itens", []):
                if it.get("subpagina"):
                    achados.append((p, it))
    return achados


def render_bloco(b):
    tipo = b.get("tipo", "texto")
    if tipo == "titulo":
        return f"<h2>{T(b['texto'])}</h2>"
    if tipo == "lista":
        return '<ul class="marcadores">' + "".join(f"<li>{T(x)}</li>" for x in b["itens"]) + "</ul>"
    if tipo == "html":
        return b["html"]
    return f'<p class="texto">{T(b["texto"])}</p>'


def render_subpagina(mae, item):
    sub = item["subpagina"]
    titulo = sub.get("titulo", item["titulo"])
    intro = sub.get("introducao", item.get("texto", ""))
    corpo = "\n    ".join(render_bloco(b) for b in sub.get("conteudo", []))
    return f'''<section class="view" data-view="{sub["id"]}" data-pai="{mae["id"]}">
  <div class="pag-topo"><div class="wrap">
    <p class="migalha"><a href="#inicio">{T(UI["inicio"])}</a> / <a href="#{mae["id"]}">{T(mae["titulo"])}</a> / {T(titulo)}</p>
    <h1>{T(titulo)}{selo(item.get("estado"))}</h1>
    <p class="lead">{T(intro)}</p>
  </div></div>
  <div class="wrap pag-corpo">
    {corpo}
    <p class="voltar"><a href="#{mae["id"]}">← {T(UI["voltar"])} {T(mae["titulo"])}</a></p>
  </div>
</section>'''


def render_contato():
    cards = []
    for a in AUTORES:
        partes = [f'<a href="mailto:{a["email"]}">{T(UI["enviar_email"])}</a>']
        perfil = links_perfil(a, False)
        if perfil:
            partes.append(perfil)
        cards.append(f'''<div class="contato-card"><h2>{T(a["nome"])}</h2><p class="email">{a["email"]}</p>
        <p>{" · ".join(partes)}</p></div>''')
    return render_pagina("contato", UI["contato"], CONTATO["introducao"],
                         '<div class="contato-grade">\n      ' + "\n      ".join(cards) + "\n    </div>")


def gerar_html():
    paginas = "\n\n".join(
        render_pagina(p["id"], p["titulo"], p.get("introducao", ""),
                      "\n    ".join(render_secao(s) for s in p["secoes"]))
        for p in PAGINAS)
    paginas += "\n\n" + "\n\n".join(render_subpagina(m, it) for m, it in coletar_subpaginas())
    titulos = {"pt": texto_puro(SITE["titulo_aba_navegador"], "pt"),
               "en": texto_puro(SITE["titulo_aba_navegador"], "en")}
    js = JS % {"titulos": json.dumps(titulos, ensure_ascii=False),
               "padrao": json.dumps(SITE.get("idioma_padrao", "navegador"))}
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{titulos["pt"]}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<!-- Gerado por gerar_site.py — para mudar o conteúdo, edite o script e rode de novo. -->
<style>{CSS % CORES}{CSS_IDIOMA}</style>
</head>
<body data-view="inicio">
{render_topo()}
{render_menu()}
{render_cabecalho()}
<main>
{render_inicio()}

{paginas}

{render_contato()}
</main>
<footer><div class="wrap">
  <p>{nomes_autores()} · {T(SITE["universidade"])} · {SITE["ano"]}</p>
  <nav aria-label="Footer"><a href="#inicio">{T(UI["inicio"])}</a><a href="#contato">{T(UI["contato"])}</a></nav>
</div></footer>
<script>{js}</script>
</body>
</html>
'''


# ╔══════════════════════════════════════════════════════════════════════╗
# ║  PARTE 4 — GERAR O ARQUIVO                                           ║
# ╚══════════════════════════════════════════════════════════════════════╝

if __name__ == "__main__":
    ids = [p["id"] for p in PAGINAS] + [it["subpagina"]["id"] for _, it in coletar_subpaginas()]
    assert len(ids) == len(set(ids)), "Duas páginas com o mesmo 'id' — cada uma precisa de um id único."
    assert "inicio" not in ids and "contato" not in ids, "Os ids 'inicio' e 'contato' já são usados pelo site."
    saida = Path(__file__).with_name(SITE["arquivo_saida"])
    saida.write_text(gerar_html(), encoding="utf-8")
    print(f"Site gerado: {saida}")