#!/usr/bin/env python3
"""
================================================================================
🥅 DASHBOARD DE ANÁLISE DE ATLETAS - BASQUETEBOL EM CADEIRA DE RODAS
================================================================================

Este script:
1. Lê dados JSON de performance de atletas
2. Calcula estatísticas (médias, rankings)
3. Gera dashboards profissionais no terminal
4. Exporta relatórios para CSV

Autor: Projeto de Scouting Desportivo
Data: 2024
================================================================================
"""

import json           # Biblioteca para ler arquivos JSON (dados estruturados)
import os             # Biblioteca para manipular caminhos de arquivos
from datetime import datetime  # Para marcar datas nos relatórios CSV


# =============================================================================
# FUNÇÃO: Carregar Atletas
# =============================================================================
# Objetivo: Ler o arquivo JSON e validar se os dados estão corretos
# Ou seja: pegar os dados do "arquivo de bancinha de dados" que salvamos
# =============================================================================
def carregar_atletas(arquivo_json):
    """
    Carrega e valida os dados de atletas de um arquivo JSON.

    Args:
        arquivo_json (str): Caminho do arquivo JSON com os dados dos atletas.
                           Exemplo: 'data/atletas.json'

    Returns:
        list: Lista de dicionários, cada um representando um atleta.
              Cada atleta tem: código, nome, posição, idade, velocidade, etc.

    Como funciona:
    1. Abre o arquivo JSON em modo leitura
    2. Usa json.load() para transformar o conteúdo em objetos Python
    3. Valida se a lista não está vazia
    4. Trata erros comuns (arquivo não existe, JSON inválido, etc.)
    """

    # ===== TRATAMENTO DE ERROS (TRY/EXCEPT) =====
    # Isso protege o programa de quebrar se algo der errado!

    try:
        # Abrir o arquivo JSON - modo leitura ('r') e codificação UTF-8 (suporta acentos)
        with open(arquivo_json, 'r', encoding='utf-8') as f:
            # json.load() transforma o conteúdo JSON em uma lista de dicionários Python
            atletas = json.load(f)

        # Verifica se o arquivo não está vazio (pode ter dados ou não)
        if not atletas:
            raise ValueError("O arquivo JSON está vazio!")

        # Mensagem de sucesso para o usuário
        print(f"✓ Carregados {len(atletas)} atletas com sucesso!\n")
        return atletas  # Retorna a lista de atletas para uso posterior

    except FileNotFoundError:
        # Se o arquivo não existe - avise o usuário
        print(f"❌ Erro: Arquivo '{arquivo_json}' não encontrado!")
        exit(1)  # Para o programa
    except json.JSONDecodeError:
        # Se o JSON estiver corrompido ou com erro de sintaxe
        print(f"❌ Erro: Arquivo JSON incorreto!")
        exit(1)
    except Exception as e:
        # Qualquer outro erro inesperado
        print(f"❌ Erro ao carregar arquivo: {e}")
        exit(1)


# =============================================================================
# FUNÇÃO: Calcular Média de um Atleta
# =============================================================================
# Objetivo: Dado um atleta, calcular a média geral de todas as estatísticas
# Ou seja: se um atleta tem força=85, velocidade=72, etc. -> média = ?
# =============================================================================
def calcular_media_atleta(atleta):
    """
    Calcula a média aritmética de todas as estatísticas de um atleta.
    (Incluindo velocidade, força, resistência, tático, técnica, aberta e precisao)
    """
    atributos = ['velocidade', 'forca', 'resistencia', 'tatico', 'tecnica', 'aberta', 'precisao']
    soma = 0      # Acumulador: vai somando os valores
    count = 0     # Contador: quantos atributos já contamos

    for atributo in atributos:
        if atributo in atleta:   # Verifica se o atleta tem esse atributo
            soma += atleta[atributo]  # Soma o valor
            count += 1             # Conta +1

    return soma / count if count > 0 else 0


