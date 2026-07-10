"""Canvas de desenho."""

from __future__ import annotations

import tkinter as tk


class CanvasView:
	def __init__(self, master: tk.Misc) -> None:
		self.canvas = tk.Canvas(master, bg="white")
		self.canvas.pack(fill=tk.BOTH, expand=True)
