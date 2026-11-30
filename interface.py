# [ IA ]
"""Interface gráfica (tkinter) do Analisador de Redações.

Usa as mesmas listas e funções de funcoes.py, então o que é cadastrado
no terminal aparece aqui e vice-versa.

Para abrir direto:  python interface.py
Ou pelo menu do terminal (main.py), opção 5.
"""

import sys
import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkfont

import funcoes as f

# ---------- Paleta: branco (principal) e azul (secundária) ----------
BRANCO = "#FFFFFF"
AZUL = "#1565C0"
AZUL_ESCURO = "#0D47A1"
AZUL_CLARO = "#E3F2FD"
AZUL_LINHA = "#F5FAFF"
AZUL_SUAVE = "#BBDEFB"
SUPERFICIE = "#F5F8FC"  # fundo da barra lateral
CINZA_TEXTO = "#37474F"
CINZA_SUAVE = "#78909C"  # textos de apoio
CINZA_BORDA = "#DCE3EA"
VERMELHO = "#C62828"  # só para mensagens de erro

MAC = sys.platform == "darwin"
TECLA = "Command" if MAC else "Control"
TECLA_NOME = "⌘" if MAC else "Ctrl"

# Páginas do menu: (chave, texto do menu)
PAGINAS = [
    ("redacao", "Redação"),
    ("estatisticas", "Estatísticas"),
    ("comparacao", "Comparação"),
    ("nova", "+  Nova redação"),
]

# Colunas da tabela de comparação: (chave, cabeçalho, alinhamento)
COLUNAS = [
    ("nome", "Redação", "w"),
    ("palavras", "Palavras", "center"),
    ("frases", "Frases", "center"),
    ("media", "Palavras por frase", "center"),
    ("caracteres", "Caracteres", "center"),
    ("sem_espaco", "Caracteres sem espaço", "center"),
]


def _escolher_familia(raiz):
    """Usa a fonte do sistema: Segoe UI no Windows, Helvetica Neue no Mac."""
    disponiveis = set(tkfont.families(raiz))
    for familia in ("Segoe UI", "SF Pro Text", "Helvetica Neue", "Ubuntu", "Arial"):
        if familia in disponiveis:
            return familia
    return "TkDefaultFont"