def calcular_precisao_lancamentos(atleta):
    """
    Calcula a precisão de lançamentos de um atleta.
    Retorna: (acertos, total, percentagem)
    """
    lancamentos = atleta.get('lancamentos', [])
    if not lancamentos:
        return (0, 0, 0.0)

    acertos = sum(1 for l in lancamentos if l.get('resultado') == 'cesto')
    total = len(lancamentos)
    percentagem = (acertos / total) * 100 if total > 0 else 0.0

    return (acertos, total, round(percentagem, 1))


# =============================================================================
# FUNÇÃO: Ordenar Atletas por Média
# =============================================================================
# Objetivo: Receber uma lista de atletas e devolver ordenada da melhor
# para a pior média geral
# =============================================================================
def ordenar_atletas_por_media(atletas):
    """
    Ordena atletas pela média de performance em ordem decrescente (melhor primeiro).

    Args:
        atletas (list): Lista de atletas

    Returns:
        list: Lista de dicionários com:
              {'atleta': {...os dados...}, 'media': 86.33}

    Como funciona:
    1. Para cada atleta, calcula a média
    2. Cria uma nova estrutura com o atleta + sua média
    3. Ordena essa estrutura pela média (usando lambda)
    4. Retorna a lista ordenada
    """

    atletas_com_media = []  # Lista vazia para armazenar resultado

    # Para cada atleta, calcula a média e cria um novo registro
    for atleta in atletas:
        media = calcular_media_atleta(atleta)
        # Adiciona um dicionário com o atleta e sua média
        atletas_com_media.append({
            'atleta': atleta,
            'media': round(media, 2)  # Arredonda para 2 casas decimais
        })

    # Ordena por média em ordem decrescente (reverse=True)
    # lambda x: x['media'] → para cada item, pegue o valor da chave 'media'
    atletas_com_media.sort(key=lambda x: x['media'], reverse=True)

    return atletas_com_media


# =============================================================================
# FUNÇÃO: Encontrar Atletas com Problemas
# =============================================================================
# Objetivo: Identificar atletas com algum atributo muito baixo
# isto ajuda o técnico a saber quem podereia precisar de melhoria
# =============================================================================
def encontrar_atletas_quebraria(atletas, limite_min=70):
    """Encontra atletas com atributos abaixo de um limite mínimo."""
    atletas_problematicos = []

    for atleta in atletas:
        atributos = ['velocidade', 'forca', 'resistencia', 'tatico', 'tecnica', 'aberta', 'precisao']
        baixos = []

        for atributo in atributos:
            if atributo in atleta and atleta[atributo] < limite_min:
                baixos.append(f"{atributo}={atleta[atributo]}")

        if baixos:
            atletas_problematicos.append({
                'atleta': atleta,
                'problemas': baixos
            })

    return atletas_problematicos


# =============================================================================
# FUNÇÃO: Criar Dashboard
# =============================================================================
# Objetivo: Gerenciar qual tipo de dashboard vai ser criado
# É um "dispatcher" que chama a função certa dependendo do tipo
# =============================================================================
def criar_dashboard(atletas, atletas_ordenados, atletas_quebraria, tipo='texto'):
    """
    Cria um dashboard com as análises.

    Args:
        atletas: Lista completa de atletas
        atletas_ordenados: Atletas ordenados por média
        atletas_quebraria: Atletas com problemas
        tipo (str): 'texto' ou 'resumo'

    Returns:
        str: O dashboard formatado em texto
    """

    # Se pediures 'resumo', chama a função de resumo
    # Caso contrário, chama a função de texto completo
    if tipo == 'resumo':
        return criar_dashboard_resumo(atletas, atletas_ordenados)
    else:
        return criar_dashboard_texto(atletas, atletas_ordenados, atletas_quebraria)


# =============================================================================
# FUNÇÃO: Dashboard Resumo
# =============================================================================
# Objetivo: Versão rápida do dashboard - para quem tem pressa
# Ideal para: técnicos que precisam de informações em 10 segundos
# =============================================================================
def buscar_atletas_por_nome(atletas, termo_busca):
    """
    Busca atletas pelo nome (busca parcial, case insensitive)

    Args:
        atletas: Lista de atletas
        termo_busca: Termo a procurar no nome

    Returns:
        Lista de atletas encontrados
    """
    termo = termo_busca.lower()
    encontrados = [a for a in atletas if termo in a.get('nome', '').lower()]
    return encontrados


