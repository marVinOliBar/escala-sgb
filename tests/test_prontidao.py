from datetime import date

from src.dominio.prontidao import prontidao_de_servico

import pytest

ANCORAS = {
    "amarela": date(2026, 1, 1),
    "azul": date(2026, 1, 2),
    "verde": date(2026, 1, 3),
}


def test_dia_da_propria_ancora():
    assert prontidao_de_servico(date(2026, 1, 1), ANCORAS) == "amarela"


def test_tres_dias_depois_repete():
    assert prontidao_de_servico(date(2026, 1, 4), ANCORAS) == "amarela"


def test_data_anterior_a_ancora():
    # 29/12/2025 e tres dias antes de 01/01/2026
    assert prontidao_de_servico(date(2025, 12, 29), ANCORAS) == "amarela"


def test_virada_de_ano():
    assert prontidao_de_servico(date(2025, 12, 31), ANCORAS) == "verde"

def teste_sem_ancoras():
    with pytest.raises(ValueError):
        prontidao_de_servico(date(2026, 1, 1), {})