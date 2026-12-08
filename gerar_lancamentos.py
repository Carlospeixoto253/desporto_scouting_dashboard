#!/usr/bin/env python3
"""
Script: gerar_lancamentos.py

Objetivo:
    Gerar dados de lançamentos (arremessos) simulados para cada atleta.
    Cada lançamento tem coordenadas (x, y) na quadra e um resultado.

Coordenadas (baseados em meia quadra):
    - Eixo X: esquerda (-25 metros) a direita (25 metros)
    - Eixo Y: fora (10 metros) até dentro (0 metros, perto do cesto)
    - Cesto está em Y = 0, centro em X = 0
"""

import json
import random

# Arquivos
ARQ_ORIGEM = 'data/atletas.json'
ARQ_DESTINO = 'data/atletas.json'

def gerar_lancamentos(num_atletas: int = None, num_por_atleta_min: int = 30, num_por_atleta_max: int = 50):
    """
    Gera coordenadas de lançamentos para os atletas.
    """
    # Carregar dados existentes
    with open(ARQ_ORIGEM, 'r', encoding='utf-8') as f:
        atletas = json.load(f)

    if num_atletas:
        atletas = atletas[:num_atletas]

    total_lancamentos = 0
    for atleta in atletas:
        n_lancamentos = random.randint(num_por_atleta_min, num_por_atleta_max)
        atleta['lancamentos'] = []

        for _ in range(n_lancamentos):
            # Coordenadas aleatórias (baseadas numa meia quadra típica)
            x = random.uniform(-25, 25)  # Horizontal
            y = random.uniform(-2, 10)   # Vertical (negativo = dentro do cesto)

            # Probabilidade de cesto baseada na proximidade e técnica do atleta
            tecnica = atleta.get('tecnica', 50)  # valor de 0-100
            distancia = abs(x) + abs(y)  # distância total aproximada ao cesto

            # Quanto mais perto, maior a taxa de acerto; quanto maior a técnica, maior a taxa de acerto
            chance_cesto = tecnica * 0.7 - (distancia - 8) * 2

            # Normalizar entre 0 e 100
            chance_cesto = max(0, min(100, chance_cesto + random.uniform(-10, 10)))

            resultado = 'cesto' if random.random() * 100 <= chance_cesto else 'falhou'

            atleta['lancamentos'].append({
                'x': round(x, 2),
                'y': round(y, 2),
                'resultado': resultado
            })
            total_lancamentos += 1

    # Guardar
    with open(ARQ_DESTINO, 'w', encoding='utf-8') as f:
        json.dump(atletas, f, indent=2, ensure_ascii=False)

    print(f"✅ {len(atletas)} atletas atualizados com {total_lancamentos} lançamentos simulados.")
    return atletas


if __name__ == "__main__":
    gerar_lancamentos()