def buscar_atletas_por_posicao(atletas, posicao):
    """
    Busca atletas por posição específica

    Args:
        atletas: Lista de atletas
        posicao: Posição a procurar

    Returns:
        Lista de atletas da posição
    """
    return [a for a in atletas if a.get('posicao', '').lower() == posicao.lower()]


def criar_dashboard_resumo(atletas, atletas_ordenados):
    """Cria um dashboard em formato resumido - para quem tem pressa!"""

    # ===== PASSO 1: Contar quantos videos temos =====
    # Serve para mostrar ao usuario se temos vídeos disponíveis
    total_videos = sum(1 for a in atletas if 'video' in a and a['video'] and a['video'].strip() != '')

    # Mensagem sobre videos (mostra se tem ou não)
    video_info = f" | 📹 {total_videos} vídeos disponíveis" if total_videos > 0 else ""

    # ===== PASSO 2: Criar cabeçalho =====
    dashboard = []
    dashboard.append("="*70)
    dashboard.append("📊 DASHBOARD DE ANÁLISE DE ATLETAS".center(70))
    dashboard.append("="*70)
    dashboard.append(f"Total de atletas analisados: {len(atletas)}{video_info}\n")

    # ===== PASSO 3: TOP 5 atletas =====
    top_5 = atletas_ordenados[:5]  # Pega os primeiros 5
    dashboard.append("🏆 TOP 5 - Atletas com melhor média geral")
    dashboard.append("-"*70)

    for i, item in enumerate(top_5, 1):
        atleta = item['atleta']
        media = item['media']
        # Mostra se tem vídeo ou não
        label_video = " [LINK]" if 'video' in atleta and atleta['video'] and atleta['video'].strip() != '' else ""
        dashboard.append(f"{i:2}. {atleta['nome']:20} | {media:5.2f} | {atleta['posicao'][:10]}{label_video}")

    # ===== PASSO 4: Melhor atleta por posição =====
    dashboard.append("\n✅ Atletas em destaque por posição")
    dashboard.append("-"*70)

    # Agrupa atletas por posição
    posicoes = {}
    for item in atletas:
        posicao = item['posicao']
        if posicao not in posicoes:
            posicoes[posicao] = []
        posicoes[posicao].append(item)

    # Encontra o melhor de cada posição
    for posicao in sorted(posicoes.keys()):
        posicao_atletas = posicoes[posicao]
        melhor_media = 0
        melhor_atleta = None

        for item in posicao_atletas:
            media = calcular_media_atleta(item)
            if media > melhor_media:
                melhor_media = media
                melhor_atleta = item

        if melhor_atleta:
            dashboard.append(f"{posicao:20} - {melhor_atleta['nome']:20} ({melhor_media:.2f})")

    # ===== PASSO 5: Média geral do time =====
    total_media = sum(item['media'] for item in atletas_ordenados) / len(atletas_ordenados)
    dashboard.append(f"\n📊 Média geral do time: {total_media:.2f}\n")

    return "\n".join(dashboard)


