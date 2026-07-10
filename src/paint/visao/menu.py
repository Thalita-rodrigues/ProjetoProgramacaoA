"""Menu principal da aplicação."""

from __future__ import annotations

import tkinter as tk


class MenuApp:
	def __init__(self, master: tk.Misc) -> None:
		self.master = master
		self.menu = tk.Menu(master)
		master.config(menu=self.menu)