class InterfaceRedacoes:
    def __init__(self, raiz):
        self.raiz = raiz
        self.indice_atual = None
        self.pagina_atual = None
        self.ordem = (None, False)  # (coluna, decrescente) da tabela
        self._id_aviso = None

        raiz.title("Analisador de Redações")
        raiz.geometry("1180x740")
        raiz.minsize(1000, 640)
        raiz.configure(bg=BRANCO)

        self.familia = _escolher_familia(raiz)
        self._configurar_estilos()

        self._criar_cabecalho()
        self._criar_rodape()

        corpo = tk.Frame(raiz, bg=BRANCO)
        corpo.pack(fill="both", expand=True)
        corpo.columnconfigure(1, weight=1)
        corpo.rowconfigure(0, weight=1)

        self._criar_barra_lateral(corpo)

        self.area = tk.Frame(corpo, bg=BRANCO)
        self.area.grid(row=0, column=1, sticky="nsew")
        self.area.rowconfigure(0, weight=1)
        self.area.columnconfigure(0, weight=1)

        self.paginas = {}
        for chave, _ in PAGINAS:
            pagina = tk.Frame(self.area, bg=BRANCO, padx=32, pady=24)
            pagina.grid(row=0, column=0, sticky="nsew")
            self.paginas[chave] = pagina

        self._montar_pagina_redacao()
        self._montar_pagina_estatisticas()
        self._montar_pagina_comparacao()
        self._montar_pagina_nova()

        # Atalhos: Ctrl/⌘ + 1..4 trocam de página
        for numero, (chave, _) in enumerate(PAGINAS, start=1):
            raiz.bind_all(
                f"<{TECLA}-Key-{numero}>", lambda _e, c=chave: self.mostrar_pagina(c)
            )

        self.atualizar_tudo()
        self.mostrar_pagina("redacao" if f.nomes_das_redacoes else "nova")

    # ------------------------------------------------------------------
    # Fontes e estilos
    # ------------------------------------------------------------------
    def fonte(self, tamanho, peso="normal"):
        return (self.familia, tamanho, peso)

    def _configurar_estilos(self):
        self.fonte_tabela = tkfont.Font(family=self.familia, size=11)
        self.fonte_cabecalho = tkfont.Font(family=self.familia, size=11, weight="bold")

        e = ttk.Style(self.raiz)
        e.theme_use("clam")

        e.configure("TFrame", background=BRANCO)

        # Tabela de comparação
        e.configure(
            "Tabela.Treeview",
            background=BRANCO,
            fieldbackground=BRANCO,
            foreground=CINZA_TEXTO,
            rowheight=36,
            font=self.fonte_tabela,
            borderwidth=0,
        )
        e.layout("Tabela.Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
        e.configure(
            "Tabela.Treeview.Heading",
            background=AZUL,
            foreground=BRANCO,
            font=self.fonte_cabecalho,
            relief="flat",
            padding=(10, 10),
            borderwidth=0,
        )
        e.map(
            "Tabela.Treeview.Heading",
            background=[("active", AZUL_ESCURO)],
            relief=[("active", "flat")],
        )
        e.map(
            "Tabela.Treeview",
            background=[("selected", AZUL_CLARO)],
            foreground=[("selected", AZUL_ESCURO)],
        )

        # Lista de redações da barra lateral
        e.configure(
            "Lista.Treeview",
            background=SUPERFICIE,
            fieldbackground=SUPERFICIE,
            foreground=CINZA_TEXTO,
            rowheight=34,
            font=self.fonte(11),
            borderwidth=0,
            indent=0,
        )
        e.layout("Lista.Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
        e.map(
            "Lista.Treeview",
            background=[("selected", AZUL_CLARO)],
            foreground=[("selected", AZUL_ESCURO)],
        )

        # Botões
        e.configure(
            "Primario.TButton",
            background=AZUL,
            foreground=BRANCO,
            font=self.fonte(11, "bold"),
            padding=(18, 10),
            borderwidth=0,
            focuscolor=AZUL_SUAVE,
        )
        e.map(
            "Primario.TButton",
            background=[("active", AZUL_ESCURO), ("disabled", AZUL_SUAVE)],
        )
        e.configure(
            "Secundario.TButton",
            background=BRANCO,
            foreground=AZUL,
            font=self.fonte(11, "bold"),
            padding=(18, 10),
            bordercolor=AZUL_SUAVE,
            lightcolor=BRANCO,
            darkcolor=BRANCO,
            focuscolor=AZUL_SUAVE,
        )
        e.map(
            "Secundario.TButton",
            background=[("active", AZUL_CLARO)],
            foreground=[("disabled", CINZA_SUAVE)],
        )

        # Campo de texto (título da nova redação)
        e.configure(
            "Campo.TEntry",
            fieldbackground=BRANCO,
            foreground=CINZA_TEXTO,
            bordercolor=CINZA_BORDA,
            lightcolor=CINZA_BORDA,
            darkcolor=CINZA_BORDA,
            insertcolor=AZUL_ESCURO,
            padding=(10, 8),
        )
        e.map(
            "Campo.TEntry",
            bordercolor=[("focus", AZUL)],
            lightcolor=[("focus", AZUL)],
            darkcolor=[("focus", AZUL)],
        )

        # Barras de rolagem discretas
        for orientacao in ("Vertical", "Horizontal"):
            e.configure(
                f"Fina.{orientacao}.TScrollbar",
                background=CINZA_BORDA,
                troughcolor=BRANCO,
                bordercolor=BRANCO,
                lightcolor=CINZA_BORDA,
                darkcolor=CINZA_BORDA,
                arrowcolor=CINZA_SUAVE,
                gripcount=0,
            )
            e.map(
                f"Fina.{orientacao}.TScrollbar",
                background=[("active", AZUL_SUAVE)],
            )

    # ------------------------------------------------------------------
    # Estrutura fixa: cabeçalho, rodapé e barra lateral
    # ------------------------------------------------------------------
    def _criar_cabecalho(self):
        cab = tk.Frame(self.raiz, bg=AZUL, height=64)
        cab.pack(fill="x")
        cab.pack_propagate(False)
        tk.Label(
            cab,
            text="Analisador de Redações",
            bg=AZUL,
            fg=BRANCO,
            font=self.fonte(18, "bold"),
        ).pack(side="left", padx=(24, 14))
        tk.Label(
            cab,
            text="Estatísticas e comparação de textos",
            bg=AZUL,
            fg=AZUL_SUAVE,
            font=self.fonte(11),
        ).pack(side="left", pady=(4, 0))

    def _criar_rodape(self):
        rodape = tk.Frame(
            self.raiz, bg=BRANCO, highlightthickness=1, highlightbackground=CINZA_BORDA
        )
        rodape.pack(side="bottom", fill="x")
        self.lbl_status = tk.Label(
            rodape,
            text="",
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(10),
            anchor="w",
            padx=16,
            pady=6,
        )
        self.lbl_status.pack(side="left", fill="x", expand=True)
        tk.Label(
            rodape,
            text=f"{TECLA_NOME}+1 a {TECLA_NOME}+4 trocam de tela",
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(10),
            padx=16,
        ).pack(side="right")

    def _criar_barra_lateral(self, pai):
        lateral = tk.Frame(
            pai,
            bg=SUPERFICIE,
            width=270,
            highlightthickness=1,
            highlightbackground=CINZA_BORDA,
        )
        lateral.grid(row=0, column=0, sticky="ns")
        lateral.pack_propagate(False)

        # Menu: todos os itens têm o MESMO tamanho; o item ativo só muda de cor.
        menu = tk.Frame(lateral, bg=SUPERFICIE, padx=12, pady=16)
        menu.pack(fill="x")
        self.itens_menu = {}
        for chave, texto in PAGINAS:
            self.itens_menu[chave] = self._criar_item_menu(menu, chave, texto)

        tk.Frame(lateral, bg=CINZA_BORDA, height=1).pack(fill="x", padx=12)

        # Lista de redações cadastradas
        topo_lista = tk.Frame(lateral, bg=SUPERFICIE, padx=24)
        topo_lista.pack(fill="x", pady=(16, 6))
        tk.Label(
            topo_lista,
            text="Redações",
            bg=SUPERFICIE,
            fg=CINZA_TEXTO,
            font=self.fonte(12, "bold"),
        ).pack(side="left")
        self.lbl_qtd_lista = tk.Label(
            topo_lista,
            text="0",
            bg=AZUL_CLARO,
            fg=AZUL_ESCURO,
            font=self.fonte(10, "bold"),
            padx=8,
        )
        self.lbl_qtd_lista.pack(side="left", padx=8)

        rodape_lista = tk.Frame(lateral, bg=SUPERFICIE, padx=12, pady=12)
        rodape_lista.pack(side="bottom", fill="x")
        self.btn_remover = ttk.Button(
            rodape_lista,
            text="Remover redação selecionada",
            style="Secundario.TButton",
            command=self.remover_selecionada,
        )
        self.btn_remover.pack(fill="x")

        quadro = tk.Frame(lateral, bg=SUPERFICIE, padx=12)
        quadro.pack(fill="both", expand=True)
        barra = ttk.Scrollbar(
            quadro, orient="vertical", style="Fina.Vertical.TScrollbar"
        )
        self.lista = ttk.Treeview(
            quadro,
            show="tree",
            selectmode="browse",
            style="Lista.Treeview",
            yscrollcommand=barra.set,
        )
        barra.config(command=self.lista.yview)
        barra.pack(side="right", fill="y")
        self.lista.pack(side="left", fill="both", expand=True)
        self.lista.bind("<<TreeviewSelect>>", self._ao_selecionar)

        self.lbl_lista_vazia = tk.Label(
            quadro,
            text="Nenhuma redação ainda.\nUse “Nova redação” para\ncadastrar a primeira.",
            bg=SUPERFICIE,
            fg=CINZA_SUAVE,
            font=self.fonte(10),
            justify="left",
        )

    def _criar_item_menu(self, pai, chave, texto):
        item = tk.Frame(
            pai,
            bg=SUPERFICIE,
            height=44,
            takefocus=1,
            highlightthickness=2,
            highlightbackground=SUPERFICIE,
            highlightcolor=AZUL_SUAVE,
            cursor="hand2",
        )
        item.pack(fill="x", pady=2)
        item.pack_propagate(False)
        rotulo = tk.Label(
            item,
            text=texto,
            bg=SUPERFICIE,
            fg=CINZA_TEXTO,
            font=self.fonte(12, "bold"),
            anchor="w",
            padx=14,
            cursor="hand2",
        )
        rotulo.pack(fill="both", expand=True)

        def clicar(_evento=None):
            self.mostrar_pagina(chave)

        def entrar(_evento=None):
            if self.pagina_atual != chave:
                self._pintar_item(item, rotulo, AZUL_CLARO, AZUL_ESCURO)

        def sair(_evento=None):
            if self.pagina_atual != chave:
                self._pintar_item(item, rotulo, SUPERFICIE, CINZA_TEXTO)

        for widget in (item, rotulo):
            widget.bind("<Button-1>", clicar)
            widget.bind("<Enter>", entrar)
            widget.bind("<Leave>", sair)
        item.bind("<Return>", clicar)
        item.bind("<space>", clicar)
        return item, rotulo

    @staticmethod
    def _pintar_item(item, rotulo, fundo, texto):
        item.config(bg=fundo, highlightbackground=fundo)
        rotulo.config(bg=fundo, fg=texto)

    def mostrar_pagina(self, chave):
        self.pagina_atual = chave
        self.paginas[chave].tkraise()
        for nome, (item, rotulo) in self.itens_menu.items():
            if nome == chave:
                self._pintar_item(item, rotulo, AZUL, BRANCO)
            else:
                self._pintar_item(item, rotulo, SUPERFICIE, CINZA_TEXTO)
        if chave == "nova":
            self.entrada_titulo.focus_set()

    # ------------------------------------------------------------------
    # Peças reutilizáveis
    # ------------------------------------------------------------------
    def _titulo_pagina(self, pai, texto=""):
        lbl = tk.Label(
            pai,
            text=texto,
            bg=BRANCO,
            fg=AZUL,
            font=self.fonte(22, "bold"),
            anchor="w",
        )
        lbl.pack(fill="x")
        return lbl

    def _subtitulo(self, pai, texto):
        lbl = tk.Label(
            pai,
            text=texto,
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(11),
            anchor="w",
            justify="left",
        )
        lbl.pack(fill="x", pady=(2, 0))
        return lbl

    def _cartao(self, pai, titulo):
        cartao = tk.Frame(
            pai,
            bg=BRANCO,
            highlightthickness=1,
            highlightbackground=CINZA_BORDA,
            padx=20,
            pady=16,
        )
        tk.Label(
            cartao,
            text=titulo,
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(11, "bold"),
            anchor="w",
        ).pack(fill="x", pady=(0, 8))
        return cartao

    def _estado_vazio(self, pai, mensagem):
        """Mensagem + botão que leva para o cadastro."""
        quadro = tk.Frame(pai, bg=BRANCO)
        tk.Label(
            quadro,
            text=mensagem,
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(13),
        ).pack(pady=(0, 14))
        ttk.Button(
            quadro,
            text="Cadastrar redação",
            style="Primario.TButton",
            command=lambda: self.mostrar_pagina("nova"),
        ).pack()
        return quadro

    # ------------------------------------------------------------------
    # Página 1: Redação (resumo + texto completo)
    # ------------------------------------------------------------------
    def _montar_pagina_redacao(self):
        p = self.paginas["redacao"]
        self.lbl_titulo = self._titulo_pagina(p)

        self.conteudo_redacao = tk.Frame(p, bg=BRANCO)
        self.conteudo_redacao.pack(fill="both", expand=True)

        # Faixa de métricas: números grandes, legendas pequenas
        faixa = tk.Frame(
            self.conteudo_redacao,
            bg=AZUL_CLARO,
            padx=8,
            pady=14,
        )
        faixa.pack(fill="x", pady=(16, 20))
        self.valores = {}
        itens = [
            ("palavras", "palavras"),
            ("frases", "frases"),
            ("media", "palavras por frase"),
            ("caracteres", "caracteres"),
            ("sem_espaco", "sem espaços"),
        ]
        for i, (chave, legenda) in enumerate(itens):
            faixa.columnconfigure(i, weight=1, uniform="metrica")
            bloco = tk.Frame(faixa, bg=AZUL_CLARO)
            bloco.grid(row=0, column=i, sticky="nsew")
            valor = tk.Label(
                bloco,
                text="—",
                bg=AZUL_CLARO,
                fg=AZUL_ESCURO,
                font=self.fonte(24, "bold"),
            )
            valor.pack()
            tk.Label(
                bloco,
                text=legenda,
                bg=AZUL_CLARO,
                fg=CINZA_TEXTO,
                font=self.fonte(10),
            ).pack()
            self.valores[chave] = valor

        quadro = tk.Frame(
            self.conteudo_redacao,
            bg=BRANCO,
            highlightthickness=1,
            highlightbackground=CINZA_BORDA,
        )
        quadro.pack(fill="both", expand=True)
        barra = ttk.Scrollbar(
            quadro, orient="vertical", style="Fina.Vertical.TScrollbar"
        )
        barra.pack(side="right", fill="y")
        self.texto = tk.Text(
            quadro,
            wrap="word",
            font=("Georgia", 13),
            bg=BRANCO,
            fg=CINZA_TEXTO,
            bd=0,
            highlightthickness=0,
            padx=36,
            pady=24,
            spacing1=2,
            spacing2=6,
            spacing3=12,
            yscrollcommand=barra.set,
            state="disabled",
            cursor="arrow",
        )
        self.texto.pack(side="left", fill="both", expand=True)
        barra.config(command=self.texto.yview)

        self.vazio_redacao = self._estado_vazio(
            p, "Nenhuma redação cadastrada ainda."
        )

    # ------------------------------------------------------------------
    # Página 2: Estatísticas
    # ------------------------------------------------------------------
    def _montar_pagina_estatisticas(self):
        p = self.paginas["estatisticas"]
        self.lbl_titulo_est = self._titulo_pagina(p)
        self._subtitulo(p, "Estatísticas da redação selecionada na lista ao lado.")

        self.conteudo_est = tk.Frame(p, bg=BRANCO)
        self.conteudo_est.pack(fill="both", expand=True, pady=(18, 0))

        linha = tk.Frame(self.conteudo_est, bg=BRANCO)
        linha.pack(fill="x")
        linha.columnconfigure(0, weight=1, uniform="est")
        linha.columnconfigure(1, weight=1, uniform="est")
        linha.columnconfigure(2, weight=1, uniform="est")

        cartao_longa = self._cartao(linha, "Palavra mais longa")
        cartao_longa.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        self.lbl_longa = tk.Label(
            cartao_longa,
            text="—",
            bg=BRANCO,
            fg=AZUL_ESCURO,
            font=self.fonte(22, "bold"),
            anchor="w",
        )
        self.lbl_longa.pack(fill="x")
        self.lbl_longa_info = tk.Label(
            cartao_longa,
            text="",
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(10),
            anchor="w",
        )
        self.lbl_longa_info.pack(fill="x")

        cartao_media = self._cartao(linha, "Média de palavras por frase")
        cartao_media.grid(row=0, column=1, sticky="nsew", padx=8)
        self.lbl_media_palavras = tk.Label(
            cartao_media,
            text="—",
            bg=BRANCO,
            fg=AZUL_ESCURO,
            font=self.fonte(22, "bold"),
            anchor="w",
        )
        self.lbl_media_palavras.pack(fill="x")
        self.lbl_media_info = tk.Label(
            cartao_media,
            text="",
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(10),
            anchor="w",
        )
        self.lbl_media_info.pack(fill="x")

        cartao_tamanho = self._cartao(linha, "Tamanho médio das palavras")
        cartao_tamanho.grid(row=0, column=2, sticky="nsew", padx=(8, 0))
        self.lbl_tamanho_medio = tk.Label(
            cartao_tamanho,
            text="—",
            bg=BRANCO,
            fg=AZUL_ESCURO,
            font=self.fonte(22, "bold"),
            anchor="w",
        )
        self.lbl_tamanho_medio.pack(fill="x")
        self.lbl_tamanho_info = tk.Label(
            cartao_tamanho,
            text="",
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(10),
            anchor="w",
        )
        self.lbl_tamanho_info.pack(fill="x")

        cartao_top = self._cartao(self.conteudo_est, "5 palavras mais frequentes")
        cartao_top.pack(fill="both", expand=True, pady=(16, 0))
        tk.Label(
            cartao_top,
            text="Palavras muito comuns (a, de, que...) não entram na contagem.",
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(10),
            anchor="w",
        ).pack(fill="x", pady=(0, 10))
        self.grafico = tk.Canvas(
            cartao_top, bg=BRANCO, highlightthickness=0, height=230
        )
        self.grafico.pack(fill="both", expand=True)
        self.grafico.bind("<Configure>", lambda _e: self._desenhar_grafico())
        self.top5 = []

        self.vazio_est = self._estado_vazio(p, "Nenhuma redação para analisar.")

    def _desenhar_grafico(self):
        """Barras horizontais das 5 palavras mais frequentes."""
        c = self.grafico
        c.delete("all")
        if not self.top5:
            c.create_text(
                0,
                12,
                text="Esta redação não tem palavras suficientes para o ranking.",
                anchor="w",
                fill=CINZA_SUAVE,
                font=self.fonte(11),
            )
            return

        largura = max(c.winfo_width(), 300)
        col_palavra = 150
        col_qtd = 80
        area = largura - col_palavra - col_qtd
        maior = self.top5[0][1]
        altura_barra = 20
        passo = 42

        for i, (palavra, quantidade) in enumerate(self.top5):
            y = i * passo + 14
            c.create_text(
                0,
                y,
                text=palavra,
                anchor="w",
                fill=CINZA_TEXTO,
                font=self.fonte(12, "bold" if i == 0 else "normal"),
            )
            x0 = col_palavra
            c.create_rectangle(
                x0,
                y - altura_barra / 2,
                x0 + area,
                y + altura_barra / 2,
                fill=AZUL_LINHA,
                outline="",
            )
            comprimento = max(area * quantidade / maior, 4)
            c.create_rectangle(
                x0,
                y - altura_barra / 2,
                x0 + comprimento,
                y + altura_barra / 2,
                fill=AZUL if i == 0 else AZUL_SUAVE,
                outline="",
            )
            vezes = "vez" if quantidade == 1 else "vezes"
            c.create_text(
                largura,
                y,
                text=f"{quantidade} {vezes}",
                anchor="e",
                fill=AZUL_ESCURO,
                font=self.fonte(11, "bold"),
            )

    # ------------------------------------------------------------------
    # Página 3: Tabela de comparação
    # ------------------------------------------------------------------
    def _montar_pagina_comparacao(self):
        p = self.paginas["comparacao"]
        self._titulo_pagina(p, "Comparação")
        self._subtitulo(
            p,
            "Clique no título de uma coluna para ordenar. "
            "Dê dois cliques numa linha para abrir a redação.",
        )

        quadro = tk.Frame(
            p, bg=BRANCO, highlightthickness=1, highlightbackground=CINZA_BORDA
        )
        quadro.pack(fill="both", expand=True, pady=(18, 0))
        quadro.rowconfigure(0, weight=1)
        quadro.columnconfigure(0, weight=1)

        barra_v = ttk.Scrollbar(
            quadro, orient="vertical", style="Fina.Vertical.TScrollbar"
        )
        barra_h = ttk.Scrollbar(
            quadro, orient="horizontal", style="Fina.Horizontal.TScrollbar"
        )
        self.tabela = ttk.Treeview(
            quadro,
            columns=[c[0] for c in COLUNAS],
            show="headings",
            selectmode="browse",
            style="Tabela.Treeview",
            yscrollcommand=barra_v.set,
            xscrollcommand=barra_h.set,
        )
        barra_v.config(command=self.tabela.yview)
        barra_h.config(command=self.tabela.xview)

        self.tabela.grid(row=0, column=0, sticky="nsew")
        barra_v.grid(row=0, column=1, sticky="ns")
        barra_h.grid(row=1, column=0, sticky="ew")

        for chave, cabecalho, alinhamento in COLUNAS:
            self.tabela.heading(
                chave,
                text=cabecalho,
                anchor=alinhamento,
                command=lambda c=chave: self._ordenar(c),
            )
            # As colunas nunca ficam menores que o conteúdo (minwidth), então a
            # barra horizontal aparece quando a janela é estreita. Só a coluna
            # "Redação" estica para ocupar o espaço que sobra em telas largas.
            self.tabela.column(chave, anchor=alinhamento, stretch=(chave == "nome"))

        self.tabela.tag_configure("par", background=AZUL_LINHA)
        self.tabela.bind("<Double-1>", self._abrir_da_tabela)
        self.tabela.bind("<Return>", self._abrir_da_tabela)

        # Rolagem horizontal com Shift + roda do mouse
        self.tabela.bind(
            "<Shift-MouseWheel>",
            lambda e: self.tabela.xview_scroll(-1 if e.delta > 0 else 1, "units"),
        )

        self.lbl_tabela_vazia = tk.Label(
            quadro,
            text="As redações cadastradas aparecem aqui.",
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(12),
        )

    def _linhas_da_tabela(self):
        linhas = []
        for i, nome in enumerate(f.nomes_das_redacoes):
            linhas.append(
                (
                    i,
                    {
                        "nome": nome,
                        "palavras": f.numeroDePalavras[i],
                        "frases": f.numeroDeFrases[i],
                        "media": f.mediaPalavrasFrases[i],
                        "caracteres": f.numeroDeCaracteres[i],
                        "sem_espaco": f.numeroDeCaracteresSemEspaco[i],
                    },
                )
            )
        coluna, decrescente = self.ordem
        if coluna:
            if coluna == "nome":
                chave = lambda item: item[1]["nome"].lower()
            else:
                chave = lambda item: item[1][coluna]
            linhas.sort(key=chave, reverse=decrescente)
        return linhas

    def _preencher_tabela(self):
        self.tabela.delete(*self.tabela.get_children())

        larguras = {
            chave: self.fonte_cabecalho.measure(cab) + 48 for chave, cab, _ in COLUNAS
        }
        for posicao, (i, dados) in enumerate(self._linhas_da_tabela()):
            valores = []
            for chave, _, _ in COLUNAS:
                valor = dados[chave]
                texto = f"{valor:.2f}" if chave == "media" else str(valor)
                valores.append(texto)
                larguras[chave] = max(
                    larguras[chave], self.fonte_tabela.measure(texto) + 40
                )
            self.tabela.insert(
                "",
                "end",
                iid=str(i),
                values=valores,
                tags=("par",) if posicao % 2 else (),
            )

        larguras["nome"] = max(larguras["nome"], 220)
        for chave, largura in larguras.items():
            self.tabela.column(chave, width=largura, minwidth=largura)

        # Seta no cabeçalho da coluna ordenada
        coluna, decrescente = self.ordem
        for chave, cabecalho, _ in COLUNAS:
            seta = (" ▼" if decrescente else " ▲") if chave == coluna else ""
            self.tabela.heading(chave, text=cabecalho + seta)

        if f.nomes_das_redacoes:
            self.lbl_tabela_vazia.place_forget()
            if self.indice_atual is not None:
                self.tabela.selection_set(str(self.indice_atual))
        else:
            self.lbl_tabela_vazia.place(relx=0.5, rely=0.5, anchor="center")

    def _ordenar(self, coluna):
        atual, decrescente = self.ordem
        # 1º clique: maior para menor (nome: A→Z); 2º clique inverte.
        if atual == coluna:
            self.ordem = (coluna, not decrescente)
        else:
            self.ordem = (coluna, coluna != "nome")
        self._preencher_tabela()

    def _abrir_da_tabela(self, _evento=None):
        selecao = self.tabela.selection()
        if selecao:
            self.atualizar_tudo(int(selecao[0]))
            self.mostrar_pagina("redacao")

    # ------------------------------------------------------------------
    # Página 4: Nova redação
    # ------------------------------------------------------------------
    def _montar_pagina_nova(self):
        p = self.paginas["nova"]
        self._titulo_pagina(p, "Nova redação")
        self._subtitulo(
            p,
            "Dê um título e digite ou cole o texto. "
            "Espaços também contam como caracteres.",
        )

        tk.Label(
            p,
            text="Título",
            bg=BRANCO,
            fg=CINZA_TEXTO,
            font=self.fonte(11, "bold"),
            anchor="w",
        ).pack(fill="x", pady=(20, 6))
        self.entrada_titulo = ttk.Entry(p, style="Campo.TEntry", font=self.fonte(12))
        self.entrada_titulo.pack(fill="x")

        tk.Label(
            p,
            text="Texto da redação",
            bg=BRANCO,
            fg=CINZA_TEXTO,
            font=self.fonte(11, "bold"),
            anchor="w",
        ).pack(fill="x", pady=(18, 6))

        # Rodapé do formulário (fica embaixo, o texto ocupa o resto)
        acoes = tk.Frame(p, bg=BRANCO)
        acoes.pack(side="bottom", fill="x", pady=(14, 0))
        self.lbl_erro = tk.Label(
            acoes, text="", bg=BRANCO, fg=VERMELHO, font=self.fonte(11), anchor="w"
        )
        self.lbl_erro.pack(side="left")
        ttk.Button(
            acoes,
            text="Salvar redação",
            style="Primario.TButton",
            command=self.salvar_nova,
        ).pack(side="right")
        ttk.Button(
            acoes,
            text="Limpar",
            style="Secundario.TButton",
            command=self._limpar_formulario,
        ).pack(side="right", padx=(0, 10))

        contador = tk.Frame(p, bg=BRANCO)
        contador.pack(side="bottom", fill="x", pady=(8, 0))
        self.lbl_contador = tk.Label(
            contador,
            text="",
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(10),
            anchor="w",
        )
        self.lbl_contador.pack(side="left")
        tk.Label(
            contador,
            text=f"{TECLA_NOME}+Enter salva",
            bg=BRANCO,
            fg=CINZA_SUAVE,
            font=self.fonte(10),
        ).pack(side="right")

        self.quadro_caixa = tk.Frame(
            p, bg=BRANCO, highlightthickness=1, highlightbackground=CINZA_BORDA
        )
        self.quadro_caixa.pack(fill="both", expand=True)
        barra = ttk.Scrollbar(
            self.quadro_caixa, orient="vertical", style="Fina.Vertical.TScrollbar"
        )
        barra.pack(side="right", fill="y")
        self.caixa = tk.Text(
            self.quadro_caixa,
            wrap="word",
            font=("Georgia", 13),
            bg=BRANCO,
            fg=CINZA_TEXTO,
            insertbackground=AZUL_ESCURO,
            bd=0,
            highlightthickness=0,
            padx=16,
            pady=14,
            spacing2=4,
            spacing3=8,
            undo=True,
            yscrollcommand=barra.set,
        )
        self.caixa.pack(side="left", fill="both", expand=True)
        barra.config(command=self.caixa.yview)

        # Borda azul quando a caixa de texto está em foco
        self.caixa.bind(
            "<FocusIn>", lambda _e: self.quadro_caixa.config(highlightbackground=AZUL)
        )
        self.caixa.bind(
            "<FocusOut>",
            lambda _e: self.quadro_caixa.config(highlightbackground=CINZA_BORDA),
        )
        self.caixa.bind("<<Modified>>", self._ao_digitar)
        self.entrada_titulo.bind("<Key>", lambda _e: self.lbl_erro.config(text=""))

        for widget in (self.caixa, self.entrada_titulo):
            widget.bind(f"<{TECLA}-Return>", self._salvar_atalho)

        self._atualizar_contador()

    def _ao_digitar(self, _evento=None):
        if self.caixa.edit_modified():
            self.lbl_erro.config(text="")
            self._atualizar_contador()
            self.caixa.edit_modified(False)

    def _atualizar_contador(self):
        texto = self.caixa.get("1.0", "end-1c")
        caracteres = f.contarCaracteres(texto)
        palavras = f.contarPalavras(f.limpar_texto(texto))
        self.lbl_contador.config(
            text=f"{caracteres} caracteres, {palavras} palavras"
        )

    def _salvar_atalho(self, _evento=None):
        self.salvar_nova()
        return "break"  # não insere a quebra de linha

    def _limpar_formulario(self):
        self.entrada_titulo.delete(0, "end")
        self.caixa.delete("1.0", "end")
        self.lbl_erro.config(text="")
        self._atualizar_contador()
        self.entrada_titulo.focus_set()

    def salvar_nova(self):
        nome = self.entrada_titulo.get().strip()
        # "end-1c" tira só o "\n" que o tkinter coloca no final; os espaços
        # digitados são mantidos porque também contam como caracteres.
        texto = self.caixa.get("1.0", "end-1c")
        if not nome:
            self.lbl_erro.config(text="Dê um título para a redação.")
            self.entrada_titulo.focus_set()
            return
        if not texto:
            self.lbl_erro.config(text="Digite ou cole o texto da redação.")
            self.caixa.focus_set()
            return

        f.adicionar_redacao(nome, texto)
        self.entrada_titulo.delete(0, "end")
        self.caixa.delete("1.0", "end")
        self._atualizar_contador()
        self.atualizar_tudo(len(f.nomes_das_redacoes) - 1)
        self.mostrar_pagina("redacao")
        self.avisar(f"Redação “{nome}” salva.")

    # Mantido para compatibilidade: agora abre a página de cadastro.
    def abrir_dialogo_nova(self):
        self.mostrar_pagina("nova")

    # ------------------------------------------------------------------
    # Atualização da tela
    # ------------------------------------------------------------------
    def atualizar_tudo(self, selecionar=None):
        nomes = f.nomes_das_redacoes

        self.lista.delete(*self.lista.get_children())
        for i, nome in enumerate(nomes):
            self.lista.insert("", "end", iid=str(i), text=f"  {nome}")
        self.lbl_qtd_lista.config(text=str(len(nomes)))

        if not nomes:
            self.indice_atual = None
            self._preencher_tabela()
            self._mostrar_vazio()
            self._status_padrao()
            return

        self.lbl_lista_vazia.place_forget()
        self.btn_remover.state(["!disabled"])
        if selecionar is None:
            selecionar = self.indice_atual if self.indice_atual is not None else 0
        selecionar = max(0, min(selecionar, len(nomes) - 1))

        self.mostrar_redacao(selecionar)
        self._preencher_tabela()
        self._status_padrao()

    def _definir_texto(self, conteudo):
        self.texto.config(state="normal")
        self.texto.delete("1.0", "end")
        self.texto.insert("1.0", conteudo)
        self.texto.config(state="disabled")

    def _ao_selecionar(self, _evento=None):
        selecao = self.lista.selection()
        if selecao and int(selecao[0]) != self.indice_atual:
            self.mostrar_redacao(int(selecao[0]))
            self.tabela.selection_set(selecao[0])

    def mostrar_redacao(self, indice):
        self.indice_atual = indice
        nome = f.nomes_das_redacoes[indice]
        texto = f.textos_das_redacoes[indice]

        # Mostra os conteúdos e esconde os estados vazios
        self.vazio_redacao.place_forget()
        self.vazio_est.place_forget()
        if not self.conteudo_redacao.winfo_ismapped():
            self.conteudo_redacao.pack(fill="both", expand=True)
            self.conteudo_est.pack(fill="both", expand=True, pady=(18, 0))

        iid = str(indice)
        if self.lista.selection() != (iid,):
            self.lista.selection_set(iid)
        self.lista.see(iid)

        # Página "Redação"
        self.lbl_titulo.config(text=nome)
        self.valores["palavras"].config(text=f.numeroDePalavras[indice])
        self.valores["frases"].config(text=f.numeroDeFrases[indice])
        self.valores["caracteres"].config(text=f.numeroDeCaracteres[indice])
        self.valores["sem_espaco"].config(text=f.numeroDeCaracteresSemEspaco[indice])
        self.valores["media"].config(text=f"{f.mediaPalavrasFrases[indice]:.2f}")
        self._definir_texto(texto)

        # Página "Estatísticas"
        self.lbl_titulo_est.config(text=nome)
        frequencia = f.frequencia_palavras(texto)
        self.top5 = f.getTop5Words(frequencia)
        self._desenhar_grafico()

        palavras = f.palavrasDeCadaRedacao[indice]
        longa = f.findTheLongestWord(palavras)
        self.lbl_longa.config(text=longa or "—")
        self.lbl_longa_info.config(text=f"{len(longa)} letras" if longa else "")

        media = f.calculateTheAverageOfTheWords(
            f.numeroDePalavras[indice], f.numeroDeFrases[indice]
        )
        self.lbl_media_palavras.config(text=f"{media}")
        self.lbl_media_info.config(
            text=f"{f.numeroDePalavras[indice]} palavras em "
            f"{f.numeroDeFrases[indice]} frases"
        )

        tamanho_medio = f.calcularTamanhoMedioDasPalavras(palavras)
        self.lbl_tamanho_medio.config(text=f"{tamanho_medio}")
        self.lbl_tamanho_info.config(
            text=f"letras por palavra ({len(palavras)} palavras)"
        )

    def _mostrar_vazio(self):
        self.lbl_titulo.config(text="Redação")
        self.lbl_titulo_est.config(text="Estatísticas")
        self.conteudo_redacao.pack_forget()
        self.conteudo_est.pack_forget()
        self.vazio_redacao.place(relx=0.5, rely=0.45, anchor="center")
        self.vazio_est.place(relx=0.5, rely=0.45, anchor="center")
        self.lbl_lista_vazia.place(x=12, y=8)
        self.btn_remover.state(["disabled"])
        self.top5 = []

    # ------------------------------------------------------------------
    # Rodapé: contagem e avisos rápidos
    # ------------------------------------------------------------------
    def _status_padrao(self):
        qtd = len(f.nomes_das_redacoes)
        if qtd == 0:
            texto = "Nenhuma redação cadastrada"
        elif qtd == 1:
            texto = "1 redação cadastrada"
        else:
            texto = f"{qtd} redações cadastradas"
        self.lbl_status.config(text=texto, fg=CINZA_SUAVE)

    def avisar(self, mensagem):
        if self._id_aviso:
            self.raiz.after_cancel(self._id_aviso)
        self.lbl_status.config(text=mensagem, fg=AZUL_ESCURO)
        self._id_aviso = self.raiz.after(4000, self._status_padrao)

    # ------------------------------------------------------------------
    # Ações
    # ------------------------------------------------------------------
    def remover_selecionada(self):
        if self.indice_atual is None:
            messagebox.showinfo(
                "Remover redação",
                "Selecione uma redação na lista para remover.",
                parent=self.raiz,
            )
            return

        nome = f.nomes_das_redacoes[self.indice_atual]
        if messagebox.askyesno(
            "Remover redação",
            f"Remover a redação “{nome}”? Essa ação não pode ser desfeita.",
            parent=self.raiz,
        ):
            f.remover_redacao(self.indice_atual)
            self.atualizar_tudo(self.indice_atual)
            self.avisar(f"Redação “{nome}” removida.")


def abrir_interface():
    """Abre a janela e só retorna quando o usuário a fechar."""
    raiz = tk.Tk()
    InterfaceRedacoes(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    abrir_interface()