# =============================================================================
# FUNÇÃO: Dashboard Texto Completo
# =============================================================================
# Objetivo: Versão completa com todas as informações detalhadas
# Inclui: ranking completo, alertas, estatísticas, resumo
# =============================================================================
def criar_dashboard_texto(atletas, atletas_ordenados, atletas_quebraria):
    """Cria dashboard completo em formato texto com todos os detalhes."""

    # ===== PASSO 1: Cabeçalho =====
    dashboard = []
    dashboard.append("="*80)
    dashboard.append("🥅 ANALISADOR DE ATLETAS - DASHBOARD COMPLETO".center(80))
    dashboard.append("="*80)
    dashboard.append("")

    # ===== PASSO 2: Tabela de atletas ordenados =====
    dashboard.append("📈 ATLETAS (classificados por média)".center(80))
    dashboard.append("-"*80)

    # Cabeçalho da tabela com formatação alinhada
    dashboard.append(f"{'#':4} {'CÓDIGO':^10} {'NOME':^22} {'POS':^12} {'MÉDIA':^7} {'VID':^12}")
    dashboard.append("-"*80)

    # Percorre os atletas ordenados e exibe
    for i, item in enumerate(atletas_ordenados, 1):
        atleta = item['atleta']
        media = item['media']

        # Verifica se o atleta tem vídeo disponível
        tem_video = 'video' in atleta and atleta['video'] and atleta['video'].strip() != ''
        label_video = "🎬 VER" if tem_video else "• "  # Sinal visual
        highlight_video = " [LINK]" if tem_video else ""

        # Formata a linha com todos os campos alinhados
        dashboard.append(
            f"{i:4} {atleta['codigo']:^10} "
            f"{atleta['nome'][:20]:^22} "
            f"{atleta['posicao']:^12} "
            f"{media:^7.2f}  {label_video:^12} {highlight_video}"
        )

    # ===== PASSO 3: Alertas (atletas com problemas) =====
    if atletas_quebraria:
        dashboard.append("")
        dashboard.append("⚠️ LIXO: Atletas com atributos abaixo do limite (mín. 70)".center(80))
        dashboard.append("-"*80)

        for item in atletas_quebraria:
            atleta = item['atleta']
            problemas = item['problemas']

            tem_video = 'video' in atleta and atleta['video'] and atleta['video'].strip() != ''
            label_video = "🎬 VER" if tem_video else "• "

            dashboard.append(f"\n{atleta['codigo']} - {atleta['nome']} ({atleta['posicao']}){label_video}")
            dashboard.append("   Atributos baixos: " + ", ".join(problemas))

            # Mostra link do vídeo se tiver
            if tem_video:
                dashboard.append(f"   📺 Assistir vídeo: {atleta['video']}")

    # ===== PASSO 4: Estatísticas gerais do time =====
    dashboard.append("")
    dashboard.append("📊 ESTATÍSTICAS GERAIS DO TIME".center(80))
    dashboard.append("-"*80)

    # Calcula média por atributo
    atributos = ['velocidade', 'forca', 'resistencia', 'tatico', 'tecnica', 'aberta', 'precisao']
    for atributo in atributos:
        valores = [a[atributo] for a in atletas if atributo in a]
        media = sum(valores) / len(valores)
        dashboard.append(f"{atributo.capitalize():^25} | Média: {media:.2f}")

    # Média geral do time
    total_media = sum(item['media'] for item in atletas_ordenados) / len(atletas_ordenados)
    dashboard.append(f"\n{'MBA':^25} | Média geral do time: {total_media:.2f}")

    # ===== PASSO 5: Resumo em texto =====
    dashboard.append("")
    dashboard.append("📝 RESUMO EM TEXTO".center(80))
    dashboard.append("-"*80)
    dashboard.append(f"\nO time possui {len(atletas)} atletas.")

    top_5 = atletas_ordenados[:5]
    dashboard.append(f"\nOs {len(top_5)} atletas com melhor média são:")
    for i, item in enumerate(top_5, 1):
        atleta = item['atleta']
        label_video = " [LINK]" if 'video' in atleta and atleta['video'] and atleta['video'].strip() != '' else ""
        dashboard.append(f"   {i}. {atleta['nome']} ({item['media']:.2f}){label_video}")

    if atletas_quebraria:
        dashboard.append(f"\n⚠️ Atenção: {len(atletas_quebraria)} atletas precisam de melhorias!")
    else:
        dashboard.append("\n✅ Excelente! Todos os atletas estão acima do limite mínimo.")

    dashboard.append("\n" + "="*80)

    return "\n".join(dashboard)


