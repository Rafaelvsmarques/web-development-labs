import unittest
from calculadora import calcular
from conversor import converter
from notas import avaliar

class CalculadoraTest(unittest.TestCase):
    def test_operacoes(self):
        for op, expected in [("+", 8), ("-", 4), ("*", 12), ("/", 3)]:
            with self.subTest(op=op):
                self.assertEqual(calcular(6, op, 2), expected)

    def test_divisao_zero(self):
        with self.assertRaises(ValueError):
            calcular(8, "/", 0)

    def test_operador_invalido(self):
        with self.assertRaises(ValueError):
            calcular(1, "%", 2)

    def test_nao_finito(self):
        with self.assertRaises(ValueError):
            calcular(float("nan"), "+", 2)

class ConversorTest(unittest.TestCase):
    def test_temperatura(self):
        self.assertAlmostEqual(converter(0, "c-f"), 32)
        self.assertAlmostEqual(converter(212, "f-c"), 100)

    def test_comprimento(self):
        self.assertEqual(converter(2.5, "km-m"), 2500)
        self.assertEqual(converter(500, "m-km"), 0.5)

    def test_limites(self):
        for valor, tipo in [(-1, "km-m"), (-274, "c-f"), (-460, "f-c"), (1, "x"), (float("inf"), "m-km")]:
            with self.subTest(valor=valor, tipo=tipo), self.assertRaises(ValueError):
                converter(valor, tipo)

class NotasTest(unittest.TestCase):
    def test_situacoes(self):
        self.assertEqual(avaliar([6, 8]), (7, "Aprovado"))
        self.assertEqual(avaliar([4, 6]), (5, "Recuperação"))
        self.assertEqual(avaliar([2, 4]), (3, "Reforço"))

    def test_limites(self):
        self.assertEqual(avaliar([0, 10]), (5, "Recuperação"))

    def test_invalidas(self):
        for notas in ([], [-1], [11], [float("nan")]):
            with self.subTest(notas=notas), self.assertRaises(ValueError):
                avaliar(notas)

if __name__ == "__main__":
    unittest.main()
