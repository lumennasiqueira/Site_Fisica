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


# ╔══════════════════════════════════════════════════════════════════════╗
# ║  (a partir daqui: layout v3 — fundo escuro/claro, logo centralizada) ║
# ╚══════════════════════════════════════════════════════════════════════╝
import json
import math
import random
from pathlib import Path

# ╔══════════════════════════════════════════════════════════════════════╗
# ║  PARTE 2 — FIGURAS (SVG gerado em Python; textos em inglês)          ║
# ╚══════════════════════════════════════════════════════════════════════╝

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


def miniatura(nome, grande=False):
    """Desenhos em traço branco para os cartões (fundo com o gradiente do site).
    nome: "curva", "orbita", "cones", "rede", "onda" ou "pendulo"."""
    if nome == "curva" and grande:
        d = ("M52 112 L150 112 C166 112 170 252 182 252 C194 252 198 112 214 112 L372 112 "
             "C386 112 390 168 400 168 C410 168 414 112 428 112 L526 112 L531 136 L551 136 L556 112 L624 112")
        return f'''<svg viewBox="0 0 660 371" width="100%" height="100%" role="img" aria-label="Light curve of an eclipsing binary showing a primary eclipse, a secondary eclipse and a planet transit">
<path d="M52 40 L52 304 L624 304" fill="none" stroke="#fff" stroke-opacity=".4"/>
<path d="{d}" fill="none" stroke="#FFD98A" stroke-width="1.8"/>
<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="3.6" stroke-linecap="round" stroke-dasharray="0 7" transform="translate(1 2.5)"/>
<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3.6" stroke-linecap="round" stroke-dasharray="0 9" transform="translate(4 -2)"/>
<g font-family="Inter, sans-serif" font-size="14" fill="#fff" fill-opacity=".85">
<text x="182" y="280" text-anchor="middle">primary eclipse</text><text x="400" y="196" text-anchor="middle">secondary eclipse</text>
<text x="541" y="164" text-anchor="middle">planet transit</text><text x="624" y="332" text-anchor="end">time (days)</text>
<text x="28" y="172" text-anchor="middle" transform="rotate(-90 28 172)">relative flux</text></g></svg>'''
    w = 'width="78%" aria-hidden="true"'
    if nome == "curva":
        d = "M20 80 L104 80 C116 80 120 150 128 150 C136 150 140 80 152 80 L226 80 L231 102 L253 102 L258 80 L300 80"
        return (f'<svg viewBox="0 0 320 200" {w}><path d="{d}" fill="none" stroke="#FFD98A" stroke-width="2"/>'
                f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="3.6" stroke-linecap="round" '
                f'stroke-dasharray="0 7" transform="translate(1 2)"/></svg>')
    if nome == "orbita":
        return (f'<svg viewBox="0 0 320 200" {w}><ellipse cx="160" cy="100" rx="122" ry="36" fill="none" stroke="#fff" '
                'stroke-opacity=".6" stroke-width="1.6" stroke-dasharray="4 5" transform="rotate(-10 160 100)"/>'
                '<circle cx="146" cy="100" r="15" fill="#FFD98A"/><circle cx="184" cy="100" r="8" fill="#FFB07A"/>'
                '<circle cx="274" cy="80" r="7" fill="#8FB4FF"/></svg>')
    if nome == "cones":
        return (f'<svg viewBox="0 0 320 200" {w}><g fill="none" stroke="#fff" stroke-width="2">'
                '<path d="M112 34 L160 100 L208 34"/><ellipse cx="160" cy="34" rx="48" ry="10"/>'
                '<path d="M112 166 L160 100 L208 166"/><ellipse cx="160" cy="166" rx="48" ry="10"/></g>'
                '<path d="M66 100 L254 100" stroke="#FFD98A" stroke-width="2" stroke-dasharray="6 5"/>'
                '<circle cx="160" cy="100" r="4" fill="#fff"/></svg>')
    if nome == "rede":
        r = 28
        hx = r * math.sqrt(3) / 2
        centros = [(160 - 2 * hx, 100), (160, 100), (160 + 2 * hx, 100), (160 - hx, 100 - 1.5 * r),
                   (160 + hx, 100 - 1.5 * r), (160 - hx, 100 + 1.5 * r), (160 + hx, 100 + 1.5 * r)]
        d, sitios = "", set()
        for cx, cy in centros:
            vs = [(cx + r * math.cos(math.radians(90 + 60 * k)), cy - r * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
            d += "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in vs) + " Z "
            for k, (x, y) in enumerate(vs):
                sitios.add((round(x, 1), round(y, 1), k % 2))
        pontos = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{"#fff" if k == 0 else "#8FB4FF"}"/>' for x, y, k in sorted(sitios))
        pontos += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="#FFD98A"/>' for x, y in centros)
        return f'<svg viewBox="0 0 320 200" {w}><path d="{d.strip()}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.6"/>{pontos}</svg>'
    if nome == "pendulo":
        return (f'<svg viewBox="0 0 320 200" {w}><path d="M120 28 L200 28" stroke="#fff" stroke-opacity=".6" stroke-width="4"/>'
                '<path d="M160 30 L160 178" stroke="#fff" stroke-opacity=".35" stroke-dasharray="4 5"/>'
                '<path d="M118 164 A140 140 0 0 0 202 164" fill="none" stroke="#fff" stroke-opacity=".35" stroke-dasharray="4 5"/>'
                '<path d="M160 30 L203 160" stroke="#fff" stroke-width="2"/><circle cx="203" cy="160" r="13" fill="#8FB4FF"/></svg>')
    # "onda" (padrão)
    pts = " L".join(f"{x} {100 + 55 * math.exp(-((x - 160) / 60) ** 2) * math.sin(2 * math.pi * x / 40):.1f}" for x in range(20, 301, 4))
    return (f'<svg viewBox="0 0 320 200" {w}><path d="M20 100 L300 100" stroke="#fff" stroke-opacity=".3"/>'
            f'<path d="M{pts}" fill="none" stroke="#fff" stroke-width="2"/></svg>')


# ╔══════════════════════════════════════════════════════════════════════╗
# ║  PARTE 3 — MONTAGEM DO HTML  (normalmente não precisa mexer)         ║
# ╚══════════════════════════════════════════════════════════════════════╝
#
# Opções novas (todas opcionais; se quiser, crie-as na PARTE 1):
#   SITE["tema_padrao"]  = "escuro" ou "claro"         (padrão: "escuro")
#   DESTAQUE = {"pagina": "astrofisica", "item": 0}    → qual item vai no destaque grande
#              (padrão: o primeiro item que tem subpágina; senão, o primeiro do site)
#   Em qualquer página:  "cor": {"escuro": "#8FB4FF", "claro": "#2B5FD9"}
#   Em qualquer item:    "figura": "curva" | "orbita" | "cones" | "rede" | "onda" | "pendulo"

UI_PADRAO = {
    "inicio": {"pt": "Início", "en": "Home"},
    "contato": {"pt": "Contato", "en": "Contact"},
    "navegacao": {"pt": "Navegação", "en": "Navigation"},
    "novidades": {"pt": "Novidades", "en": "News"},
    "enviar_email": {"pt": "Enviar e-mail", "en": "Send e-mail"},
    "email": {"pt": "e-mail", "en": "e-mail"},
    "abrir": {"pt": "Abrir", "en": "Open"},
    "voltar": {"pt": "Voltar para", "en": "Back to"},
    "ver_tudo": {"pt": "Ver tudo", "en": "See all"},
    "sobre": {"pt": "Sobre nós", "en": "About us"},
    "tema_claro": {"pt": "Tema claro", "en": "Light theme"},
    "tema_escuro": {"pt": "Tema escuro", "en": "Dark theme"},
    "buscar": {"pt": "Buscar", "en": "Search"},
    "menu": {"pt": "Menu", "en": "Menu"},
}
UI = {**UI_PADRAO, **globals().get("UI", {})}

# cores de cada área, na ordem das PAGINAS (escuro, claro)
CORES_AREAS = [("#C9B2F2", "#6B35C0"), ("#FFD98A", "#8A5A00"), ("#8FB4FF", "#2B5FD9"),
               ("#8EE3BF", "#1E6B3A"), ("#FFB59E", "#A63D1E"), ("#9EE6F0", "#0E6B78")]
FIGURAS_AREAS = [("onda", "pendulo"), ("rede", "cones"), ("curva", "orbita"), ("pendulo", "curva"),
                 ("onda", "rede"), ("orbita", "cones")]

CSS = """
:root {
  color-scheme: dark;
  --bg: #0F0B1E; --sup: #17112C; --ink: #EEEAF8; --muted: #A9A0C4; --rule: #2C2448; --link: #C9B2F2;
  --grad: linear-gradient(140deg, %(grad_inicio)s 0%%, %(grad_fim)s 100%%);
  --serif: 'Source Serif 4', Georgia, serif;
}
html[data-tema="claro"] {
  color-scheme: light;
  --bg: %(fundo)s; --sup: %(fundo_suave)s; --ink: %(texto)s; --muted: %(texto_suave)s; --rule: %(borda)s; --link: %(roxo_medio)s;
}
.area { --a: var(--a-esc); }
html[data-tema="claro"] .area { --a: var(--a-cla); }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; } }
* { margin: 0; padding: 0; box-sizing: border-box; min-width: 0; }
html { scroll-behavior: smooth; }
body { font-family: 'Inter', system-ui, sans-serif; font-size: 16px; background: var(--bg); color: var(--ink); line-height: 1.6; overflow-x: clip; }
a { color: inherit; text-underline-offset: 3px; }
a:hover { color: var(--link); }
a:focus-visible, button:focus-visible { outline: 2px solid var(--link); outline-offset: 3px; border-radius: 4px; }
.wrap { max-width: 1240px; margin: 0 auto; padding: 0 clamp(1rem, 3vw, 1.5rem); }
.serif, h1, h2, h3 { font-family: var(--serif); font-weight: 600; line-height: 1.2; }
.muted { color: var(--muted); }

/* idioma e tema */
html[lang="en"] [data-l="pt"], html:not([lang="en"]) [data-l="en"] { display: none !important; }
html[data-tema="claro"] .so-escuro, html:not([data-tema="claro"]) .so-claro { display: none !important; }

/* topo: logo no centro */
.topo { border-bottom: 1px solid var(--rule); }
.mast { display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); align-items: center; gap: 12px; padding-top: 14px; }
.mast-esq, .mast-dir { display: flex; align-items: center; gap: 8px; }
.mast-dir { justify-content: flex-end; }
.marca { display: flex; align-items: center; gap: 12px; text-decoration: none; }
.marca svg { width: 40px; height: 40px; flex-shrink: 0; }
.marca span { font-family: var(--serif); font-size: clamp(24px, 3vw, 34px); font-weight: 600; line-height: 1; white-space: nowrap; }
.pilula { display: flex; align-items: center; gap: 8px; height: 44px; padding: 0 14px; border-radius: 999px; border: 1px solid var(--rule); background: transparent; color: var(--ink); font: inherit; font-size: 14px; cursor: pointer; }
.pilula:hover { border-color: var(--link); }
.pilula svg { width: 18px; height: 18px; }
.redondo { width: 44px; padding: 0; justify-content: center; }
.idioma { display: flex; border: 1px solid var(--rule); border-radius: 999px; overflow: hidden; }
.idioma button { border: 0; height: 42px; padding: 0 12px; font: inherit; font-size: 13px; background: transparent; color: var(--ink); cursor: pointer; }
.idioma button[aria-pressed="true"] { background: var(--ink); color: var(--bg); font-weight: 600; }
.secoes { display: flex; flex-wrap: wrap; justify-content: center; gap: 0 28px; margin-top: 14px; border-top: 1px solid var(--rule); font-size: 14.5px; font-weight: 500; }
.secoes a { text-decoration: none; padding: 12px 0; border-bottom: 2px solid transparent; }
.secoes a.atual { border-bottom-color: var(--ink); }
@media (max-width: 700px) {
  .mast { grid-template-columns: auto auto; }
  .marca { grid-column: 1 / -1; order: -1; justify-self: center; }
  .pilula .rotulo { display: none; }
  .pilula { padding: 0 12px; }
}

/* menu lateral (três pontinhos) */
.cortina { position: fixed; inset: 0; background: rgba(8, 4, 20, 0.55); opacity: 0; pointer-events: none; transition: opacity 0.25s; z-index: 60; }
.cortina.aberta { opacity: 1; pointer-events: auto; }
.gaveta { position: fixed; top: 0; right: 0; bottom: 0; z-index: 70; width: min(320px, 86vw); background: var(--sup); color: var(--ink); transform: translateX(100%%); visibility: hidden; transition: transform 0.28s ease, visibility 0s linear 0.28s; display: flex; flex-direction: column; padding: 1rem 1.25rem 1.5rem; overflow-y: auto; }
.gaveta.aberta { transform: none; visibility: visible; transition: transform 0.28s ease; box-shadow: -12px 0 40px rgba(0, 0, 0, 0.35); }
.gaveta-topo { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem; font-size: 13px; color: var(--muted); }
.fechar { font: inherit; font-size: 1.6rem; line-height: 1; background: none; border: 0; width: 44px; height: 44px; border-radius: 50%%; cursor: pointer; color: var(--ink); }
.menu-links { display: flex; flex-direction: column; }
.menu-links a { display: block; padding: 0.75rem 0.6rem; border-radius: 8px; text-decoration: none; font-size: 1.05rem; }
.menu-links a:hover { background: var(--bg); }
.menu-links a.atual { font-weight: 600; color: var(--link); }
.menu-sep { height: 1px; background: var(--rule); margin: 0.5rem 0.6rem; }
.gaveta-rodape { margin-top: auto; padding: 1.25rem 0.6rem 0; font-size: 0.85rem; color: var(--muted); }

/* faixa de apresentação com as figuras (igual nos dois temas) */
.faixa { position: relative; overflow: hidden; color: #fff; background-color: %(grad_inicio)s;
  background-image: radial-gradient(circle, rgba(255,255,255,0.18) 1px, transparent 1px), radial-gradient(circle, rgba(255,255,255,0.09) 1.5px, transparent 1.5px), var(--grad);
  background-size: 42px 42px, 73px 73px, 100%% 100%%; background-position: 0 0, 21px 21px, 0 0; }
.faixa-grade { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 16px 40px; padding-top: 28px; padding-bottom: 52px; }
.faixa-fig { flex: 1 1 240px; max-width: 330px; }
.hero-arte { display: block; width: 100%%; height: auto; filter: drop-shadow(0 8px 24px rgba(10, 4, 40, 0.35)); }
.hero-arte .eq { font-family: var(--serif); font-style: italic; font-size: 15px; fill: #fff; fill-opacity: 0.75; }
.faixa-texto { flex: 2 1 360px; max-width: 540px; text-align: center; }
.faixa-texto .rot { font-size: 13px; color: rgba(255,255,255,0.75); margin-bottom: 10px; }
.faixa-texto .apres { font-family: var(--serif); font-size: clamp(20px, 2.2vw, 25px); line-height: 1.4; text-wrap: balance; }
.faixa-texto .inst { margin-top: 14px; font-size: 14px; color: rgba(255,255,255,0.72); }
.atomo { display: block; width: 56px; height: 56px; margin: 0 auto 10px; }
@media (max-width: 600px) {
  .faixa-texto { order: -1; flex-basis: 100%%; }
  .faixa-fig { flex: 1 1 40%%; max-width: 48%%; }
  .faixa-grade { gap: 12px 12px; padding-bottom: 44px; }
}
.onda { position: absolute; left: 0; right: 0; bottom: 4px; width: 100%%; height: 40px; pointer-events: none; }
.onda path { fill: none; stroke: #fff; stroke-opacity: 0.3; stroke-width: 1.5; vector-effect: non-scaling-stroke; }

/* cartões */
.thumb { aspect-ratio: 16 / 10; border-radius: 4px; overflow: hidden; background: var(--grad); display: flex; align-items: center; justify-content: center; }
.cartao { display: flex; flex-direction: column; gap: 8px; text-decoration: none; }
.cartao:hover h3 { color: var(--link); }
.cartao .rot { margin-top: 4px; font-size: 12.5px; font-weight: 600; color: var(--a); }
.cartao h3 { font-size: 21px; line-height: 1.25; }
.cartao .resumo { font-family: var(--serif); font-size: 16.5px; line-height: 1.45; color: var(--muted); }
.cartao .por { font-size: 13.5px; color: var(--muted); }

/* destaques em três colunas */
.tres { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 2fr) minmax(0, 1fr); padding-top: 40px; padding-bottom: 56px; }
.tres > .col-esq { padding-right: 28px; display: flex; flex-direction: column; gap: 28px; }
.tres > .col-meio { border-left: 1px solid var(--rule); padding: 0 28px; text-align: center; }
.tres > .col-dir { border-left: 1px solid var(--rule); padding-left: 28px; }
.col-meio .cartao { gap: 12px; }
.col-meio h3 { font-size: clamp(28px, 3.2vw, 40px); line-height: 1.1; text-wrap: balance; }
.col-meio .resumo { font-size: 19px; max-width: 48ch; margin: 0 auto; }
.feed { list-style: none; margin-top: 10px; }
.feed li { padding: 14px 0; border-top: 1px solid var(--rule); }
.feed time { display: block; font-size: 12.5px; font-weight: 600; color: var(--link); }
.feed p { font-family: var(--serif); font-size: 17px; line-height: 1.4; }
@media (max-width: 900px) {
  .tres { grid-template-columns: minmax(0, 1fr); gap: 36px; }
  .tres > * { border-left: 0 !important; padding-left: 0 !important; padding-right: 0 !important; }
}

/* blocos por área na página inicial */
.bloco { padding-bottom: 56px; }
.bloco-topo { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 8px 24px; border-top: 1px solid var(--ink); padding-top: 14px; margin-bottom: 22px; }
.bloco-topo h2 { font-size: 30px; color: var(--a); }
.bloco-topo a { font-size: 14px; font-weight: 500; text-decoration: none; color: var(--muted); padding: 10px 0; }
.grade { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 36px 32px; }

/* sobre nós */
.sobre { background: var(--sup); border-top: 1px solid var(--rule); text-align: center; }
.sobre .wrap { max-width: 1000px; padding-top: 56px; padding-bottom: 56px; }
.sobre h2 { font-size: 30px; }
.sobre .txt { max-width: 62ch; margin: 14px auto 0; font-family: var(--serif); font-size: 18px; color: var(--muted); }
.autores { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 36px; margin-top: 32px; }
.foto { width: 72px; height: 72px; margin: 0 auto 12px; border-radius: 50%%; background: var(--grad); color: #fff; display: flex; align-items: center; justify-content: center; font-family: var(--serif); font-size: 26px; }
.autor h3 { font-size: 21px; }
.autor p { max-width: 38ch; margin: 4px auto 0; color: var(--muted); }
.autor .links { margin-top: 10px; font-size: 14px; }
.autor .links a { color: var(--link); }

/* páginas internas */
.view { display: none; }
.view.ativa { display: block; animation: surge 0.3s ease both; }
@keyframes surge { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
.pag-topo { border-bottom: 1px solid var(--rule); padding: clamp(1.75rem, 4vw, 3rem) 0 clamp(1.5rem, 3vw, 2.25rem); text-align: center; }
.migalha { font-size: 13px; color: var(--muted); margin-bottom: 0.5rem; }
.migalha a { color: var(--link); }
.pag-topo h1 { font-size: clamp(2rem, 4.5vw, 3rem); color: var(--a); margin-bottom: 0.6rem; }
.pag-topo .lead { max-width: 62ch; margin: 0 auto; color: var(--muted); font-family: var(--serif); font-size: 1.15rem; }
.pag-corpo { padding-top: clamp(1.75rem, 4vw, 2.5rem); }
.pag-corpo > * { max-width: 820px; margin-left: auto; margin-right: auto; }
.pag-corpo > .contato-grade { max-width: 900px; }
.pag-corpo h2 { font-size: 1.4rem; margin: 2rem auto 0.4rem; color: var(--a); }
.pag-corpo h2:first-child { margin-top: 0; }
.lista { list-style: none; }
.lista li { padding: 1.1rem 0; border-bottom: 1px solid var(--rule); }
.rotulo { display: inline-block; font-size: 12.5px; font-weight: 600; color: var(--a); margin-bottom: 0.15rem; }
.lista .tit { display: block; font-family: var(--serif); font-size: 1.2rem; font-weight: 600; }
.lista .tit a { text-decoration: none; }
.lista .tit a:hover { color: var(--link); text-decoration: underline; }
.lista p { font-family: var(--serif); font-size: 1.02rem; color: var(--muted); }
.abrir { white-space: nowrap; font-family: 'Inter', system-ui, sans-serif; font-size: 0.9rem; font-weight: 500; color: var(--link); }
.pubs { list-style: none; counter-reset: pub; }
.pubs li { position: relative; padding: 1.1rem 0 1.1rem 2.4rem; border-bottom: 1px solid var(--rule); counter-increment: pub; }
.pubs li::before { content: '[' counter(pub) ']'; position: absolute; left: 0; top: 1.2rem; font-size: 0.85rem; color: var(--muted); }
.pub-tit { font-family: var(--serif); font-size: 1.15rem; font-weight: 600; }
.pub-aut { font-size: 0.92rem; }
.pub-ref { font-size: 0.9rem; color: var(--muted); }
.pub-links { margin-top: 0.35rem; font-size: 0.85rem; display: flex; flex-wrap: wrap; gap: 0.35rem; }
.pub-links a { text-decoration: none; border: 1px solid var(--rule); border-radius: 999px; padding: 0.1rem 0.7rem; }
.pub-links a:hover { border-color: var(--link); }
.estado { display: inline-block; font-family: 'Inter', system-ui, sans-serif; font-size: 0.75rem; font-weight: 600; padding: 0.05rem 0.6rem; border-radius: 999px; background: #FFF4D9; color: #7A5200; vertical-align: 2px; margin-left: 0.35rem; white-space: nowrap; }
.estado.verde { background: #E3F4EA; color: #1E6B3A; }
.pag-corpo .texto { margin: 0.5rem auto 1rem; font-family: var(--serif); font-size: 1.1rem; line-height: 1.7; }
.marcadores { margin: 0.5rem auto 1rem; padding-left: 1.2rem; font-family: var(--serif); font-size: 1.08rem; }
.marcadores li { margin-bottom: 0.4rem; }
.voltar { margin-top: 2.5rem; font-size: 0.95rem; }
.voltar a { color: var(--link); }
.pag-topo h1 .estado { font-size: 0.8rem; vertical-align: 0.5em; }
.contato-grade { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1.25rem; }
.contato-card { border: 1px solid var(--rule); border-radius: 12px; padding: 1.25rem 1.4rem; text-align: center; }
.contato-card h2 { margin: 0 0 0.3rem; font-size: 1.2rem; color: var(--ink); }
.contato-card p { font-size: 0.93rem; color: var(--muted); }
.contato-card .email { color: var(--ink); font-weight: 500; overflow-wrap: anywhere; }
.contato-card a { color: var(--link); }

/* simulações (a tela fica clara nos dois temas) */
.sim { border: 1px solid var(--rule); border-radius: 12px; overflow: hidden; margin-bottom: 1.5rem; background: var(--sup); }
.sim-tela { display: block; width: 100%%; height: 320px; background: #F6F3FD; }
.sim-controles { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 0.75rem 1.5rem; padding: 1rem 1.25rem 1.25rem; align-items: center; }
.sim-controles label { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 0.2rem 0.75rem; font-size: 0.9rem; color: var(--muted); }
.sim-controles input[type=range] { grid-column: 1 / -1; width: 100%%; accent-color: var(--link); min-height: 32px; }
.sim-controles output { font-variant-numeric: tabular-nums; color: var(--ink); font-weight: 500; white-space: nowrap; }
.sim-resultado { font-size: 0.95rem; }
.sim-resultado strong { color: var(--link); white-space: nowrap; }
.sim-botao { justify-self: start; font: inherit; font-size: 0.9rem; border: 1px solid var(--rule); background: transparent; color: var(--ink); border-radius: 999px; padding: 0.4rem 1.1rem; min-height: 40px; cursor: pointer; }

/* rodapé */
footer { border-top: 1px solid var(--rule); text-align: center; padding: 40px 0 32px; margin-top: 0; }
footer .nome { font-family: var(--serif); font-size: 26px; font-weight: 600; }
footer nav { display: flex; flex-wrap: wrap; justify-content: center; gap: 0 22px; margin-top: 12px; font-size: 14px; color: var(--muted); }
footer nav a { text-decoration: none; padding: 8px 0; }
footer .lic { margin-top: 16px; font-size: 13px; color: var(--muted); }
"""

JS = """
{
  // ── Tema (escuro / claro) ──
  const raiz = document.documentElement;
  document.getElementById('trocarTema').addEventListener('click', () => {
    const novo = raiz.dataset.tema === 'claro' ? 'escuro' : 'claro';
    raiz.dataset.tema = novo;
    try { localStorage.setItem('tema', novo); } catch (e) {}
  });

  // Animações das figuras param se o sistema pedir menos movimento
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('.faixa svg').forEach(s => { try { s.pauseAnimations(); } catch (e) {} });
  }

  // ── Idioma (Português / English) ──
  const TITULOS = %(titulos)s;
  const PADRAO = %(padrao)s;
  const botoesIdioma = document.querySelectorAll('.idioma button');
  const aplicarIdioma = (l) => {
    raiz.lang = l === 'en' ? 'en' : 'pt-BR';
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
    document.querySelectorAll('.menu-links a, .secoes a').forEach(a =>
      a.classList.toggle('atual', a.getAttribute('href') === '#' + doMenu));
    fecharMenu(false);
    window.scrollTo(0, 0);
  };
  window.addEventListener('hashchange', mostrar);
  mostrar();
}
"""

ICONE_ATOMO = ('<svg viewBox="0 0 80 80" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="3.5">'
               '<ellipse cx="40" cy="40" rx="35" ry="12"/><ellipse cx="40" cy="40" rx="35" ry="12" transform="rotate(60 40 40)"/>'
               '<ellipse cx="40" cy="40" rx="35" ry="12" transform="rotate(120 40 40)"/></g>'
               '<circle cx="40" cy="40" r="7" fill="#FFD98A"/></svg>')
ICONE_PONTOS = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="5" r="2" fill="currentColor"/>'
                '<circle cx="12" cy="12" r="2" fill="currentColor"/><circle cx="12" cy="19" r="2" fill="currentColor"/></svg>')
ICONE_BUSCA = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
               '<circle cx="11" cy="11" r="7"/><path d="M20 20 L16 16"/></svg>')