# =============================================================================
# FUNÇÃO: Exportar para PDF
# =============================================================================
# Objetivo: Criar um relatório PDF bonito e profissional
# Muito útil para: enviar a diretoria, arquivar, divulgar
# Requer: pip install reportlab
# =============================================================================
def exportar_para_pdf(atletas, atletas_ordenados, atletas_quebraria, nome_arquivo='relatorio_scouting.pdf'):
    """
    Exporta o dashboard completo para um arquivo PDF com layout profissional.
    """
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
        from reportlab.lib import colors
        from reportlab.lib.units import mm

        doc = SimpleDocTemplate(nome_arquivo, pagesize=A4, rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=18)
        elementos = []

        estilos = getSampleStyleSheet()
        estilo_titulo = estilos['Title']
        estilo_subtitulo = estilos['Heading2']
        estilo_corpo = estilos['Normal']
        estilo_corpo.fontSize = 9

        # ===== TÍTULO =====
        elementos.append(Paragraph("🏀 Dashboard de Scouting - Basquetebol em Cadeira de Rodas", estilo_titulo))
        elementos.append(Spacer(1, 12))
        elementos.append(Paragraph(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}", estilo_corpo))
        elementos.append(Spacer(1, 12))

        # ===== RESUMO =====
        total_videos = sum(1 for a in atletas if 'video' in a and a['video'] and a['video'].strip() != '')
        media_geral_eq = df_media_geral = sum(item['media'] for item in atletas_ordenados) / len(atletas_ordenados) if atletas_ordenados else 0

        elementos.append(Paragraph("📊 Resumo Geral", estilo_subtitulo))
        resumo_texto = f"""
        <b>Atletas Analisados:</b> {len(atletas)}<br/>
        <b>Vídeos Disponíveis:</b> {total_videos}<br/>
        <b>Média Geral da Equipa:</b> {media_geral_eq:.2f}<br/>
        <b>Alertas (atletas com problemas):</b> {len(atletas_quebraria)}
        """
        elementos.append(Paragraph(resumo_texto, estilo_corpo))
        elementos.append(Spacer(1, 12))

        # ===== TOP 10 =====
        elementos.append(Paragraph("🏆 TOP 10 Atletas (por média geral)", estilo_subtitulo))
        dados_tabela = []
        cabecalho = ['#', 'Código', 'Nome', 'Posição', 'Média']
        dados_tabela.append(cabecalho)

        for i, item in enumerate(atletas_ordenados[:10], 1):
            atleta = item['atleta']
            dados_tabela.append([str(i), atleta['codigo'], atleta['nome'][:18], atleta['posicao'], f"{item['media']:.2f}"])

        tabela = Table(dados_tabela, colWidths=[15*mm, 25*mm, 60*mm, 35*mm, 20*mm])
        tabela.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3D59')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        elementos.append(tabela)
        elementos.append(Spacer(1, 12))

        # ===== ALERTAS =====
        if atletas_quebraria:
            elementos.append(Paragraph("⚠️ Alertas - Atletas com Atributos Abaixo de 70", estilo_subtitulo))
            for item in atletas_quebraria[:15]:
                atleta = item['atleta']
                problemas = ", ".join(item['problemas'])
                elementos.append(Paragraph(f"- {atleta['nome']} ({atleta['posicao']}): {problemas}", estilo_corpo))
        else:
            elementos.append(Paragraph("✅ Excelente! Todos os atletas estão acima do limite mínimo.", estilo_corpo))

        elementos.append(PageBreak())

        # ===== POSIÇÕES =====
        elementos.append(Paragraph("📍 Melhor Atleta por Posição", estilo_subtitulo))
        posicoes = {}
        for item in atletas:
            posicao = item['posicao']
            if posicao not in posicoes:
                posicoes[posicao] = []
            posicoes[posicao].append(item)

        dados_pos = []
        for posicao in sorted(posicoes.keys()):
            melhor = max(posicoes[posicao], key=lambda a: sum([a.get(x,0) for x in ['velocidade','forca','resistencia','tatico','tecnica','aberta','precisao']])/7)
            media = sum([melhor.get(x,0) for x in ['velocidade','forca','resistencia','tatico','tecnica','aberta','precisao']]) / 7
            dados_pos.append([posicao, melhor['nome'], f"{media:.2f}"])

        tabela_pos = Table(dados_pos, colWidths=[45*mm, 70*mm, 25*mm])
        tabela_pos.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.gray),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        elementos.append(tabela_pos)

        # Build PDF
        doc.build(elementos)
        print(f"\n✅ PDF exportado com sucesso: {nome_arquivo}")

    except ImportError:
        print("\n❌ Erro: Biblioteca 'reportlab' não encontrada!")
        print("💡 Instale com: pip install reportlab")
    except Exception as e:
        print(f"\n❌ Erro ao criar PDF: {e}")


