#!/usr/bin/env python3
"""
Gerador de Atletas - Cria 90 atletas para scouting

Este script gera 90 atletas com dados realisticos, incluindo:
- 10 goleiros (2x mais importantes no adaptado)
- 12 pivôs (pivôs são essenciais no adaptado)
- 14 laterais direitos
- 14 laterais esquerdos
- 12 armadores
- 12 extremos direitos
- 12 extremos esquerdos
- 4 centroavantes

Total: 90 atletas
"""

import json
import random

# Nomes reais de atletas de basquetebol adaptado (ou genéricos)
NOMES_MASCULINOS = [
    "Ricardo Silva", "João Souza", "Lucas Mendes", "Filipe Costa", "André Pereira",
    "Bruno Almeida", "Pedro Rocha", "Tiago Neves", "Matheus Oliveira", "Gabriel Ferreira",
    "Carlos Daniel", "Diego Ramos", "Felipe Torres", "Gustavo Lima", "Hugo Costa",
    "Igor Souza", "João Pedro", "Leonardo Alves", "Marcos Aurélio", "Nicolas Duarte",
    "Otávio Rocha", "Paulo Henrique", "Roberto Mendes", "Samuel Dias", "Thiago Vidal",
    "Vicente Lima", "William Ferreira", "Yuri Santos", "Zachary Rocha", "André Lira",
    "Eduardo Pinto", "Feliciano Costa", "Gustavino Silva", "Henrique Nunes", "Igor Luz",
    "Joaquim Silva", "Keno Pereira", "Luís Miguel", "Mateus Costa", "Nelson Lima"
]

POSICOES = {
    "Goleiro": 10,
    "Pivô": 12,
    "Lateral Direito": 14,
    "Lateral Esquerdo": 14,
    "Armador": 12,
    "Extremo Direito": 12,
    "Extremo Esquerdo": 12,
    "Centroavante": 4
}

def gerar_atleta(codigo, nome, posicao):
    """Gera um atleta com atributos realisticos baseados na posição"""

    # Atributos base por posição (agora com precisao no final)
    if posicao == "Goleiro":
        base = [71, 88, 89, 91, 85, 88, 75]  # [vel, for, res, tat, tec, abe, prec]
    elif posicao == "Pivô":
        base = [55, 96, 94, 84, 76, 76, 85]  # Pivôs costumam ter boa precisão perto da cesta
    elif posicao == "Lateral Direito":
        base = [83, 81, 85, 88, 83, 89, 82]
    elif posicao == "Lateral Esquerdo":
        base = [83, 79, 83, 86, 85, 91, 82]
    elif posicao == "Armador":
        base = [80, 76, 85, 93, 90, 86, 88]  # Armadores excelente precisão/técnica
    elif posicao == "Extremo Direito":
        base = [84, 73, 83, 87, 85, 94, 86]
    elif posicao == "Extremo Esquerdo":
        base = [84, 75, 82, 86, 86, 93, 86]
    else:  # Centroavante
        base = [68, 97, 91, 81, 81, 81, 90]  # Centroavante focado em finalizar

    # Gera atributos com variação
    atributos = {}
    atributos['velocidade'] = max(40, min(100, base[0] + random.randint(-8, 8)))
    atributos['forca'] = max(40, min(100, base[1] + random.randint(-5, 5)))
    atributos['resistencia'] = max(40, min(100, base[2] + random.randint(-5, 5)))
    atributos['tatico'] = max(40, min(100, base[3] + random.randint(-5, 5)))
    atributos['tecnica'] = max(40, min(100, base[4] + random.randint(-5, 5)))
    atributos['aberta'] = max(40, min(100, base[5] + random.randint(-5, 5)))
    atributos['precisao'] = max(40, min(100, base[6] + random.randint(-6, 6)))  # NOVO ATRIBUTO!

    # Gera vídeo fictício
    video = f"https://www.youtube.com/watch?v=video_{codigo.lower()}"

    return {
        "codigo": codigo,
        "nome": nome,
        "posicao": posicao,
        "idade": random.randint(21, 36),
        **atributos,
        "video": video
    }

def main():
    """Gera 90 atletas e salva em JSON"""

    # Carregar atletas existentes
    atletas_existentes = []
    try:
        with open('data/atletas.json', 'r', encoding='utf-8') as f:
            atletas_existentes = json.load(f)
    except:
        pass

    # Criar novo conjunto desde o zero para ter 90 atletas exatos
    atletas = []
    codigo_atual = 1

    # Distribuir posições para 90 atletas
    # Focamos: 10 GOLEIROS, 12 PIVÔS, 14 LATERAIS (Cada um)
    # 12 ARMADORES, 12 EXTREMOS DIREITO, 12 EXTREMOS ESQUERDO, 17 CENTROAVANTE
    # Total: 10+12+14+14+12+12+12+15=101... ajustar para 90

    # Redistribuição para 90 atletas
    DISTRIBUICAO = {
        "Goleiro": 8,       # 8 goleiros
        "Pivô": 10,         # 10 pivôs
        "Lateral Direito": 12,       # 12 laterais direitos
        "Lateral Esquerdo": 12,      # 12 laterais esquerdos
        "Armador": 10,      # 10 armadores
        "Extremo Direito": 10,       # 10 extremos direitos
        "Extremo Esquerdo": 10,      # 10 extremos esquerdos
        "Centroavante": 8 # 8 centroavantes
    }  # Total: 82... ajustar

    # Verificação: 90 total
    total_calc = sum(DISTRIBUICAO.values())
    if total_calc != 90:
        # Ajusta centroavantes
        DISTRIBUICAO["Centroavante"] += (90 - total_calc)

    nomes_disponiveis = NOMES_MASCULINOS.copy()

    for posicao, quantidade in DISTRIBUICAO.items():
        for _ in range(quantidade):
            # Escolhe nome
            if nomes_disponiveis:
                nome = random.choice(nomes_disponiveis)
                nomes_disponiveis.remove(nome)
            else:
                nome = f"Atleta_{codigo_atual}"

            codigo = f"JOG{codigo_atual:03d}"
            atleta = gerar_atleta(codigo, nome, posicao)
            atletas.append(atleta)
            codigo_atual += 1

    # Ordenar por código
    atletas.sort(key=lambda x: x['codigo'])

    # Salvar
    with open('data/atletas.json', 'w', encoding='utf-8') as f:
        json.dump(atletas, f, indent=4, ensure_ascii=False)

    print(f"\n✅ SUCESSO! Gerados {len(atletas)} atletas para scouting!")
    print(f"📊 Posições: {DISTRIBUICAO}")

if __name__ == "__main__":
    main()