#!/usr/bin/env python3
"""Gera o site estático do portfólio (pt e en) a partir dos dados abaixo.

Uso:  python3 tools/build.py            -> links limpos (edicao/), para publicar
      python3 tools/build.py --preview  -> links com index.html, para prévia local
"""
import html
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW = "--preview" in sys.argv
OUT = os.path.join(ROOT, "site") if PREVIEW else ROOT
GENERATED = ["index.html", "404.html", ".nojekyll", "en", "edicao", "motion-design", "design-grafico"]
SITE_URL = "https://designervhf-max.github.io/portfolio"  # preencher com o endereço final, ex.: https://victorhferreira.com.br

INSTAGRAM = "https://instagram.com/victtorstudio_"
FORBES_IG = "https://www.instagram.com/forbesbr/"
FORBES_POSTS = ["DhEPjHTwz2O", "DgyVOYusiaH", "Da5i8yCAAXv"]  # mais recente primeiro
EMAIL = {"pt": "mailto:designervhf@gmail.com?subject=Contato%20pelo%20portf%C3%B3lio",
         "en": "mailto:designervhf@gmail.com?subject=Portfolio%20inquiry"}
WHATSAPP = {"pt": "https://wa.me/5531983368925?text=Ol%C3%A1%20Victor%2C%20vi%20seu%20portf%C3%B3lio%20e%20gostaria%20de%20conversar%20sobre%20um%20projeto.",
            "en": "https://wa.me/5531983368925?text=Hi%20Victor%2C%20I%20saw%20your%20portfolio%20and%20would%20like%20to%20talk%20about%20a%20project."}

e = html.escape

