"""Figura círculo."""

from __future__ import annotations

from dataclasses import dataclass

from paint.modelo.figura import Figura

class Circulo(Figura):
    def __init__(self, x: int, y: int, raio: int, cor_contorno: str = "black", cor_preenchimento: str = ""):
        super().__init__()
        self.x = x
        self.y = y
        self.raio = raio
        self.cor_contorno = cor_contorno
        self.cor_preenchimento = cor_preenchimento

    def desenhar(self, canvas):
        # Para desenhar um círculo, calculamos os 4 cantos a partir do centro (x,y) e do raio
        x1 = self.x - self.raio
        y1 = self.y - self.raio
        x2 = self.x + self.raio
        y2 = self.y + self.raio
        
        canvas.create_oval(
            x1, y1, x2, y2,
            outline=self.cor_contorno,
            fill=self.cor_preenchimento
        )
