#!/usr/bin/env python3
import sys

categoria_atual = None
total = 0.0

for linha in sys.stdin:
    linha = linha.strip()
    if not linha:
        continue

    try:
        categoria, valor = linha.split("\t", 1)
        valor = float(valor)
    except ValueError:
        continue

    if categoria_atual is None:
        categoria_atual = categoria

    if categoria == categoria_atual:
        total += valor
    else:
        print(f"{categoria_atual}\t{total:.2f}")
        categoria_atual = categoria
        total = valor

if categoria_atual is not None:
    print(f"{categoria_atual}\t{total:.2f}")
