"""Persistência de desenhos em JSON."""

from __future__ import annotations

import json
from pathlib import Path

from paint.modelo.desenho import Desenho


class Arquivo:
	def salvar(self, desenho: Desenho, caminho: str | Path) -> None:
		path = Path(caminho)
		path.parent.mkdir(parents=True, exist_ok=True)
		dados = [figura.to_dict() for figura in desenho.figuras]
		path.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")

	def abrir(self, caminho: str | Path) -> Desenho:
		path = Path(caminho)
		desenho = Desenho()
		if not path.exists():
			return desenho
		path.read_text(encoding="utf-8")
		return desenho