ICONE_SOL = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="4"/>'
             '<path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>')
ICONE_LUA = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
             '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>')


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
    if isinstance(v, dict):
        return v.get(idioma, v.get("pt", ""))
    return v


def nomes_autores():
    nomes = [T(a["nome"]) for a in AUTORES]
    return nomes[0] if len(nomes) == 1 else " &amp; ".join([", ".join(nomes[:-1]), nomes[-1]])


def iniciais(autor):
    if autor.get("inicial"):
        return autor["inicial"]
    nome = texto_puro(autor["nome"], "pt").strip("[] ")
    return "".join(p[0] for p in nome.split()[:2]).upper() or "?"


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


def estilo_area(i, pagina):
    esc, cla = CORES_AREAS[i % len(CORES_AREAS)]
    cor = pagina.get("cor")
    if isinstance(cor, dict):
        esc, cla = cor.get("escuro", esc), cor.get("claro", cla)
    elif isinstance(cor, str):
        esc = cla = cor
    return f'class="area" style="--a-esc: {esc}; --a-cla: {cla}"'


def coletar_subpaginas():
    """Acha todos os itens com 'subpagina' → lista de (página-mãe, item)."""
    achados = []
    for p in PAGINAS:
        for sec in p["secoes"]:
            for it in sec.get("itens", []):
                if it.get("subpagina"):
                    achados.append((p, it))
    return achados