# ---------------------------------------------------------------- textos
T = {
 "pt": {
  "lang": "pt-BR", "other": "EN", "otherLabel": "Read in English",
  "skip": "Pular para o conteúdo",
  "nav": {"videos": "Vídeos", "edicao": "Edição", "motion": "Motion", "design": "Design", "about": "Sobre", "contact": "Contato"},
  "role": "Videomaker · Editor · Motion designer",
  "forbesChip": "FORBES BRASIL", "weeklyEditor": "Editor da coluna semanal",
  "lead": "Filmo, edito e animo vídeos para marcas e eventos, da captação à finalização.",
  "viewVideos": "Ver vídeos", "talk": "Falar comigo",
  "avail": "Disponível para freelas e projetos",
  "videosFor": "Vídeos para",
  "forbesKick": "Forbes Brasil · desde março de 2026",
  "forbesTitle": "Histórias de grandes empresários brasileiros",
  "forbesText": "Edito toda semana a coluna apresentada por Henrique Tarciano e publicada no Instagram oficial da Forbes Brasil.",
  "forbesLink": "Ver a coluna no Instagram",
  "forbesEp": "Episódio {} da coluna Forbes Brasil",
  "videosTitle": "Vídeos", "videosSub": "Filmagem, edição e motion: os trabalhos principais.",
  "seeEdicao": "Ver edição", "seeMotion": "Ver motion",
  "reelTitle": "Reel 2026", "reelCap": "Trechos de edição e motion",
  "new": "Novo",
  "designAlso": "Também faço design gráfico", "seeDesign": "Ver design",
  "personal": "Projeto pessoal", "beforeAfter": "Antes e depois da edição",
  "aboutTitle": "Sobre mim",
  "aboutAlt": "Victor filmando à beira do gramado de um estádio, com fones e câmera Sony no tripé",
  "about": "Comecei na área financeira e, em 2022, migrei para a criação, retomando algo que me acompanha desde criança. Hoje filmo, edito e animo vídeos, e também faço design gráfico. A bagagem do financeiro ficou: entendo o negócio do cliente antes de pensar na estética. O objetivo de cada vídeo é simples: comunicar com clareza e fazer quem assiste sentir alguma coisa.",
  "expTitle": "Experiência", "eduTitle": "Formação", "toolsTitle": "Ferramentas",
  "exp": [("2025 – atual", "MeetHub", "Videomaker, Editor de Vídeo, Motion e Design", "Editor da coluna semanal da Forbes Brasil no Instagram (desde mar/2026)"),
          ("2022 – atual", "Freelancer", "Editor de Vídeo, Motion Designer e Designer Gráfico", None),
          ("2019 – 2023", "Antes da criação", "Atuei nas áreas financeira e administrativa", None)],
  "edu": [("2025 – 2026", "Design Gráfico", "SAGA – School of Art, Game and Animation", None),
          ("2024 – 2026", "Motion Design", "Layer Lemonade", None),
          ("2017 – 2020", "Gestão Financeira", "Centro Universitário UNA", None)],
  "cta": "Vamos gravar algo juntos?",
  "email": "E-mail",
  "back": "Voltar ao início", "backDesign": "Voltar para Design Gráfico",
  "keep": "Continue explorando",
  "close": "Fechar", "prev": "Anterior", "next": "Próximo",
  "watch": "Assistir {}", "enlarge": "Ampliar {}",
  "footer": "© 2026 Victor H. Ferreira · Belo Horizonte, BR",
  "areas": {"edicao": "Edição de Vídeo", "motion": "Motion Design", "design": "Design Gráfico"},
  "intros": {"edicao": "Filmagem, montagem e ritmo para contar boas histórias, do set à finalização.",
             "motion": "Forma, tipografia e narrativa em movimento.",
             "design": "Identidades, direção de arte e peças gráficas com intenção."},
  "meethubKick": "MeetHub · captação e edição",
  "meethubText": "Vídeos que filmei e editei para a MeetHub, escola de negócios para empresários em Belo Horizonte, cuidando de cada projeto do set à finalização.",
  "notFound": "Página não encontrada", "notFoundText": "A página que você procura não existe ou foi movida.", "goHome": "Ir para o início",
  "metaDesc": "Victor H. Ferreira, videomaker, editor de vídeo e motion designer em Belo Horizonte. Editor da coluna semanal da Forbes Brasil.",
 },
 "en": {
  "lang": "en", "other": "PT", "otherLabel": "Ler em português",
  "skip": "Skip to content",
  "nav": {"videos": "Videos", "edicao": "Editing", "motion": "Motion", "design": "Design", "about": "About", "contact": "Contact"},
  "role": "Videographer · Editor · Motion designer",
  "forbesChip": "FORBES BRASIL", "weeklyEditor": "Weekly column editor",
  "lead": "I shoot, edit and animate videos for brands and events, from capture to final cut.",
  "viewVideos": "View videos", "talk": "Talk to me",
  "avail": "Available for freelance and projects",
  "videosFor": "Videos for",
  "forbesKick": "Forbes Brasil · since March 2026",
  "forbesTitle": "Stories of great Brazilian entrepreneurs",
  "forbesText": "Every week I edit the column hosted by Henrique Tarciano and published on Forbes Brasil's official Instagram.",
  "forbesLink": "See the column on Instagram",
  "forbesEp": "Episode {} of the Forbes Brasil column",
  "videosTitle": "Videos", "videosSub": "Filming, editing and motion: the main work.",
  "seeEdicao": "See editing", "seeMotion": "See motion",
  "reelTitle": "Reel 2026", "reelCap": "Editing and motion highlights",
  "new": "New",
  "designAlso": "I also do graphic design", "seeDesign": "See design",
  "personal": "Personal project", "beforeAfter": "Before and after the edit",
  "aboutTitle": "About me",
  "aboutAlt": "Victor filming at the edge of a stadium pitch, wearing headphones, with a Sony camera on a tripod",
  "about": "I started my career in finance and, in 2022, moved into creative work, returning to something that has been with me since childhood. Today I shoot, edit and animate videos, and I also do graphic design. My finance background stayed with me: I understand the client's business before thinking about aesthetics. The goal of every video is simple: to communicate clearly and make whoever is watching feel something.",
  "expTitle": "Experience", "eduTitle": "Education", "toolsTitle": "Tools",
  "exp": [("2025 – present", "MeetHub", "Videographer, Video Editor, Motion and Design", "Editor of Forbes Brasil's weekly Instagram column (since Mar 2026)"),
          ("2022 – present", "Freelancer", "Video Editor, Motion Designer and Graphic Designer", None),
          ("2019 – 2023", "Before creative work", "I worked in finance and administration", None)],
  "edu": [("2025 – 2026", "Graphic Design", "SAGA – School of Art, Game and Animation", None),
          ("2024 – 2026", "Motion Design", "Layer Lemonade", None),
          ("2017 – 2020", "Financial Management", "Centro Universitário UNA", None)],
  "cta": "Let's shoot something together.",
  "email": "Email",
  "back": "Back to home", "backDesign": "Back to Graphic Design",
  "keep": "Keep exploring",
  "close": "Close", "prev": "Previous", "next": "Next",
  "watch": "Watch {}", "enlarge": "Enlarge {}",
  "footer": "© 2026 Victor H. Ferreira · Belo Horizonte, BR",
  "areas": {"edicao": "Video Editing", "motion": "Motion Design", "design": "Graphic Design"},
  "intros": {"edicao": "Filming, editing and rhythm to tell good stories, from set to final cut.",
             "motion": "Form, typography and narrative in motion.",
             "design": "Identities, art direction and graphic pieces made with intent."},
  "meethubKick": "MeetHub · filming and editing",
  "meethubText": "Videos I filmed and edited for MeetHub, a business school for entrepreneurs in Belo Horizonte, handling each project from set to final cut.",
  "notFound": "Page not found", "notFoundText": "The page you are looking for does not exist or has been moved.", "goHome": "Go home",
  "metaDesc": "Victor H. Ferreira, videographer, video editor and motion designer in Belo Horizonte, Brazil. Editor of Forbes Brasil's weekly column.",
 },
}