# =============================================================================
# FUNÇÃO: Exportar para CSV
# =============================================================================
# Objetivo: Criar um arquivo CSV que pode ser aberto no Excel
# Muito útil para: técnicos, diretores, análises em planilhas
# =============================================================================
def exportar_para_csv(atletas, atletas_ordenados, arquivo_csv):
    """
    Exporta os dados para um arquivo CSV para abrir no Excel/LibreOffice.
    """

    try:
        # Abre arquivo em modo escrita
        with open(arquivo_csv, 'w', encoding='utf-8', newline='') as f:
            writer = []

            # ===== Cabeçalho do CSV =====
            header = ['CODIGO', 'NOME', 'POSICAO', 'IDADE', 'VELOCIDADE', 'FORCA',
                     'RESISTENCIA', 'TATICO', 'TECNICA', 'ABERTA', 'PRECISAO', 'MEDIA_GLOBAL']
            writer.append(header)

            # ===== Linhas dos atletas =====
            for item in atletas_ordenados:
                atleta = item['atleta']
                media = item['media']

                # Cria uma lista com todos os campos do atleta
                linha = [
                    str(atleta.get('codigo', '')),
                    str(atleta.get('nome', '')),
                    str(atleta.get('posicao', '')),
                    str(atleta.get('idade', '')),
                    str(atleta.get('velocidade', '')),
                    str(atleta.get('forca', '')),
                    str(atleta.get('resistencia', '')),
                    str(atleta.get('tatico', '')),
                    str(atleta.get('tecnica', '')),
                    str(atleta.get('aberta', '')),
                    str(atleta.get('precisao', '')),
                    f"{media:.2f}"
                ]
                writer.append(linha)

            # ===== Escreve no arquivo =====
            for linha in writer:
                f.write(','.join(linha) + '\n')

        print(f"\n✅ Arquivo CSV criado: {arquivo_csv}")
        print(f"📊 Total de atletas exportados: {len(atletas)}\n")

    except Exception as e:
        print(f"\n❌ Erro ao criar arquivo CSV: {e}\n")


