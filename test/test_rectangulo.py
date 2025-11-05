import unittest
from src.rectangulo.rectangulo import Rectangulo

class Test_Rectangulo(unittest.TestCase):

    def test_crear_rectangulo(self):    
        r = Rectangulo(4, 8)
        self.assertEqual(r.lado, 4)
        self.assertEqual(r.altura, 8)

    def test_calc_area(self) -> None:
        r = Rectangulo(4, 8)
        area = r.calc_area()
        self.assertGreater(area, 0)
        self.assertEqual(r.calc_area(), 32)
        

    def test_valores_invalidos(self):
        with self.assertRaises(ValueError):
            Rectangulo(0, 5)
        with self.assertRaises(ValueError):
            Rectangulo(-3, 4)
        with self.assertRaises(ValueError):
            Rectangulo(2, -1)