def cartoes_da_pagina(i, pagina):
    """Transforma os itens de uma página em dados de cartão para a página inicial."""
    figs = FIGURAS_AREAS[i % len(FIGURAS_AREAS)]
    cartoes = []
    for sec in pagina["secoes"]:
        for it in sec.get("itens", []):
            if it.get("subpagina"):
                href = "#" + it["subpagina"]["id"]
            elif it.get("link") and it["link"] != "#":
                href = it["link"]
            else:
                href = "#" + pagina["id"]
            if sec.get("tipo") == "pubs":
                rot = sec.get("titulo") or {"pt": "Publicação", "en": "Publication"}
                resumo, por = it.get("ref", ""), it.get("autores", "")
            else:
                rot = it.get("rotulo") or sec.get("titulo") or pagina["titulo"]
                resumo, por = it.get("texto", ""), it.get("autores", it.get("por", ""))
            cartoes.append({"pagina": pagina, "i": i, "item": it, "href": href, "rot": rot,
                            "titulo": it["titulo"], "resumo": resumo, "por": por,
                            "figura": it.get("figura", figs[len(cartoes) % 2])})
    return cartoes


def render_cartao(c, grande=False):
    destino = ' target="_blank" rel="noopener"' if c["href"].startswith("http") else ""
    estado = ""
    if c["item"].get("estado"):
        estado = f' · <span class="muted">{T(c["item"]["estado"][0])}</span>'
    por = f'<p class="por">{T(c["por"])}</p>' if c["por"] else ""
    resumo = f'<p class="resumo">{T(c["resumo"])}</p>' if c["resumo"] else ""
    return f'''<a class="cartao" href="{c["href"]}"{destino}>
  <div class="thumb">{miniatura(c["figura"], grande)}</div>
  <p class="rot">{T(c["rot"])}{estado}</p>
  <h3>{T(c["titulo"])}</h3>
  {resumo}{por}
</a>'''