def exportar_resumo_para_csv(resumo, arquivo_csv):
    """Exporta o resumo do dashboard para CSV"""
    try:
        with open(arquivo_csv, 'w', encoding='utf-8', newline='') as f:
            f.write("RELATORIO_SCOUTING\n")
            f.write(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
            f.write("="*50 + "\n\n")
            f.write(resumo + "\n")

        print(f"✅ Relatório resumido exportado para: {arquivo_csv}")

    except Exception as e:
        print(f"\n❌ Erro ao criar CSV resumido: {e}\n")


# =============================================================================
# FUNÇÃO: Main (Principal)
# =============================================================================
# Objetivo: Função que Tudo Orquestra
# É o ponto de entrada do programa
# =============================================================================
def main():
    """
    Função principal do programa - orquestra todas as outras funções.

    Fluxo:
    1. Carregar dados do JSON
    2. Calcular médias e ordenar
    3. Encontrar problemas
    4. Gerar dashboard
    5. Mostrar resultados
    """

    print("\n🏢 INICIANDO DASHBOARD DE SCOUTING...")
    print("⏳ Lendo dados dos atletas...\n")

    # ===== PASSO 1: Carregar dados =====
    # Usa os() para criar caminho compatível com Windows/Mac/Linux
    arquivo_json = os.path.join('data', 'atletas.json')
    atletas = carregar_atletas(arquivo_json)

    # ===== PASSO 2: Calcular ordenação =====
    print("⏳ Calculando médias e ordenando...")
    atletas_ordenados = ordenar_atletas_por_media(atletas)

    # ===== PASSO 3: Identificar problemas =====
    print("⏳ Identificando atletas com baixa performance...")
    atletas_quebraria = encontrar_atletas_quebraria(atletas, limite_min=70)

    # ===== PASSO 4: Criar dashboard =====
    print("⏳ Criando dashboard...")
    print()

    # Cria versão em texto (padrão)
    dashboard_texto = criar_dashboard(atletas, atletas_ordenados, atletas_quebraria, tipo='texto')

    # ===== PASSO 5: Verificar argumentos da linha de comando =====
    # Isso permite usar: python3 script.py --resumo --csv --buscar "Ricardo", etc.
    args = __import__('sys').argv

    # Modo BUSCA por nome ou posição
    if '--buscar' in args:
        # Encontra o argumento de busca (ex: --buscar "Ricardo")
        indice_busca = args.index('--buscar')
        termo_busca = args[indice_busca + 1] if indice_busca + 1 < len(args) else ""

        if termo_busca:
            print(f"\n🔍 Buscando atleta com: '{termo_busca}'\n")

            # Verifica se é uma posição
            posicoes_validas = ['goleiro', 'pivô', 'lateral direito', 'lateral esquerdo',
                                'armador', 'extremo direito', 'extremo esquerdo', 'centroavante']

            # Corrige acentos na busca
            termo_normalizado = termo_busca.lower().replace('õ', 'o').replace('ã', 'a').replace('ç', 'c')

            if termo_normalizado in posicoes_validas:
                encontrados = buscar_atletas_por_posicao(atletas, termo_normalizado)
            else:
                encontrados = buscar_atletas_por_nome(atletas, termo_busca)

            if encontrados:
                print(f"✅ Encontrados {len(encontrados)} atleta(s):\n")
                for atleta in encontrados:
                    media = calcular_media_atleta(atleta)
                    print(f"   📋 {atleta['codigo']} - {atleta['nome']} ({atleta['posicao']})")
                    print(f"      Média: {media:.2f}")
                    print(f"      Velocidade: {atleta['velocidade']} | Força: {atleta['forca']}")
                    print(f"      Técnica: {atleta['tecnica']} | Tático: {atleta['tatico']}")
                    if 'video' in atleta and atleta['video']:
                        print(f"      📺 {atleta['video']}")
                    print()
            else:
                print(f"❌ Nenhum atleta encontrado com: '{termo_busca}'")
                print(f"💡 Tente: --buscar 'Goleiro', --buscar 'Rocha', --buscar 'Pivô'")

    # Modo CSV completo
    elif '--csv' in args:
        arquivo_csv = 'relatorio_atletas.csv'
        exportar_para_csv(atletas, atletas_ordenados, arquivo_csv)
        print("💡 Use 'open relatorio_atletas.csv' para abrir no Excel/LibreOffice")

    # Modo resumo CSV
    elif '--csv-resumo' in args:
        arquivo_csv = 'relatorio_resumo.csv'
        resultado = criar_dashboard(atletas, atletas_ordenados, atletas_quebraria, tipo='resumo')
        exportar_resumo_para_csv(resultado, arquivo_csv)

    # Modo PDF
    elif '--pdf' in args:
        print("\n📄 Gerando relatório em PDF...")
        exportar_para_pdf(atletas, atletas_ordenados, atletas_quebraria)
        print("💡 Abra o arquivo 'relatorio_scouting.pdf' para visualizar")

    # Modo resumo (rápido)
    elif '--resumo' in args or '-r' in args:
        resultado = criar_dashboard(atletas, atletas_ordenados, atletas_quebraria, tipo='resumo')
        print(resultado)

    # Modo padrão (completo)
    else:
        print(dashboard_texto)


# =============================================================================
# PONTO DE ENTRADA DO PROGRAMA
# =============================================================================
# Quando executamos "python3 script.py", o Python roda tudo ABAIXO desta linha
# if __name__ == "__main__": garante que main() só rode se o script for
# executado diretamente (não importado como módulo)
# =============================================================================
if __name__ == "__main__":
    main()