# ---------------------------------------------------------------- vídeos
# src = vídeo completo; loop = prévia muda que roda sozinha no card
V = {
 "reel": {"src": "reel.mp4", "loop": "reel.mp4", "poster": "reel-poster.jpg", "audio": False,
          "pt": ("Reel 2026", "Trechos de edição e motion"), "en": ("Reel 2026", "Editing and motion highlights")},
 "optica": {"src": "optica-institucional.mp4", "loop": "optica-preview.mp4", "poster": "optica-institucional-poster.jpg", "audio": True, "new": True,
            "pt": ("Óptica Personnalité · Vídeo institucional", "Filmagem, edição e motion · 2026",
                   "Vídeo institucional da Óptica Personnalité, feito do início ao fim por mim: filmei, editei e animei. Mostra o atendimento, as armações e os produtos da loja, e fecha com a animação do logo."),
            "en": ("Óptica Personnalité · Brand film", "Filming, editing and motion · 2026",
                   "A brand film for Óptica Personnalité, made start to finish by me: I filmed, edited and animated it. It shows the service, the frames and the store's products, and closes with the logo animation.")},
 "gestao": {"src": "gestao-escala.mp4", "poster": "meethub-gestao-escala-poster.jpg", "audio": True,
            "pt": ("Gestão & Escala", "Captação e edição · MeetHub", "Vídeo sobre gestão e escala para empresários."),
            "en": ("Management & Scale", "Filming and editing · MeetHub", "A video about management and scale for entrepreneurs.")},
 "execucao": {"src": "execucao-tracao-ia.mp4", "poster": "execucao-frame.jpg", "audio": True,
              "pt": ("Execução & Tração com I.A.", "Captação e edição · MeetHub", "Vídeo sobre execução e tração com inteligência artificial."),
              "en": ("Execution & Traction with A.I.", "Filming and editing · MeetHub", "A video about execution and traction with artificial intelligence.")},
 "etia": {"src": "etia-oficial.mp4", "poster": "etia-oficial-poster.jpg", "audio": True,
          "pt": ("Vídeo oficial ETIA", "Edição · MeetHub", "Vídeo oficial do ETIA, edição de outubro de 2026."),
          "en": ("ETIA official video", "Editing · MeetHub", "The official video for ETIA, the October 2026 edition.")},
 "fazedores": {"src": "os-fazedores.mp4", "loop": "os-fazedores-loop.mp4", "poster": "os-fazedores-poster.jpg", "audio": True,
               "pt": ("Os Fazedores · Abertura de podcast", "Motion · MeetHub", "Vinheta de abertura do podcast Os Fazedores, da MeetHub."),
               "en": ("Os Fazedores · Podcast opening", "Motion · MeetHub", "Opening title sequence for MeetHub's podcast Os Fazedores.")},
 "videoaulas": {"src": "intro-videoaulas.mp4", "loop": "videoaulas-loop.mp4", "poster": "intro-videoaulas-poster.jpg", "audio": True,
                "pt": ("Videoaulas MeetHub · Abertura", "Motion · MeetHub", "Abertura animada das videoaulas da plataforma de cursos da MeetHub."),
                "en": ("MeetHub video lessons · Opening", "Motion · MeetHub", "Animated opening for the video lessons on MeetHub's course platform.")},
 "opticalogo": {"src": "optica-personnalite.mp4", "poster": "optica-personnalite-poster.jpg", "audio": False, "square": True,
                "pt": ("Óptica Personnalité · Animação de logo", "Motion · 2026", "Animação do logotipo: o símbolo dourado se monta, a linha se desenha e o nome aparece."),
                "en": ("Óptica Personnalité · Logo animation", "Motion · 2026", "Logo animation: the gold symbol builds, the line draws and the name appears.")},
}

