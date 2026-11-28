# [ IA ]
"""Interface gráfica (tkinter) do Analisador de Redações.

Usa as mesmas listas e funções de funcoes.py, então o que é cadastrado
no terminal aparece aqui e vice-versa.

Para abrir direto:  python interface.py
Ou pelo menu do terminal (main.py), opção 5.
"""

import tkinter as tk
from tkinter import ttk, messagebox

import funcoes as f

# ---------- Paleta: branco (principal) e azul (secundária) ----------
BRANCO = "#FFFFFF"
AZUL = "#1565C0"
AZUL_ESCURO = "#0D47A1"
AZUL_CLARO = "#E3F2FD"
AZUL_LINHA = "#F5FAFF"
CINZA_TEXTO = "#37474F"
CINZA_BORDA = "#CFD8DC"

FONTE = ("Segoe UI", 10)
FONTE_NEGRITO = ("Segoe UI", 10, "bold")
FONTE_TITULO = ("Segoe UI", 18, "bold")


class InterfaceRedacoes:
    def __init__(self, raiz):
        self.raiz = raiz
        self.indice_atual = None

        raiz.title("Analisador de Redações")
        raiz.geometry("1120x720")
        raiz.minsize(960, 620)
        raiz.configure(bg=BRANCO)

        self._configurar_estilos()
        self._criar_cabecalho()

        corpo = tk.Frame(raiz, bg=BRANCO)
        corpo.pack(fill="both", expand=True, padx=16, pady=16)
        self._criar_barra_lateral(corpo)
        self._criar_abas(corpo)

        self.atualizar_tudo()

    # ------------------------------------------------------------------
    # Estilos
    # ------------------------------------------------------------------
    def _configurar_estilos(self):
        e = ttk.Style(self.raiz)
        e.theme_use("clam")

        e.configure("TFrame", background=BRANCO)
        e.configure("TLabel", background=BRANCO, foreground=CINZA_TEXTO, font=FONTE)

        e.configure("TNotebook", background=BRANCO, borderwidth=0)
        e.configure(
            "TNotebook.Tab",
            padding=(20, 9),
            font=FONTE_NEGRITO,
            background=AZUL_CLARO,
            foreground=AZUL,
            borderwidth=0,
        )
        e.map(
            "TNotebook.Tab",
            background=[("selected", AZUL)],
            foreground=[("selected", BRANCO)],
        )

        e.configure(
            "Treeview",
            background=BRANCO,
            fieldbackground=BRANCO,
            foreground=CINZA_TEXTO,
            rowheight=30,
            font=("Segoe UI", 10),
            bordercolor=CINZA_BORDA,
        )
        e.configure(
            "Treeview.Heading",
            background=AZUL,
            foreground=BRANCO,
            font=FONTE_NEGRITO,
            relief="flat",
            padding=(6, 8),
        )
        e.map("Treeview.Heading", background=[("active", AZUL_ESCURO)])
        e.map(
            "Treeview",
            background=[("selected", AZUL_CLARO)],
            foreground=[("selected", AZUL_ESCURO)],
        )

        e.configure(
            "Primario.TButton",
            background=AZUL,
            foreground=BRANCO,
            font=FONTE_NEGRITO,
            padding=(12, 9),
            borderwidth=0,
        )
        e.map("Primario.TButton", background=[("active", AZUL_ESCURO)])

        e.configure(
            "Secundario.TButton",
            background=BRANCO,
            foreground=AZUL,
            font=FONTE_NEGRITO,
            padding=(12, 9),
            bordercolor=AZUL,
            lightcolor=BRANCO,
            darkcolor=BRANCO,
        )
        e.map("Secundario.TButton", background=[("active", AZUL_CLARO)])

        e.configure(
            "Azul.Horizontal.TProgressbar",
            troughcolor=AZUL_CLARO,
            background=AZUL,
            bordercolor=AZUL_CLARO,
            lightcolor=AZUL,
            darkcolor=AZUL,
            thickness=14,
        )

    # ------------------------------------------------------------------
    # Estrutura da janela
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
            font=FONTE_TITULO,
        ).pack(side="left", padx=(24, 14))
        tk.Label(
            cab,
            text="Estatísticas e comparação de textos",
            bg=AZUL,
            fg="#BBDEFB",
            font=FONTE,
        ).pack(side="left", pady=(6, 0))

    def _criar_barra_lateral(self, pai):
        lateral = tk.Frame(pai, bg=BRANCO, width=260)
        lateral.pack(side="left", fill="y", padx=(0, 16))
        lateral.pack_propagate(False)

        tk.Label(
            lateral,
            text="Redações",
            bg=BRANCO,
            fg=AZUL,
            font=("Segoe UI", 13, "bold"),
        ).pack(anchor="w", pady=(0, 8))

        quadro = tk.Frame(
            lateral, bg=BRANCO, highlightthickness=1, highlightbackground=CINZA_BORDA
        )
        quadro.pack(fill="both", expand=True)

        barra = ttk.Scrollbar(quadro, orient="vertical")
        barra.pack(side="right", fill="y")

        self.lista = tk.Listbox(
            quadro,
            bd=0,
            highlightthickness=0,
            activestyle="none",
            font=("Segoe UI", 11),
            bg=BRANCO,
            fg=CINZA_TEXTO,
            selectbackground=AZUL,
            selectforeground=BRANCO,
            exportselection=False,
            yscrollcommand=barra.set,
        )
        self.lista.pack(side="left", fill="both", expand=True, padx=4, pady=4)
        barra.config(command=self.lista.yview)
        self.lista.bind("<<ListboxSelect>>", self._ao_selecionar)

        ttk.Button(
            lateral,
            text="+  Nova redação",
            style="Primario.TButton",
            command=self.abrir_dialogo_nova,
        ).pack(fill="x", pady=(12, 6))
        ttk.Button(
            lateral,
            text="Remover selecionada",
            style="Secundario.TButton",
            command=self.remover_selecionada,
        ).pack(fill="x")

    def _criar_abas(self, pai):
        self.abas = ttk.Notebook(pai)
        self.abas.pack(side="left", fill="both", expand=True)

        self.aba_redacao = ttk.Frame(self.abas, padding=16)
        self.aba_estatisticas = ttk.Frame(self.abas, padding=16)
        self.aba_tabela = ttk.Frame(self.abas, padding=16)

        self.abas.add(self.aba_redacao, text="Redação")
        self.abas.add(self.aba_estatisticas, text="Estatísticas")
        self.abas.add(self.aba_tabela, text="Tabela de comparação")

        self._montar_aba_redacao()
        self._montar_aba_estatisticas()
        self._montar_aba_tabela()

    # ------------------------------------------------------------------
    # Aba 1: Redação (texto completo + resumo)
    # ------------------------------------------------------------------
    def _montar_aba_redacao(self):
        self.lbl_titulo = tk.Label(
            self.aba_redacao,
            text="",
            bg=BRANCO,
            fg=AZUL,
            font=FONTE_TITULO,
            anchor="w",
        )
        self.lbl_titulo.pack(fill="x")

        cards = tk.Frame(self.aba_redacao, bg=BRANCO)
        cards.pack(fill="x", pady=12)

        self.valores = {}
        itens = [
            ("palavras", "Palavras"),
            ("frases", "Frases"),
            ("caracteres", "Caracteres"),
            ("sem_espaco", "Sem espaços"),
            ("media", "Palavras/frase"),
        ]
        for chave, legenda in itens:
            card = tk.Frame(cards, bg=AZUL_CLARO, padx=14, pady=10)
            card.pack(side="left", expand=True, fill="x", padx=(0, 8))
            valor = tk.Label(
                card,
                text="—",
                bg=AZUL_CLARO,
                fg=AZUL_ESCURO,
                font=("Segoe UI", 18, "bold"),
            )
            valor.pack()
            tk.Label(
                card,
                text=legenda,
                bg=AZUL_CLARO,
                fg=CINZA_TEXTO,
                font=("Segoe UI", 9),
            ).pack()
            self.valores[chave] = valor

        quadro = tk.Frame(
            self.aba_redacao,
            bg=BRANCO,
            highlightthickness=1,
            highlightbackground=CINZA_BORDA,
        )
        quadro.pack(fill="both", expand=True)

        barra = ttk.Scrollbar(quadro, orient="vertical")
        barra.pack(side="right", fill="y")

        self.texto = tk.Text(
            quadro,
            wrap="word",
            font=("Georgia", 12),
            bg=BRANCO,
            fg=CINZA_TEXTO,
            bd=0,
            padx=18,
            pady=14,
            spacing2=4,
            spacing3=8,
            yscrollcommand=barra.set,
            state="disabled",
        )
        self.texto.pack(side="left", fill="both", expand=True)
        barra.config(command=self.texto.yview)

    # ------------------------------------------------------------------
    # Aba 2: Estatísticas
    # ------------------------------------------------------------------
    def _secao(self, pai, titulo):
        quadro = tk.Frame(
            pai,
            bg=BRANCO,
            highlightthickness=1,
            highlightbackground=CINZA_BORDA,
            padx=16,
            pady=12,
        )
        quadro.pack(fill="x", pady=(12, 0))
        tk.Label(
            quadro,
            text=titulo,
            bg=BRANCO,
            fg=AZUL,
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w", pady=(0, 8))
        return quadro

    def _montar_aba_estatisticas(self):
        self.lbl_titulo_est = tk.Label(
            self.aba_estatisticas,
            text="",
            bg=BRANCO,
            fg=AZUL,
            font=FONTE_TITULO,
            anchor="w",
        )
        self.lbl_titulo_est.pack(fill="x")

        # 5 palavras mais frequentes
        secao_top = self._secao(self.aba_estatisticas, "5 palavras mais frequentes")
        self.linhas_top = []
        for _ in range(5):
            linha = tk.Frame(secao_top, bg=BRANCO)
            linha.pack(fill="x", pady=3)
            lbl_palavra = tk.Label(
                linha,
                width=16,
                anchor="w",
                bg=BRANCO,
                fg=CINZA_TEXTO,
                font=("Segoe UI", 11),
            )
            lbl_palavra.pack(side="left")
            barra = ttk.Progressbar(
                linha,
                style="Azul.Horizontal.TProgressbar",
                maximum=1,
                value=0,
            )
            barra.pack(side="left", fill="x", expand=True, padx=8)
            lbl_qtd = tk.Label(
                linha,
                width=10,
                anchor="e",
                bg=BRANCO,
                fg=AZUL_ESCURO,
                font=FONTE_NEGRITO,
            )
            lbl_qtd.pack(side="left")
            self.linhas_top.append((lbl_palavra, barra, lbl_qtd))

        # Palavra mais longa
        secao_longa = self._secao(self.aba_estatisticas, "Palavra mais longa")
        self.lbl_longa = tk.Label(
            secao_longa,
            text="—",
            bg=BRANCO,
            fg=AZUL_ESCURO,
            font=("Segoe UI", 20, "bold"),
        )
        self.lbl_longa.pack(anchor="w")

        # Tamanho médio das palavras
        secao_media = self._secao(self.aba_estatisticas, "Tamanho médio das palavras")
        self.lbl_media_palavras = tk.Label(
            secao_media,
            text="—",
            bg=BRANCO,
            fg=AZUL_ESCURO,
            font=("Segoe UI", 20, "bold"),
        )
        self.lbl_media_palavras.pack(anchor="w")

    # ------------------------------------------------------------------
    # Aba 3: Tabela de comparação
    # ------------------------------------------------------------------
    def _montar_aba_tabela(self):
        tk.Label(
            self.aba_tabela,
            text="Tabela de comparação",
            bg=BRANCO,
            fg=AZUL,
            font=FONTE_TITULO,
            anchor="w",
        ).pack(fill="x", pady=(0, 12))

        quadro = tk.Frame(
            self.aba_tabela,
            bg=BRANCO,
            highlightthickness=1,
            highlightbackground=CINZA_BORDA,
        )
        quadro.pack(fill="both", expand=True)

        colunas = ("nome", "palavras", "frases", "media", "caracteres", "sem_espaco")
        cabecalhos = [
            "Redação",
            "N° palavras",
            "N° frases",
            "Média palavras/frase",
            "Caracteres",
            "Caracteres s/ espaço",
        ]

        barra = ttk.Scrollbar(quadro, orient="vertical")
        barra.pack(side="right", fill="y")

        self.tabela = ttk.Treeview(
            quadro,
            columns=colunas,
            show="headings",
            yscrollcommand=barra.set,
        )
        barra.config(command=self.tabela.yview)

        for coluna, cabecalho in zip(colunas, cabecalhos):
            self.tabela.heading(coluna, text=cabecalho)
            if coluna == "nome":
                self.tabela.column(coluna, anchor="w", width=220, stretch=True)
            else:
                self.tabela.column(coluna, anchor="center", width=130, stretch=True)

        self.tabela.tag_configure("par", background=AZUL_LINHA)
        self.tabela.pack(side="left", fill="both", expand=True)

    # ------------------------------------------------------------------
    # Atualização da tela
    # ------------------------------------------------------------------
    def atualizar_tudo(self, selecionar=None):
        nomes = f.nomes_das_redacoes

        self.lista.delete(0, "end")
        for nome in nomes:
            self.lista.insert("end", f"  {nome}")

        self._preencher_tabela()

        if not nomes:
            self.indice_atual = None
            self._mostrar_vazio()
            return

        if selecionar is None:
            selecionar = self.indice_atual if self.indice_atual is not None else 0
        selecionar = max(0, min(selecionar, len(nomes) - 1))

        self.lista.selection_clear(0, "end")
        self.lista.selection_set(selecionar)
        self.lista.see(selecionar)
        self.mostrar_redacao(selecionar)

    def _preencher_tabela(self):
        for item in self.tabela.get_children():
            self.tabela.delete(item)

        for i, nome in enumerate(f.nomes_das_redacoes):
            self.tabela.insert(
                "",
                "end",
                values=(
                    nome,
                    f.numeroDePalavras[i],
                    f.numeroDeFrases[i],
                    f"{f.mediaPalavrasFrases[i]:.2f}",
                    f.numeroDeCaracteres[i],
                    f.numeroDeCaracteresSemEspaco[i],
                ),
                tags=("par",) if i % 2 else (),
            )

    def _definir_texto(self, conteudo):
        self.texto.config(state="normal")
        self.texto.delete("1.0", "end")
        self.texto.insert("1.0", conteudo)
        self.texto.config(state="disabled")

    def _ao_selecionar(self, _evento=None):
        selecao = self.lista.curselection()
        if selecao:
            self.mostrar_redacao(selecao[0])

    def mostrar_redacao(self, indice):
        self.indice_atual = indice
        nome = f.nomes_das_redacoes[indice]
        texto = f.textos_das_redacoes[indice]

        # Aba "Redação"
        self.lbl_titulo.config(text=nome)
        self.valores["palavras"].config(text=f.numeroDePalavras[indice])
        self.valores["frases"].config(text=f.numeroDeFrases[indice])
        self.valores["caracteres"].config(text=f.numeroDeCaracteres[indice])
        self.valores["sem_espaco"].config(text=f.numeroDeCaracteresSemEspaco[indice])
        self.valores["media"].config(text=f"{f.mediaPalavrasFrases[indice]:.2f}")
        self._definir_texto(texto)

        # Aba "Estatísticas"
        self.lbl_titulo_est.config(text=nome)
        frequencia = f.frequencia_palavras(texto)
        top5 = f.getTop5Words(frequencia)
        maior = top5[0][1] if top5 else 1

        for i, (lbl_palavra, barra, lbl_qtd) in enumerate(self.linhas_top):
            if i < len(top5):
                palavra, quantidade = top5[i]
                lbl_palavra.config(text=palavra)
                barra.config(maximum=maior, value=quantidade)
                lbl_qtd.config(text=f"{quantidade} vezes")
            else:
                lbl_palavra.config(text="")
                barra.config(maximum=1, value=0)
                lbl_qtd.config(text="")

        palavras = f.palavrasDeCadaRedacao[indice]
        self.lbl_longa.config(text=f.findTheLongestWord(palavras) or "—")
        media = f.calculateTheAverageOfTheWords(
            f.numeroDePalavras[indice],
            f.numeroDeFrases[indice]
        )
        self.lbl_media_palavras.config(text=f"{media} palavras/frase")

    def _mostrar_vazio(self):
        self.lbl_titulo.config(text="Nenhuma redação cadastrada")
        self.lbl_titulo_est.config(text="Nenhuma redação cadastrada")
        for valor in self.valores.values():
            valor.config(text="—")
        self._definir_texto(
            "Clique em “+ Nova redação” para cadastrar o primeiro texto."
        )
        for lbl_palavra, barra, lbl_qtd in self.linhas_top:
            lbl_palavra.config(text="")
            barra.config(maximum=1, value=0)
            lbl_qtd.config(text="")
        self.lbl_longa.config(text="—")
        self.lbl_media_palavras.config(text="—")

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
            f"Deseja remover a redação “{nome}”?",
            parent=self.raiz,
        ):
            f.remover_redacao(self.indice_atual)
            self.atualizar_tudo(self.indice_atual)

    def abrir_dialogo_nova(self):
        janela = tk.Toplevel(self.raiz)
        janela.title("Nova redação")
        janela.geometry("700x560")
        janela.configure(bg=BRANCO, padx=22, pady=20)
        janela.transient(self.raiz)
        janela.grab_set()

        tk.Label(
            janela,
            text="Nova redação",
            bg=BRANCO,
            fg=AZUL,
            font=FONTE_TITULO,
        ).pack(anchor="w")

        tk.Label(
            janela,
            text="Título da redação",
            bg=BRANCO,
            fg=CINZA_TEXTO,
            font=FONTE_NEGRITO,
        ).pack(anchor="w", pady=(14, 4))
        entrada = ttk.Entry(janela, font=("Segoe UI", 11))
        entrada.pack(fill="x")

        tk.Label(
            janela,
            text="Texto da redação",
            bg=BRANCO,
            fg=CINZA_TEXTO,
            font=FONTE_NEGRITO,
        ).pack(anchor="w", pady=(14, 4))

        botoes = tk.Frame(janela, bg=BRANCO)
        botoes.pack(side="bottom", fill="x", pady=(14, 0))

        quadro = tk.Frame(
            janela, bg=BRANCO, highlightthickness=1, highlightbackground=CINZA_BORDA
        )
        quadro.pack(fill="both", expand=True)
        barra = ttk.Scrollbar(quadro, orient="vertical")
        barra.pack(side="right", fill="y")
        caixa = tk.Text(
            quadro,
            wrap="word",
            font=("Georgia", 12),
            bg=BRANCO,
            fg=CINZA_TEXTO,
            bd=0,
            padx=12,
            pady=10,
            spacing3=6,
            yscrollcommand=barra.set,
        )
        caixa.pack(side="left", fill="both", expand=True)
        barra.config(command=caixa.yview)

        def salvar():
            nome = entrada.get().strip()
            texto = caixa.get("1.0", "end").strip()
            if not nome:
                messagebox.showwarning(
                    "Atenção", "Digite um título para a redação.", parent=janela
                )
                return
            if not texto:
                messagebox.showwarning(
                    "Atenção", "Digite ou cole o texto da redação.", parent=janela
                )
                return

            f.adicionar_redacao(nome, texto)
            janela.destroy()
            self.atualizar_tudo(len(f.nomes_das_redacoes) - 1)
            self.abas.select(self.aba_redacao)

        ttk.Button(
            botoes, text="Salvar", style="Primario.TButton", command=salvar
        ).pack(side="right")
        ttk.Button(
            botoes,
            text="Cancelar",
            style="Secundario.TButton",
            command=janela.destroy,
        ).pack(side="right", padx=(0, 8))

        entrada.focus_set()


def abrir_interface():
    """Abre a janela e só retorna quando o usuário a fechar."""
    raiz = tk.Tk()
    InterfaceRedacoes(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    abrir_interface()