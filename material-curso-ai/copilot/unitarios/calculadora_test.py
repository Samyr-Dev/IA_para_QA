import pytest
from ..media import calcular_media
from math import pi, cos as math_cos, sin as math_sin, sqrt as math_sqrt, pow as math_pow
from .calculadora import Calculator


def test_calcular_media_lista_vazia():
    assert calcular_media([]) == 0


def test_calcular_media_lista_um_elemento():
    assert calcular_media([5]) == 5.0


def test_calcular_media_lista_numeros_positivos():
    assert calcular_media([1, 2, 3, 4, 5]) == 3.0


def test_calcular_media_lista_com_floats():
    assert calcular_media([1.5, 2.5, 3.5]) == 2.5


def test_calcular_media_lista_com_negativos():
    assert calcular_media([-1, -2, -3]) == -2.0


def test_calcular_media_lista_mista():
    assert calcular_media([1, -2, 3.5, 0]) == 0.625


def test_calculadora_add():
    calc = Calculator()
    assert calc.add(2, 3) == 5
    assert calc.add(-1, 1) == 0
    assert calc.add(0, 0) == 0


def test_calculadora_sub():
    calc = Calculator()
    assert calc.sub(5, 3) == 2
    assert calc.sub(1, 1) == 0
    assert calc.sub(0, 5) == -5


def test_calculadora_mul():
    calc = Calculator()
    assert calc.mul(2, 3) == 6
    assert calc.mul(-2, 3) == -6
    assert calc.mul(0, 5) == 0


def test_calculadora_div():
    calc = Calculator()
    assert calc.div(6, 3) == 2
    assert calc.div(5, 2) == 2.5
    assert calc.div(-6, 3) == -2


def test_calculadora_div_by_zero():
    calc = Calculator()
    with pytest.raises(ZeroDivisionError):
        calc.div(5, 0)


def test_calculadora_pow():
    calc = Calculator()
    assert calc.pow(2, 3) == 8
    assert calc.pow(5, 0) == 1
    assert calc.pow(4, 0.5) == 2


def test_calculadora_sqrt():
    calc = Calculator()
    assert calc.sqrt(4) == 2
    assert calc.sqrt(9) == 3
    assert calc.sqrt(0) == 0


def test_calculadora_sqrt_negative():
    calc = Calculator()
    with pytest.raises(ValueError):
        calc.sqrt(-1)


def test_calculadora_sin():
    calc = Calculator()
    assert calc.sin(0) == pytest.approx(0.0)
    assert calc.sin(pi / 2) == pytest.approx(1.0)
    assert calc.sin(pi) == pytest.approx(0.0, abs=1e-15)


def test_calculadora_cos_zero():
    calc = Calculator()
    assert calc.cos(0) == pytest.approx(1.0)


def test_calculadora_cos_pi():
    calc = Calculator()
    assert calc.cos(pi) == pytest.approx(-1.0)


def test_calculadora_cos_pi_over_2():
    calc = Calculator()
    assert calc.cos(pi / 2) == pytest.approx(0.0, abs=1e-9)


@pytest.mark.parametrize("val", [0, 0.1, -0.5, 3.14, pi / 3, 1e6])
def test_calculadora_cos_matches_math_many(val):
    calc = Calculator()
    assert calc.cos(val) == pytest.approx(math_cos(val), abs=1e-12)


def test_calculadora_cos_even_function():
    calc = Calculator()
    for v in [0, 0.3, 1.0, pi / 4, -2.1]:
        assert calc.cos(-v) == pytest.approx(calc.cos(v))


def test_calculadora_cos_periodicity_2pi():
    calc = Calculator()
    for v in [0, 0.5, -1.0, pi / 7]:
        assert calc.cos(v + 2 * pi) == pytest.approx(calc.cos(v), abs=1e-12)


def test_calculadora_sin_cos_identity():
    calc = Calculator()
    for v in [0, 0.3, 1.2, -2.3, pi / 6]:
        assert calc.sin(v) ** 2 + \
            calc.cos(v) ** 2 == pytest.approx(1.0, abs=1e-12)


def test_calculadora_cos_non_numeric_raises():
    calc = Calculator()
    with pytest.raises(TypeError):
        calc.cos("not a number")


def test_calculadora_sin_non_numeric_raises():
    calc = Calculator()
    with pytest.raises(TypeError):
        calc.sin("not a number")
