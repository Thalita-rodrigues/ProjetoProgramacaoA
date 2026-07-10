"""Barra de ferramentas."""

from __future__ import annotations

import tkinter as tk


class Toolbar:
	def __init__(self, master: tk.Misc) -> None:
		self.frame = tk.Frame(master, bd=1, relief=tk.RAISED)
		self.frame.pack(side=tk.TOP, fill=tk.X)
