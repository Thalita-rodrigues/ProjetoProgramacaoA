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
        
        # Agora passamos os comandos de ferramentas E de cores para a Toolbar
        self.toolbar = Toolbar(
            self.root, 
            self.controlador.selecionar_ferramenta,
            self.controlador.selecionar_cor_contorno,
            self.controlador.selecionar_cor_preenchimento
        )
        
        self.canvas = CanvasView(self.root, self.controlador)
        self.menu = MenuApp(self.root)

    def executar(self) -> None:
        self.root.mainloop()