def escolher_destaques(por_pagina):
    todos = [c for cs in por_pagina for c in cs]
    if not todos:
        return None, []
    dest = None
    conf = globals().get("DESTAQUE")
    if conf:
        for cs in por_pagina:
            if cs and cs[0]["pagina"]["id"] == conf.get("pagina"):
                dest = cs[min(conf.get("item", 0), len(cs) - 1)]
    if dest is None:
        dest = next((c for c in todos if c["item"].get("subpagina")), todos[0])
    laterais = []
    for cs in por_pagina:                       # um de cada outra página
        for c in cs:
            if c is not dest and c["pagina"] is not dest["pagina"]:
                laterais.append(c)
                break
        if len(laterais) == 2:
            break
    for c in todos:                             # completa, se faltar
        if len(laterais) == 2:
            break
        if c is not dest and c not in laterais:
            laterais.append(c)
    return dest, laterais


def render_topo():
    secoes = "\n    ".join(f'<a href="#{p["id"]}">{T(p["titulo"])}</a>' for p in PAGINAS)
    return f'''<header class="topo"><div class="wrap">
  <div class="mast">
    <div class="mast-esq">
      <a class="pilula redondo" href="#inicio" aria-label="Buscar" data-aria-pt="Buscar" data-aria-en="Search">{ICONE_BUSCA}</a>
      <div class="idioma" role="group" aria-label="Idioma / Language">
        <button type="button" data-lang="pt" aria-pressed="true">PT</button>
        <button type="button" data-lang="en" aria-pressed="false">EN</button>
      </div>
    </div>
    <a class="marca" href="#inicio">{ICONE_ATOMO}<span>{T(SITE["titulo"])}</span></a>
    <div class="mast-dir">
      <button type="button" class="pilula" id="trocarTema">
        <span class="so-escuro" style="display: contents">{ICONE_SOL}<span class="rotulo">{T(UI["tema_claro"])}</span></span>
        <span class="so-claro" style="display: contents">{ICONE_LUA}<span class="rotulo">{T(UI["tema_escuro"])}</span></span>
      </button>
      <button type="button" class="pilula" id="abrirMenu" aria-expanded="false" aria-controls="menu"><span class="rotulo">{T(UI["menu"])}</span>{ICONE_PONTOS}</button>
    </div>
  </div>
  <nav class="secoes" aria-label="Seções">
    {secoes}
    <a href="#contato">{T(UI["contato"])}</a>
  </nav>
</div></header>'''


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