# ---------------------------------------------------------------- design
D = [
 {"slug": "agro", "name": "Agro", "pos": "70% 40%", "personal": False, "n": 1,
  "video": "agro-antes-depois.mp4",
  "pt": ("Manipulação de imagem feita à mão, sem I.A.", "Composição e tratamento de imagem feitos 100% à mão no Photoshop, sem nenhuma ferramenta de inteligência artificial: recorte, união de fotos, luz, cor e atmosfera de pôr do sol no campo. No vídeo, o antes e depois da edição."),
  "en": ("Hand-made image manipulation, no A.I.", "Compositing and retouching done 100% by hand in Photoshop, with no artificial intelligence tools: masking, merging photos, light, color and a sunset atmosphere over the field. The video shows the before and after of the edit."),
  "alts": {"pt": ["Agricultor sorridente de chapéu de palha e camisa xadrez, diante de uma lavoura com tratores pulverizando ao pôr do sol"],
           "en": ["Smiling farmer in a straw hat and plaid shirt, in front of a crop field with tractors spraying at sunset"]}},
 {"slug": "teologaria", "name": "Teologaria", "pos": "50% 22%", "personal": False, "n": 6,
  "pt": ("Pôsteres que unem pintura clássica e tipografia.", "Série de pôsteres que coloca pinturas clássicas em diálogo com a tipografia. Sépia, preto e um fundo de filme arranhado dão unidade ao conjunto, enquanto cada peça parte de uma pergunta ou frase própria."),
  "en": ("Posters that bring together classical painting and typography.", "A series of posters that puts classical paintings in dialogue with typography. Sepia, black and a scratched-film background unify the set, while each piece starts from its own question or phrase."),
  "alts": {"pt": ["Agostinho de Hipona: “Nos fizeste para Ti...” com pintura de Santo Agostinho sobre fundo creme", "Acreditar em Deus é racional? Detalhe da Incredulidade de São Tomé em tons de sépia", "A páscoa tem sabor de sangue: Agnus Dei de Zurbarán sobre fundo escuro", "Meu ego, Ego meu: Narciso de Caravaggio em preto e dourado", "O verdadeiro presente: cena da Natividade em tons terrosos", "O que é felicidade? Colagem surrealista de figura com galhos no lugar da cabeça"],
           "en": ["Augustine of Hippo: “You have made us for Yourself...” with a painting of Saint Augustine on cream", "Is believing in God rational? Detail of the Incredulity of Saint Thomas in sepia", "Easter tastes of blood: Zurbarán's Agnus Dei on a dark background", "My ego: Caravaggio's Narcissus in black and gold", "The true gift: a Nativity scene in earthy tones", "What is happiness? A surreal collage of a figure with branches for a head"]}},
 {"slug": "igreja-batista-em-cristo", "file": "ibec", "name": "Igreja Batista em Cristo", "pos": None, "personal": False, "n": 6,
  "pt": ("Peças gráficas para cultos, conferências e datas especiais.", "Série de peças para a Igreja Batista em Cristo: acampamento de jovens, conferência de missões, cultos e datas especiais. Cada arte traduz o tema do evento com cor, tipografia e composição próprias."),
  "en": ("Graphic pieces for services, conferences and special dates.", "A series of pieces for Igreja Batista em Cristo: a youth camp, a missions conference, services and special dates. Each piece translates the event's theme through its own color, typography and composition."),
  "alts": {"pt": ["Solus Christus: pôster do acampamento de jovens e adolescentes em azul e laranja", "A Igreja e a Cidade: pôster da I Conferência de Missões em colagem de jornal", "Feliz Ano Novo: arte de fim de ano em tons dourados com estrelas", "Dia da Reforma Protestante: retrato de Lutero com tipografia gótica em amarelo e branco", "A Soberania Inabalável de Deus: arte de culto com galáxia ao fundo", "Culto de Santa Ceia: cálice, pão e uvas sobre fundo claro com tipografia vermelha"],
           "en": ["Solus Christus: youth camp poster in blue and orange", "The Church and the City: missions conference poster in newspaper collage", "Happy New Year: year-end piece in gold tones with stars", "Reformation Day: portrait of Luther with gothic type in yellow and white", "The Unshakable Sovereignty of God: service artwork with a galaxy background", "Communion Service: chalice, bread and grapes on a light background with red type"]}},
 {"slug": "adidas", "name": "Adidas", "pos": None, "personal": True, "n": 3,
  "pt": ("Peças gráficas para Campus, Gazelle e Superstar.", "Uma série de três peças gráficas com os modelos Campus, Gazelle e Superstar. Tipografia de impacto, composições e cores acompanham a identidade de cada tênis."),
  "en": ("Graphic pieces for Campus, Gazelle and Superstar.", "A series of three graphic pieces featuring the Campus, Gazelle and Superstar models. Bold typography, composition and color follow the identity of each sneaker."),
  "alts": {"pt": ["Adidas Campus: peça gráfica com tênis verde", "Adidas Gazelle: peça gráfica com tênis bege", "Adidas Superstar: peça gráfica com tênis branco"],
           "en": ["Adidas Campus: graphic piece with a green sneaker", "Adidas Gazelle: graphic piece with a beige sneaker", "Adidas Superstar: graphic piece with a white sneaker"]}},
 {"slug": "daredevil", "name": "Daredevil", "pos": None, "personal": True, "n": 3,
  "pt": ("Pôsteres da série Daredevil: Born Again.", "Uma série de três pôsteres para Daredevil: Born Again. Vermelho e preto em alto contraste, textura de grão e tipografia condensada constroem a atmosfera sombria da série."),
  "en": ("Posters for the series Daredevil: Born Again.", "A series of three posters for Daredevil: Born Again. High-contrast red and black, grain texture and condensed typography build the dark atmosphere of the series."),
  "alts": {"pt": ["Daredevil: Born Again, capacete submerso em líquido vermelho", "Daredevil: Born Again, Wilson Fisk diante do skyline de Nova York", "Daredevil: Born Again, herói em silhueta sobre o skyline de Nova York"],
           "en": ["Daredevil: Born Again, helmet submerged in red liquid", "Daredevil: Born Again, Wilson Fisk in front of the New York skyline", "Daredevil: Born Again, hero in silhouette over the New York skyline"]}},
]

