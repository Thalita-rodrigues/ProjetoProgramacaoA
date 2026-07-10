"""Canvas de desenho."""

from __future__ import annotations
import tkinter as tk

class CanvasView:
    def __init__(self, master: tk.Misc, controlador) -> None:
        self.controlador = controlador
        self.canvas = tk.Canvas(master, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self._preview_id = None

        self.canvas.bind("<Button-1>", self._iniciar_desenho)
        self.canvas.bind("<B1-Motion>", self._atualizar_previa)
        self.canvas.bind("<ButtonRelease-1>", self._finalizar_desenho)

    def _iniciar_desenho(self, event) -> None:
        self.controlador.iniciar_desenho(event.x, event.y)

    def _atualizar_previa(self, event) -> None:
        # Apaga a linha pontilhada anterior
        if self._preview_id is not None:
            self.canvas.delete(self._preview_id)

        ferramenta = self.controlador.ferramenta_atual
        inicio_x = self.controlador._inicio_x
        inicio_y = self.controlador._inicio_y

        # Cria a linha pontilhada baseada na ferramenta escolhida
        if ferramenta == "retangulo":
            self._preview_id = self.canvas.create_rectangle(
                inicio_x, inicio_y, event.x, event.y, outline="gray", dash=(4, 2)
            )
        elif ferramenta == "oval":
            self._preview_id = self.canvas.create_oval(
                inicio_x, inicio_y, event.x, event.y, outline="gray", dash=(4, 2)
            )
        elif ferramenta == "circulo":
            raio = abs(event.x - inicio_x)
            self._preview_id = self.canvas.create_oval(
                inicio_x - raio, inicio_y - raio, inicio_x + raio, inicio_y + raio, outline="gray", dash=(4, 2)
            )

    def _finalizar_desenho(self, event) -> None:
        # Apaga o pontilhado temporário
        if self._preview_id is not None:
            self.canvas.delete(self._preview_id)
            self._preview_id = None

        # Salva a figura definitiva
        figura = self.controlador.finalizar_desenho(event.x, event.y)
        
        # Se uma figura foi criada, atualiza a tela
        if figura is not None:
            self.desenhar_tudo()

    def desenhar_tudo(self) -> None:
        # Limpa o quadro branco
        self.canvas.delete("all")
        
        # Pede para cada figura salva na memória se desenhar na tela
        for figura in self.controlador.desenho.figuras:
            figura.desenhar(self.canvas)