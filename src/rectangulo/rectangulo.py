
class Rectangulo:
    def __init__(self, lado: float, altura: float):
        if lado <= 0 or altura <= 0:
            raise ValueError("Los lados deben ser mayores que cero")
        self.lado = lado
        self.altura = altura

    def calc_area(self) -> float:
        return self.lado * self.altura