TOOLS = [("Photoshop", "Ps", "#001E36", "#31A8FF"), ("Illustrator", "Ai", "#330000", "#FF9A00"),
         ("Premiere Pro", "Pr", "#00005B", "#9999FF"), ("After Effects", "Ae", "#00005B", "#9999FF")]

ICON = {
 "ig": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3Z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3Z"/></svg>',
 "left": '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 12H5m6-6-6 6 6 6"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M7 17 17 7M8 7h9v9"/></svg>',
}

# ---------------------------------------------------------------- páginas
PAGES = {"home": "", "edicao": "edicao/", "motion": "motion-design/", "design": "design-grafico/"}


class Page:
    def __init__(self, lang, path):
        self.lang, self.path, self.t = lang, path, T[lang]
        full = ("en/" if lang == "en" else "") + path
        self.full = full
        self.r = "../" * full.count("/")  # caminho relativo até a raiz do site

    def link(self, path, lang=None):
        lang = lang or self.lang
        target = ("en/" if lang == "en" else "") + path
        if PREVIEW:
            target += "index.html"
        elif target == "":
            target = "./"
        return self.r + target if target != "./" else (self.r or "./")

    def a(self, name):
        return f"{self.r}assets/{name}"


def img(p, name, alt, cls="", pos=None, sizes=None, lazy=True):
    style = f' style="object-position:{pos}"' if pos else ""
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img src="{p.a("img/" + name)}" alt="{e(alt)}"{(" class=" + chr(34) + cls + chr(34)) if cls else ""}{style}{load}>'


def video_tile(p, key, big=False):
    v, t = V[key], V[key][p.lang]
    title, cap = t[0], t[1]
    media = (f'<video data-loop muted loop playsinline preload="none" poster="{p.a("img/" + v["poster"])}" aria-hidden="true">'
             f'<source src="{p.a("video/" + v["loop"])}" type="video/mp4"></video>') if v.get("loop") else img(p, v["poster"], "")
    tag = f'<span class="tag new">{e(p.t["new"])}</span>' if v.get("new") else ""
    return (f'<button class="tile{" big" if big else ""}" type="button" data-video="{p.a("video/" + v["src"])}" '
            f'data-poster="{p.a("img/" + v["poster"])}" data-title="{e(title)}" aria-label="{e(p.t["watch"].format(title))}">'
            f'{media}{tag}<span class="play" aria-hidden="true"></span>'
            f'<span class="cap">{e(title.split(" · ")[0])}<small>{e(cap)}</small></span></button>')


def work(p, key, wide=False):
    v, t = V[key], V[key][p.lang]
    cls = "player square" if v.get("square") else "player"
    return (f'<article class="work{" wide" if wide else ""} rv"><div class="{cls}">'
            f'<video controls playsinline preload="none" poster="{p.a("img/" + v["poster"])}" aria-label="{e(t[0])}">'
            f'<source src="{p.a("video/" + v["src"])}" type="video/mp4"></video></div>'
            f'<h3>{e(t[0])}</h3><p class="meta">{e(t[1])}</p><p>{e(t[2])}</p></article>')


def header(p, current=None):
    t = p.t
    navs = [("edicao", t["nav"]["edicao"], "opt"), ("motion", t["nav"]["motion"], "opt"), ("design", t["nav"]["design"], "opt")]
    items = "".join(
        f'<a class="{c}" href="{p.link(PAGES[k])}"{" aria-current=" + chr(34) + "page" + chr(34) if current == k else ""}>{e(lbl)}</a>'
        for k, lbl, c in navs)
    contact = f'<a href="#contato">{e(t["nav"]["contact"])}</a>'
    other = "en" if p.lang == "pt" else "pt"
    return (f'<a class="skip" href="#conteudo">{e(t["skip"])}</a>'
            f'<header class="top"><div class="wrap">'
            f'<a class="brand" href="{p.link("")}" aria-label="Victor H. Ferreira, início"><img src="{p.a("img/logo.png")}" alt="victoor studio" width="84" height="58"></a>'
            f'<nav aria-label="Principal">{items}{contact}'
            f'<a class="lang" href="{p.link(p.path, other)}" hreflang="{T[other]["lang"]}" lang="{T[other]["lang"]}" data-lang="{other}" aria-label="{e(t["otherLabel"])}">{ICON["globe"]}<span class="full">{"English" if other == "en" else "Português"}</span><span class="short">{t["other"]}</span></a>'
            f'</nav></div></header>')


