"""Figura polígono."""

from __future__ import annotations

from dataclasses import dataclass, field

from paint.modelo.figura import Figura


@dataclass
class Poligono(Figura):
	pontos: list[tuple[int, int]] = field(default_factory=list)

	def to_dict(self) -> dict:
		return {
			"tipo": "poligono",
			"contorno": self.contorno,
			"preenchimento": self.preenchimento,
			"pontos": self.pontos,
		}
