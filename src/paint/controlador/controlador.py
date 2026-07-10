"""Controlador principal da aplicação."""

from __future__ import annotations

from paint.modelo.arquivo import Arquivo
from paint.modelo.desenho import Desenho


class Controlador:
	def __init__(self) -> None:
		self.desenho = Desenho()
		self.arquivo = Arquivo()
