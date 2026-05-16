from calculadora import calcula_media, situacao
import pytest


def test_media_simples():
    # ARRANGE
    n1, n2, n3 = 8.0, 7.0, 9.0

    # ACT
    resultado = calcula_media(n1, n2, n3)

    # ASSERT
    assert resultado == 8.25


def test_aluno_aprovado():
    assert situacao(7.0) == "aprovado"
    assert situacao(8.5) == "aprovado"
    assert situacao(10.0) == "aprovado"


def test_aluno_em_recuperacao():
    assert situacao(4.0) == "recuperacao"
    assert situacao(6.9) == "recuperacao"


def test_aluno_reprovado():
    assert situacao(3.9) == "reprovado"