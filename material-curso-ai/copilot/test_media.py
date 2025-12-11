import pytest
from media import calcular_media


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
