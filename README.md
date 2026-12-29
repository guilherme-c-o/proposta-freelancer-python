# Proposta de serviço freelancer com dados fixos

## Objetivo

Programa em Python que gera a proposta de um serviço freelancer usando apenas dados fixos escritos em variáveis no próprio código: nome do cliente, serviço, valor da hora, horas previstas e percentual de desconto. Nenhum dado é digitado por quem executa o programa.

O programa calcula:

- **Subtotal** — valor da hora × horas previstas
- **Valor do desconto** — subtotal × percentual de desconto
- **Total final** — subtotal − valor do desconto
- **Sinal de entrada (50%)** — total final × 0.5

## Como executar

Com o Python instalado, na pasta do projeto, execute:

```bash
python proposta-freelancer.py
```

## Exemplo de saída

```
cliente: João da Silva
Serviço: consertar a impressora
Valor do Serviço: 250.0
Valor do desconto: 25.0
Valor com Desconto: 225.0
Valor de Entrada: 112.5
```

## O que foi aprendido

- Guardar dados em variáveis, usando os tipos texto (`str`), inteiro (`int`) e decimal (`float`).
- Fazer cálculos em sequência com operadores aritméticos (`*`, `-`) e mostrar o resultado com `print`.