def render_faixa():
    cm = f'<div class="faixa-fig">{figura_materia_condensada()}</div>' if FIGURAS.get("materia_condensada", True) else ""
    astro = f'<div class="faixa-fig">{figura_astrofisica()}</div>' if FIGURAS.get("astrofisica", True) else ""
    atomo = figura_atomo() if FIGURAS.get("atomo", True) else ""
    onda = figura_onda() if FIGURAS.get("onda", True) else ""
    return f'''<section class="faixa" aria-label="Apresentação">
  <div class="wrap faixa-grade">
    {cm}
    <div class="faixa-texto">
      {atomo}
      <p class="rot">{T(SITE["rotulo"])}</p>
      <p class="apres">{T(SOBRE["destaque"])}</p>
      <p class="inst">{T(SITE["programa"])} · {T(SITE["universidade"])}</p>
    </div>
    {astro}
  </div>
  {onda}
</section>'''


def render_inicio():
    por_pagina = [cartoes_da_pagina(i, p) for i, p in enumerate(PAGINAS)]
    dest, laterais = escolher_destaques(por_pagina)

    def com_area(c, html):
        return f'<div {estilo_area(c["i"], c["pagina"])}>{html}</div>'

    esq = "\n".join(com_area(c, render_cartao(c)) for c in laterais)
    meio = com_area(dest, render_cartao(dest, grande=True)) if dest else ""
    novidades = []
    for data, texto, link in NOVIDADES:
        extra = f' <a href="{link[1]}" style="color: var(--link)">{T(link[0])}</a>' if link else ""
        novidades.append(f"<li><time>{T(data)}</time><p>{T(texto)}{extra}</p></li>")

    blocos = []
    for i, (p, cs) in enumerate(zip(PAGINAS, por_pagina)):
        cs = [c for c in cs if c is not dest][:3]
        if not cs:
            continue
        cards = "\n".join(render_cartao(c) for c in cs)
        blocos.append(f'''<section class="wrap bloco" id="bloco-{p["id"]}"><div {estilo_area(i, p)}>
  <div class="bloco-topo"><h2>{T(p["titulo"])}</h2><a href="#{p["id"]}">{T(UI["ver_tudo"])} →</a></div>
  <div class="grade">{cards}</div>
</div></section>''')

    paragrafos = "".join(f'<p class="txt">{T(x)}</p>' for x in SOBRE.get("paragrafos", []))
    autores = "\n".join(
        f'''<div class="autor"><div class="foto" aria-hidden="true">{iniciais(a)}</div>
      <h3>{T(a["nome"])}</h3><p>{T(a.get("descricao", ""))}</p><p class="links">{links_perfil(a)}</p></div>'''
        for a in AUTORES)
    return f'''<section class="view" data-view="inicio">
{render_faixa()}
<div class="wrap tres">
  <div class="col-esq">{esq}</div>
  <div class="col-meio">{meio}</div>
  <aside class="col-dir" aria-labelledby="tit-novidades">
    <h2 id="tit-novidades" style="font-size: 24px">{T(UI["novidades"])}</h2>
    <ol class="feed">{"".join(novidades)}</ol>
  </aside>
</div>
{"".join(blocos)}
<section class="sobre"><div class="wrap">
  <h2>{T(UI["sobre"])}</h2>
  {paragrafos}
  <div class="autores">{autores}</div>
</div></section>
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


def render_pagina(pagina_id, titulo, introducao, corpo, area="", pai=None):
    migalha = f'<a href="#inicio">{T(UI["inicio"])}</a>'
    if pai:
        migalha += f' / <a href="#{pai["id"]}">{T(pai["titulo"])}</a>'
    data_pai = f' data-pai="{pai["id"]}"' if pai else ""
    return f'''<section class="view" data-view="{pagina_id}"{data_pai}>
