"""Canvas de desenho."""

from __future__ import annotations

import tkinter as tk

from paint.modelo.retangulo import Retangulo


class CanvasView:
	def __init__(self, master: tk.Misc, controlador) -> None:
		self.controlador = controlador
		self.canvas = tk.Canvas(master, bg="white")
		self.canvas.pack(fill=tk.BOTH, expand=True)
		self._preview_id = None

		self.canvas.bind("<Button-1>", self._iniciar_desenho)
		self.canvas.bind("<B1-Motion>", self._atualizar_previa)
		self.canvas.bind("<ButtonRelease-1>", self._finalizar_desenho)

	def _iniciar_desenho(self, event) -> None:
		self.controlador.iniciar_desenho(event.x, event.y)

	def _atualizar_previa(self, event) -> None:
		if self.controlador.ferramenta_atual != "retangulo":
			return

		if self._preview_id is not None:
			self.canvas.delete(self._preview_id)

		self._preview_id = self.canvas.create_rectangle(
			self.controlador._inicio_x,
			self.controlador._inicio_y,
			event.x,
			event.y,
			outline="gray",
			dash=(4, 2),
		)

	def _finalizar_desenho(self, event) -> None:
		if self._preview_id is not None:
			self.canvas.delete(self._preview_id)
			self._preview_id = None

		figura = self.controlador.finalizar_desenho(event.x, event.y)
		if isinstance(figura, Retangulo):
			self.desenhar_tudo()

	def desenhar_tudo(self) -> None:
		self.canvas.delete("all")
		for figura in self.controlador.desenho.figuras:
			if isinstance(figura, Retangulo):
				self.canvas.create_rectangle(
					figura.x1,
					figura.y1,
					figura.x2,
					figura.y2,
					outline=figura.contorno,
					fill=figura.preenchimento,
				)
