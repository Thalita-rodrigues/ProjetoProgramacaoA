"""Janela principal da aplicação."""

from __future__ import annotations

import tkinter as tk

from paint.controlador.controlador import Controlador
from paint.visao.canvas_view import CanvasView
from paint.visao.menu import MenuApp
from paint.visao.toolbar import Toolbar


class Janela:
	def __init__(self) -> None:
		self.controlador = Controlador()
		self.root = tk.Tk()
		self.root.title("Paint - Projeto de Programação A")
		self.root.geometry("700x700")
		self.toolbar = Toolbar(self.root, self.controlador.selecionar_ferramenta)
		self.canvas = CanvasView(self.root, self.controlador)
		self.menu = MenuApp(self.root)

	def executar(self) -> None:
		self.root.mainloop()
