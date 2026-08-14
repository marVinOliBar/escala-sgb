# escala-sgb

Sistema de escala de serviço do 1º Subgrupamento de Bombeiros (13º GB).

## Dados

Este repositorio e publico e **nunca** contem dado real.

Todo militar, RE, nome de guerra e posto que aparece em codigo, teste,
fixture ou script de carga e **ficticio**. Sem excecao, em nenhuma
circunstancia, nem temporariamente.

Dado real, se algum dia existir, vive apenas no Postgres em producao,
alcancado pela `DATABASE_URL` do `.env` — que esta no `.gitignore`.

Motivo: o que entra no historico do Git nao sai. Apagar a linha do
arquivo nao apaga o commit.

## Pergunta que o sistema responde

Quem esta de servico no posto P no dia D?

## Decisao central de modelagem

A escala nao e armazenada dia a dia. Cada prontidao tem uma **data-ancora**
— um dia em que ela comprovadamente estava de servico. Qualquer data se
resolve por aritmetica sobre o ciclo 24x48.

Sobre essa base gerada, a tabela `alteracao` sobrepoe os desvios
(afastamento, troca, substituicao). A resposta final e sempre:

    base gerada  -  alteracoes do periodo

## Regra de arquitetura

`src/dominio/` nao importa nada de `src/repositorio/`. Nunca.
A regra do 24x48 roda sem banco ligado.

    dominio      regra pura, sem I/O
    repositorio  acesso ao Postgres
    servicos     orquestra e devolve (True, dado) / (False, erro)

## Rodando

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env
    pytest

## Divida tecnica conhecida

A data-ancora e unica por prontidao. Se a instituicao virar a escala,
a ancora passa a mentir para o passado. Solucao futura: versionar a
ancora por vigencia.
