"""Figura retângulo."""

from __future__ import annotations

from dataclasses import dataclass

from paint.modelo.figura import Figura


@dataclass
class Retangulo(Figura):
	x1: int = 0
	y1: int = 0
	x2: int = 0
	y2: int = 0

	def to_dict(self) -> dict:
		return {
			"tipo": "retangulo",
			"contorno": self.contorno,
			"preenchimento": self.preenchimento,
			"x1": self.x1,
			"y1": self.y1,
			"x2": self.x2,
			"y2": self.y2,
		}
