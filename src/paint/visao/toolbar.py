"""Barra de ferramentas."""
import tkinter as tk
from tkinter import colorchooser

class Toolbar:
    def __init__(
        self, 
        master: tk.Misc, 
        selecionar_ferramenta, 
        selecionar_cor_contorno, 
        selecionar_cor_preenchimento
    ) -> None:

        # cria a barra superior
        self.frame = tk.Frame(master, bd=1, relief=tk.RAISED)
        self.frame.pack(side=tk.TOP, fill=tk.X)

        # botão Retângulo
        botao_retangulo = tk.Button(
            self.frame,
            text="Retângulo",
            command=lambda: selecionar_ferramenta("retangulo"),
        )
        botao_retangulo.pack(side=tk.LEFT, padx=4, pady=4)

        # botão Oval
        botao_oval = tk.Button(
            self.frame,
            text="Oval",
            command=lambda: selecionar_ferramenta("oval"),
        )
        botao_oval.pack(side=tk.LEFT, padx=4, pady=4)

        # botão Círculo
        botao_circulo = tk.Button(
            self.frame,
            text="Círculo",
            command=lambda: selecionar_ferramenta("circulo"),
        )
        botao_circulo.pack(side=tk.LEFT, padx=4, pady=4)

        # --- SEPARADOR VISUAL ---
        tk.Label(self.frame, text=" | ").pack(side=tk.LEFT)

        # --- BOTÕES DE COR ---
        def escolher_contorno():
            # Abre a paleta de cores e pega o código da cor escolhida
            cor = colorchooser.askcolor(title="Cor do Contorno")[1]
            if cor:
                selecionar_cor_contorno(cor)

        botao_contorno = tk.Button(
            self.frame,
            text="Cor Contorno",
            command=escolher_contorno,
        )
        botao_contorno.pack(side=tk.LEFT, padx=4, pady=4)

        def escolher_preenchimento():
            # Abre a paleta de cores e pega o código da cor escolhida
            cor = colorchooser.askcolor(title="Cor do Preenchimento")[1]
            if cor:
                selecionar_cor_preenchimento(cor)

        botao_preenchimento = tk.Button(
            self.frame,
            text="Cor Preenchimento",
            command=escolher_preenchimento,
        )
        botao_preenchimento.pack(side=tk.LEFT, padx=4, pady=4)

        # Botão para deixar a figura vazada (transparente)
        botao_sem_preenchimento = tk.Button(
            self.frame,
            text="Sem Preenchimento",
            command=lambda: selecionar_cor_preenchimento(""),
        )
        botao_sem_preenchimento.pack(side=tk.LEFT, padx=4, pady=4)