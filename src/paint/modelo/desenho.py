"""Coleção de figuras do documento aberto."""

from __future__ import annotations

from dataclasses import dataclass, field

from paint.modelo.figura import Figura


@dataclass
class Desenho:
	figuras: list[Figura] = field(default_factory=list)

	def adicionar(self, figura: Figura) -> None:
		self.figuras.append(figura)

	def limpar(self) -> None:
		self.figuras.clear()
