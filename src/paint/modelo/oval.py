"""Figura oval."""

from __future__ import annotations

from dataclasses import dataclass

from paint.modelo.figura import Figura

class Oval(Figura):
    def __init__(self, x1: int, y1: int, x2: int, y2: int, cor_contorno: str = "black", cor_preenchimento: str = ""):
        super().__init__()
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.cor_contorno = cor_contorno
        self.cor_preenchimento = cor_preenchimento

    def desenhar(self, canvas):
        # O Tkinter usa as coordenadas do retângulo imaginário ao redor da oval
        canvas.create_oval(
            self.x1, self.y1, self.x2, self.y2,
            outline=self.cor_contorno,
            fill=self.cor_preenchimento
        )