<div {area or 'class="area" style="--a-esc: var(--ink); --a-cla: var(--ink)"'}>
  <div class="pag-topo"><div class="wrap">
    <p class="migalha">{migalha}</p>
    <h1>{titulo}</h1>
    <p class="lead">{T(introducao)}</p>
  </div></div>
  <div class="wrap pag-corpo">
    {corpo}
  </div>
</div>
</section>'''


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
    i = PAGINAS.index(mae)
    titulo = sub.get("titulo", item["titulo"])
    intro = sub.get("introducao", item.get("texto", ""))
    corpo = "\n    ".join(render_bloco(b) for b in sub.get("conteudo", []))
    corpo += f'\n    <p class="voltar"><a href="#{mae["id"]}">← {T(UI["voltar"])} {T(mae["titulo"])}</a></p>'
    return render_pagina(sub["id"], T(titulo) + selo(item.get("estado")), intro, corpo,
                         area=estilo_area(i, mae), pai=mae)


def render_contato():
    cards = []
    for a in AUTORES:
        partes = [f'<a href="mailto:{a["email"]}">{T(UI["enviar_email"])}</a>']
        perfil = links_perfil(a, False)
        if perfil:
            partes.append(perfil)
        cards.append(f'''<div class="contato-card"><h2>{T(a["nome"])}</h2><p class="email">{a["email"]}</p>
        <p>{" · ".join(partes)}</p></div>''')
    intro = globals().get("CONTATO", {}).get("introducao", "")
    return render_pagina("contato", T(UI["contato"]), intro,
                         '<div class="contato-grade">\n      ' + "\n      ".join(cards) + "\n    </div>")


def gerar_html():
    paginas = "\n\n".join(
        render_pagina(p["id"], T(p["titulo"]), p.get("introducao", ""),
                      "\n    ".join(render_secao(s) for s in p["secoes"]), area=estilo_area(i, p))
        for i, p in enumerate(PAGINAS))
    paginas += "\n\n" + "\n\n".join(render_subpagina(m, it) for m, it in coletar_subpaginas())
    titulos = {"pt": texto_puro(SITE["titulo_aba_navegador"], "pt"),
               "en": texto_puro(SITE["titulo_aba_navegador"], "en")}
    js = JS % {"titulos": json.dumps(titulos, ensure_ascii=False),
               "padrao": json.dumps(SITE.get("idioma_padrao", "navegador"))}
    tema = "claro" if SITE.get("tema_padrao") == "claro" else "escuro"
    cores = {"grad_inicio": "#3A1070", "grad_fim": "#1A3A8C", "fundo": "#FFFFFF", "fundo_suave": "#F6F3FD",
             "texto": "#1B1530", "texto_suave": "#5E5478", "borda": "#E6E0F5", "roxo_medio": "#6B35C0", **CORES}
    rodape_links = "\n    ".join(f'<a href="#{p["id"]}">{T(p["titulo"])}</a>' for p in PAGINAS)
    return f'''<!DOCTYPE html>
<html lang="pt-BR" data-tema="{tema}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{titulos["pt"]}</title>
<script>try {{ var t = localStorage.getItem('tema'); if (t) document.documentElement.dataset.tema = t; }} catch (e) {{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<!-- Gerado por {Path(__file__).name} — para mudar o conteúdo, edite o script e rode de novo. -->
<style>{CSS % cores}</style>
</head>
<body data-view="inicio">
{render_topo()}
{render_menu()}
<main>
{render_inicio()}

{paginas}

{render_contato()}
</main>
<footer><div class="wrap">
  <p class="nome">{T(SITE["titulo"])}</p>
  <nav aria-label="Rodapé">
    {rodape_links}
    <a href="#contato">{T(UI["contato"])}</a>
  </nav>
  <p class="lic">{nomes_autores()} · {T(SITE["universidade"])} · {SITE["ano"]}</p>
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
