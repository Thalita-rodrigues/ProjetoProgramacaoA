"""Barra de ferramentas."""

from __future__ import annotations

import tkinter as tk


class Toolbar:
	def __init__(self, master: tk.Misc, selecionar_ferramenta) -> None:
		self.frame = tk.Frame(master, bd=1, relief=tk.RAISED)
		self.frame.pack(side=tk.TOP, fill=tk.X)

		botao_retangulo = tk.Button(
			self.frame,
			text="Retângulo",
			command=lambda: selecionar_ferramenta("retangulo"),
		)
		botao_retangulo.pack(side=tk.LEFT, padx=4, pady=4)
