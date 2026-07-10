"""Controlador principal da aplicação."""

from __future__ import annotations

from paint.modelo.arquivo import Arquivo
from paint.modelo.desenho import Desenho
from paint.modelo.retangulo import Retangulo

from paint.modelo.oval import Oval
from paint.modelo.circulo import Circulo

class Controlador:
    def __init__(self) -> None:
        self.desenho = Desenho()
        self.arquivo = Arquivo()
        self.ferramenta_atual = "retangulo"
        self._inicio_x = 0
        self._inicio_y = 0

    def selecionar_ferramenta(self, ferramenta: str) -> None:
        self.ferramenta_atual = ferramenta

    def iniciar_desenho(self, x: int, y: int) -> None:
        self._inicio_x = x
        self._inicio_y = y

    def finalizar_desenho(self, x: int, y: int):
        # verifica qual ferramenta o usuário escolheu
        if self.ferramenta_atual == "retangulo":
            figura = Retangulo(
                x1=self._inicio_x,
                y1=self._inicio_y,
                x2=x,
                y2=y,
            )
        elif self.ferramenta_atual == "oval":
            # o oval usa as mesmas coordenadas do retângulo
            figura = Oval(
                x1=self._inicio_x,
                y1=self._inicio_y,
                x2=x,
                y2=y,
            )
        elif self.ferramenta_atual == "circulo":
            # calcula um raio simples usando a distância horizontal
            raio = abs(x - self._inicio_x)
            figura = Circulo(
                x=self._inicio_x,
                y=self._inicio_y,
                raio=raio,
            )
        else:
            return None

        self.desenho.adicionar(figura)
        return figura