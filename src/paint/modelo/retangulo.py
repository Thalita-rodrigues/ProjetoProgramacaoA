from paint.modelo.figura import Figura
#modelo retângulo
class Retangulo(Figura):
    def __init__(self, x1: int, y1: int, x2: int, y2: int, cor_contorno: str = "black", cor_preenchimento: str = ""):
        super().__init__()
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.cor_contorno = cor_contorno
        self.cor_preenchimento = cor_preenchimento

    def desenhar(self, canvas):
        canvas.create_rectangle(
            self.x1, self.y1, self.x2, self.y2,
            outline=self.cor_contorno,
            fill=self.cor_preenchimento
        )

    def to_dict(self) -> dict:
        return {
            "tipo": "retangulo",
            "x1": self.x1,
            "y1": self.y1,
            "x2": self.x2,
            "y2": self.y2,
            "cor_contorno": self.cor_contorno,
            "cor_preenchimento": self.cor_preenchimento
        }