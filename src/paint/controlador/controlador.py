"""Controlador principal da aplicação."""

from __future__ import annotations

from paint.modelo.arquivo import Arquivo
from paint.modelo.desenho import Desenho
from paint.modelo.retangulo import Retangulo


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

	def finalizar_desenho(self, x: int, y: int) -> Retangulo | None:
		if self.ferramenta_atual != "retangulo":
			return None

		retangulo = Retangulo(
			x1=self._inicio_x,
			y1=self._inicio_y,
			x2=x,
			y2=y,
		)
		self.desenho.adicionar(retangulo)
		return retangulo
