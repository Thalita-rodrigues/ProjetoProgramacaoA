"""Figura círculo."""

from __future__ import annotations

from dataclasses import dataclass

from paint.modelo.figura import Figura


@dataclass
class Circulo(Figura):
	x: int = 0
	y: int = 0
	raio: int = 0

	def to_dict(self) -> dict:
		return {
			"tipo": "circulo",
			"contorno": self.contorno,
			"preenchimento": self.preenchimento,
			"x": self.x,
			"y": self.y,
			"raio": self.raio,
		}
