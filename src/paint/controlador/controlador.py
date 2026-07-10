from __future__ import annotations
"""Controlador principal da aplicação."""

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
        
        # Novas variáveis para guardar as cores escolhidas pelo usuário
        self.cor_contorno_atual = "black"
        self.cor_preenchimento_atual = "" # Vazio significa transparente

    def selecionar_ferramenta(self, ferramenta: str) -> None:
        self.ferramenta_atual = ferramenta

    # Novos métodos para o programa mudar a cor
    def selecionar_cor_contorno(self, cor: str) -> None:
        self.cor_contorno_atual = cor

    def selecionar_cor_preenchimento(self, cor: str) -> None:
        self.cor_preenchimento_atual = cor

    def iniciar_desenho(self, x: int, y: int) -> None:
        self._inicio_x = x
        self._inicio_y = y

    def finalizar_desenho(self, x: int, y: int):
        # Verifica qual ferramenta o usuário escolheu e repassa as cores
        if self.ferramenta_atual == "retangulo":
            figura = Retangulo(
                x1=self._inicio_x,
                y1=self._inicio_y,
                x2=x,
                y2=y,
                cor_contorno=self.cor_contorno_atual,
                cor_preenchimento=self.cor_preenchimento_atual
            )
        elif self.ferramenta_atual == "oval":
            figura = Oval(
                x1=self._inicio_x,
                y1=self._inicio_y,
                x2=x,
                y2=y,
                cor_contorno=self.cor_contorno_atual,
                cor_preenchimento=self.cor_preenchimento_atual
            )
        elif self.ferramenta_atual == "circulo":
            raio = abs(x - self._inicio_x)
            figura = Circulo(
                x=self._inicio_x,
                y=self._inicio_y,
                raio=raio,
                cor_contorno=self.cor_contorno_atual,
                cor_preenchimento=self.cor_preenchimento_atual
            )
        else:
            return None

        self.desenho.adicionar(figura)
        return figura