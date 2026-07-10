"""Definição base das figuras do desenho."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Figura(ABC):
	contorno: str = "black"
	preenchimento: str = ""

	@abstractmethod
	def to_dict(self) -> dict:
		raise NotImplementedError