def contact(p):
    t = p.t
    return (f'<section class="contact" id="contato" aria-labelledby="cta-t"><div class="wrap rv">'
            f'<h2 id="cta-t">{e(t["cta"])}</h2><p class="avail">{e(t["avail"])}</p>'
            f'<div class="links"><a href="{WHATSAPP[p.lang]}" target="_blank" rel="noopener">{ICON["wa"]}WhatsApp</a>'
            f'<a href="{EMAIL[p.lang]}">{ICON["mail"]}{e(t["email"])}</a>'
            f'<a href="{INSTAGRAM}" target="_blank" rel="noopener">{ICON["ig"]}@victtorstudio_</a></div></div></section>')


def footer(p):
    return f'<footer class="foot"><div class="wrap"><span>{e(p.t["footer"])}</span><span>Videomaker · Editor · Motion</span></div></footer>'


def dialogs(p):
    t = p.t
    return (f'<dialog id="vd" aria-label="Vídeo"><div class="box"><button class="x" type="button" data-close aria-label="{e(t["close"])}">×</button>'
            f'<video controls playsinline></video><p class="ttl"></p></div></dialog>'
            f'<dialog id="lb" aria-label="Galeria"><div class="box"><button class="x" type="button" data-close aria-label="{e(t["close"])}">×</button>'
            f'<button class="nav-btn prev" type="button" aria-label="{e(t["prev"])}">‹</button><img alt="">'
            f'<button class="nav-btn next" type="button" aria-label="{e(t["next"])}">›</button></div></dialog>')


def areas(p, current):
    t = p.t
    links = "".join(f'<a href="{p.link(PAGES[k])}">{e(t["areas"][k])}{ICON["arrow"]}</a>' for k in ("edicao", "motion", "design") if k != current)
    return f'<nav class="areas" aria-label="{e(t["keep"])}"><div class="wrap"><p class="kick">{e(t["keep"])}</p>{links}</div></nav>'


def forbes(p):
    t = p.t
    eps = "".join(
        f'<div class="ep"><iframe src="https://www.instagram.com/p/{pid}/embed/" title="{e(t["forbesEp"].format(i + 1))}" loading="lazy" allowtransparency="true"></iframe></div>'
        for i, pid in enumerate(FORBES_POSTS))
    return (f'<section class="forbes sec" aria-labelledby="forbes-t"><div class="wrap">'
            f'<div class="intro rv"><div><p class="kick">{e(t["forbesKick"])}</p><h2 id="forbes-t">{e(t["forbesTitle"])}</h2></div>'
            f'<p>{e(t["forbesText"])}</p></div><div class="eps rv">{eps}</div>'
            f'<a class="more" href="{FORBES_IG}" target="_blank" rel="noopener">{e(t["forbesLink"])} {ICON["arrow"]}</a></div></section>')


def doc(p, title, body, desc=None, current=None):
    t = p.t
    desc = desc or t["metaDesc"]
    alt_pt = Page("pt", p.path).full
    alt_en = Page("en", p.path).full
    og = ""
    if SITE_URL:
        og = (f'<link rel="canonical" href="{SITE_URL}/{p.full}"><meta property="og:url" content="{SITE_URL}/{p.full}">'
              f'<meta property="og:image" content="{SITE_URL}/assets/img/og.jpg">'
              f'<link rel="alternate" hreflang="pt-BR" href="{SITE_URL}/{alt_pt}"><link rel="alternate" hreflang="en" href="{SITE_URL}/{alt_en}">')
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0a0a0a">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta name="twitter:card" content="summary_large_image">
{og}
<link rel="icon" href="{p.a("img/favicon.png")}" type="image/png">
<link rel="preload" href="{p.a("fonts/unbounded.woff2")}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p.a("fonts/dmsans.woff2")}" as="font" type="font/woff2" crossorigin>
<style>
@font-face{{font-family:"Unbounded";src:url("{p.a("fonts/unbounded.woff2")}") format("woff2");font-weight:200 900;font-display:swap}}
@font-face{{font-family:"DM Sans";src:url("{p.a("fonts/dmsans.woff2")}") format("woff2");font-weight:100 1000;font-display:swap}}
</style>
<link rel="stylesheet" href="{p.r}css/site.css">
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
{header(p, current)}
<main id="conteudo">
{body}
</main>
{footer(p)}
{dialogs(p)}
<script src="{p.r}js/site.js" defer></script>
<script data-goatcounter="https://victtorstudio.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
'''


def home(lang):
    p = Page(lang, "")
    t = p.t
    vids = "".join([video_tile(p, "optica", big=True), video_tile(p, "gestao"), video_tile(p, "execucao"),
                    video_tile(p, "fazedores"), video_tile(p, "etia"), video_tile(p, "videoaulas")])
    design = "".join(
        f'<a class="tile" href="{p.link("design-grafico/" + d["slug"] + "/")}">'
        f'{img(p, (d.get("file") or d["slug"]) + "-01-sm.jpg", "", pos=d["pos"])}'
        + (f'<span class="tag">{e(t["personal"])}</span>' if d["personal"] else "")
        + (f'<span class="tag new">{e(d["badge"][lang])}</span>' if d.get("badge") else "")
        + f'<span class="cap">{e(d["name"])}</span></a>' for d in D)
    li = lambda rows: "".join(
        f'<li><span class="yr">{e(y)}</span><span><strong>{e(o)}</strong> · {e(r)}{"<small>" + e(n) + "</small>" if n else ""}</span></li>'
        for y, o, r, n in rows)
    tools = "".join(f'<div class="tool"><span style="background:{bg};color:{fg};border-color:{fg}">{s}</span>{e(n)}</div>' for n, s, bg, fg in TOOLS)
    body = f'''
