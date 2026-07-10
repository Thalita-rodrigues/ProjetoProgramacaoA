"""Barra de ferramentas."""

from __future__ import annotations

import tkinter as tk


class Toolbar:
    def __init__(self, master: tk.Misc, selecionar_ferramenta) -> None:

        # cria a barra superior
        self.frame = tk.Frame(master, bd=1, relief=tk.RAISED)
        self.frame.pack(side=tk.TOP, fill=tk.X)

        # botão Retângulo
        botao_retangulo = tk.Button(
            self.frame,
            text="Retângulo",
            command=lambda: selecionar_ferramenta("retangulo"),
        )
        botao_retangulo.pack(side=tk.LEFT, padx=4, pady=4)

        # botão Oval
        botao_oval = tk.Button(
            self.frame,
            text="Oval",
            command=lambda: selecionar_ferramenta("oval"),
        )
        botao_oval.pack(side=tk.LEFT, padx=4, pady=4)

        # botão Círculo
        botao_circulo = tk.Button(
            self.frame,
            text="Círculo",
            command=lambda: selecionar_ferramenta("circulo"),
        )
        botao_circulo.pack(side=tk.LEFT, padx=4, pady=4)