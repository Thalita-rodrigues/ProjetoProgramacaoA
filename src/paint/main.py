"""Ponto de entrada do aplicativo de desenho."""

from __future__ import annotations

import sys
from pathlib import Path


if __package__ in {None, ""}:
	sys.path.append(str(Path(__file__).resolve().parents[1]))

from paint.visao.janela import Janela


def main() -> None:
	janela = Janela()
	janela.executar()


if __name__ == "__main__":
	main()