<section class="hero-reel">
  <video data-loop muted loop playsinline autoplay preload="auto" poster="{p.a("img/reel-poster.jpg")}" aria-hidden="true"><source src="{p.a("video/reel.mp4")}" type="video/mp4"></video>
  <div class="wrap txt">
    <h1>Victor H. Ferreira</h1>
    <p class="role">{e(t["role"])}</p>
    <p class="cred"><b>{t["forbesChip"]}</b>{e(t["weeklyEditor"])}</p>
    <p class="lead">{e(t["lead"])}</p>
    <div class="ctas"><a class="btn solid" href="#videos">{e(t["viewVideos"])}</a><a class="btn" href="#contato">{e(t["talk"])}</a></div>
    <p class="avail">{e(t["avail"])}</p>
  </div>
</section>
<div class="clients"><div class="wrap"><em>{e(t["videosFor"])}</em><span>Forbes Brasil</span><span>MeetHub</span><span>Óptica Personnalité</span></div></div>
{forbes(p)}
<section class="sec" id="videos" aria-labelledby="videos-t"><div class="wrap">
  <div class="head rv"><div><h2 id="videos-t">{e(t["videosTitle"])}</h2><p>{e(t["videosSub"])}</p></div>
  <p><a class="more" href="{p.link(PAGES["edicao"])}">{e(t["seeEdicao"])} {ICON["arrow"]}</a> &nbsp; <a class="more" href="{p.link(PAGES["motion"])}">{e(t["seeMotion"])} {ICON["arrow"]}</a></p></div>
  <div class="vgrid rv">{vids}</div>
</div></section>
<section class="design" aria-labelledby="design-t"><div class="wrap">
  <div class="head rv"><h2 id="design-t">{e(t["designAlso"])}</h2><a class="more" href="{p.link(PAGES["design"])}">{e(t["seeDesign"])} {ICON["arrow"]}</a></div>
  <div class="carousel rv"><button class="car-btn prev" type="button" aria-label="{e(t["prev"])}">‹</button><div class="dgrid" tabindex="0" aria-label="{e(t["designAlso"])}">{design}</div><button class="car-btn next" type="button" aria-label="{e(t["next"])}">›</button></div>
</div></section>
<section class="about sec" id="sobre" aria-labelledby="about-t"><div class="wrap">
  <div class="cols">
    <div class="photo rv">{img(p, "victor-filmando.jpg", t["aboutAlt"], cls="mono")}</div>
    <div>
      <h2 id="about-t" class="rv">{e(t["aboutTitle"])}</h2>
      <p class="story rv">{e(t["about"])}</p>
      <div class="lists rv"><div><h3>{e(t["expTitle"])}</h3><ul>{li(t["exp"])}</ul></div><div><h3>{e(t["eduTitle"])}</h3><ul>{li(t["edu"])}</ul></div></div>
      <div class="rv"><h3 class="kick" style="margin-top:48px">{e(t["toolsTitle"])}</h3><div class="tools" style="margin-top:16px">{tools}</div></div>
    </div>
  </div>
