"""Controlador para abrir e salvar desenhos."""

from __future__ import annotations

from paint.controlador.controlador import Controlador


class ControladorArquivo:
	def __init__(self, controlador: Controlador) -> None:
		self.controlador = controlador
