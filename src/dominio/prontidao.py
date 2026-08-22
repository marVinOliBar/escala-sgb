"""
Regra pura do ciclo 24x48. Nao importa banco. Nao faz I/O.
"""

from datetime import date

CICLO = 3


def prontidao_de_servico(dia: date, ancoras: dict[str, date]) -> str:
    """
    MODELAGEM PENDENTE - preencher antes de implementar.

    FAZ: recebe dois argumentos, calcula com base nos dados aconras qual a prontidao de serviço e retorna a cor da prontidao para o usuario
    ENTRADA: dois argumentos: o primeiro 'dia' (date) e o segundo 'ancoras' (dict) com chave (str) e valor (date)
    SAIDA: variavel resultado (str)
    REGRA:
    . a função recebe os argumentos
    . cria a variável resultado e atribui string vazio
    . para cada cor, data em ancoras:
    .. calcula (dia − ancoras['azul']) % CICLO == 0 e atribui para a variavel resto
    .. verifica se resto == 0
    ...atribui a resultado a variavel cor
    . retorna o resultado
    EXCECAO: levanta ValueError quando nenhuma cor bate.
    """
    for cor, data in ancoras.items():
        resto = (dia - data).days % CICLO
        if resto == 0:
            return cor
    raise ValueError(f"dia não encontrado: {dia}")