</div></section>
{contact(p)}'''
    title = "Victor H. Ferreira · Videomaker, Editor & Motion Designer"
    return p, doc(p, title, body)


def area_page(lang, key, inner, chips):
    p = Page(lang, PAGES[key])
    t = p.t
    chip_html = "".join(f"<span>{e(c)}</span>" for c in chips)
    body = (f'<section class="page-head"><div class="wrap">'
            f'<a class="back" href="{p.link("")}">{ICON["left"]}{e(t["back"])}</a>'
            f'<h1>{e(t["areas"][key])}</h1><p>{e(t["intros"][key])}</p><div class="chips">{chip_html}</div></div></section>'
            f'{inner(p)}{contact(p)}{areas(p, key)}')
    return p, doc(p, f'{t["areas"][key]} · Victor H. Ferreira', body, desc=t["intros"][key], current=key)


def edicao_inner(p):
    t = p.t
    return (f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="works">{work(p, "optica", wide=True)}</div></div></section>'
            f'{forbes(p)}'
            f'<section class="sec" aria-labelledby="mh-t"><div class="wrap">'
            f'<div class="head rv"><div><p class="kick">{e(t["meethubKick"])}</p><h2 id="mh-t">MeetHub</h2><p>{e(t["meethubText"])}</p></div></div>'
            f'<div class="works">{work(p, "gestao")}{work(p, "execucao")}{work(p, "etia", wide=True)}</div></div></section>')


def motion_inner(p):
    return (f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="works">'
            f'{work(p, "opticalogo", wide=True)}{work(p, "fazedores")}{work(p, "videoaulas")}</div></div></section>')


def design_inner(p):
    t = p.t
    cards = "".join(
        f'<a class="card rv" href="{p.link("design-grafico/" + d["slug"] + "/")}"><div class="tile">'
        f'{img(p, (d.get("file") or d["slug"]) + "-01-sm.jpg", "", pos=d["pos"])}</div>'
        f'<h2>{e(d["name"])}</h2><p>{e(d[p.lang][0])}</p>'
        + (f'<p class="tagline">{e(t["personal"])}</p>' if d["personal"] else "")
        + (f'<p class="tagline">{e(d["badge"][p.lang])}</p>' if d.get("badge") else "") + '</a>' for d in D)
    return f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="cards">{cards}</div></div></section>'


def company(lang, d):
    p = Page(lang, "design-grafico/" + d["slug"] + "/")
    t = p.t
    f = d.get("file") or d["slug"]
    gal = "".join(
        f'<button type="button" data-img="{p.a("img/" + f + "-%02d.jpg" % (i + 1))}" data-alt="{e(alt)}" aria-label="{e(t["enlarge"].format(alt))}">'
        f'{img(p, f + "-%02d-sm.jpg" % (i + 1), alt)}</button>' for i, alt in enumerate(d["alts"][lang]))
    body = (f'<section class="page-head"><div class="wrap">'
            f'<a class="back" href="{p.link(PAGES["design"])}">{ICON["left"]}{e(t["backDesign"])}</a>'
            f'<h1>{e(d["name"])}</h1><p>{e(d[lang][1])}</p>'
            + (f'<div class="chips"><span>{e(t["personal"])}</span></div>' if d["personal"] else "")
            + (f'<div class="chips"><span class="gold">{e(d["badge"][lang])}</span></div>' if d.get("badge") else "")
            + '</div></section><section class="sec" style="padding-top:0"><div class="wrap">'
            + f'<div class="gallery{" one" if len(d["alts"][lang]) == 1 else ""} rv">{gal}</div>'
            + (f'<figure class="ba rv"><div class="player"><video data-loop muted loop playsinline controls preload="metadata" poster="{p.a("img/" + f + "-01.jpg")}" aria-label="{e(t["beforeAfter"])}"><source src="{p.a("video/" + d["video"])}" type="video/mp4"></video></div><figcaption>{e(t["beforeAfter"])}</figcaption></figure>' if d.get("video") else "")
            + '</div></section>'
            f'{contact(p)}{areas(p, "design")}')
    return p, doc(p, f'{d["name"]} · Design Gráfico · Victor H. Ferreira', body, desc=d[lang][0], current="design")


def not_found():
    p = Page("pt", "")
    t = p.t
    body = (f'<section class="page-head" style="min-height:60vh"><div class="wrap"><h1>404</h1>'
            f'<p>{e(t["notFound"])}. {e(t["notFoundText"])}</p><div class="ctas"><a class="btn solid" id="home" href="/">{e(t["goHome"])}</a>'
            f'<script>if(location.hostname.endsWith("github.io"))document.getElementById("home").href="/"+location.pathname.split("/")[1]+"/"</script></div></div></section>')
    return doc(p, f'{t["notFound"]} · Victor H. Ferreira', body)


def write(rel, content):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)


def main():
    if PREVIEW:
        if os.path.isdir(OUT):
            shutil.rmtree(OUT)
        os.makedirs(OUT)
        for src in ("assets", "css", "js"):
            shutil.copytree(os.path.join(ROOT, src), os.path.join(OUT, src))
    else:  # apaga só as páginas geradas antes, nunca a pasta do projeto
        for name in GENERATED:
            path = os.path.join(ROOT, name)
            if os.path.isdir(path):
                shutil.rmtree(path)
            elif os.path.exists(path):
                os.remove(path)
    pages = []
    for lang in ("pt", "en"):
        pages.append(home(lang))
        pages.append(area_page(lang, "edicao", edicao_inner, ["Captação", "Premiere Pro", "After Effects"] if lang == "pt" else ["Filming", "Premiere Pro", "After Effects"]))
        pages.append(area_page(lang, "motion", motion_inner, ["After Effects", "Illustrator"]))
        pages.append(area_page(lang, "design", design_inner, ["Photoshop", "Illustrator"]))
        for d in D:
            pages.append(company(lang, d))
    for p, content in pages:
        write(p.full + "index.html", content)
    write("404.html", not_found())
    write(".nojekyll", "")
    print(f"{len(pages) + 1} páginas geradas em {OUT}" + (" (prévia)" if PREVIEW else ""))


if __name__ == "__main__":
    main()
