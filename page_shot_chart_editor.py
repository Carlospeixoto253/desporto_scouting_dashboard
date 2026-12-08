#!/usr/bin/env python3
"""
Editor de Lançamentos - Interface Interativa para marcar lançamentos no campo de basquetebol

Uso:
    python3 -m streamlit run page_shot_chart_editor.py
    python3 -m streamlit run page_shot_chart_editor.py --atleta "Ricardo Silva"
"""

import streamlit as st
import json
import os
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Configuração da página
st.set_page_config(
    page_title="Editor de Lançamentos",
    page_icon="🏀",
    layout="wide"
)

# Estilos
st.markdown("""
    <style>
    .main-header {
        font-size: 2rem;
        color: #1E3D59;
        font-weight: 700;
    }
    .result-acerto { color: #1f77b4; font-weight: bold; }
    .result-falhou { color: #d62728; font-weight: bold; }
    </style>
""", unsafe_allow_html=True)

# Carregar dados
@st.cache_data
def carregar_dados():
    data_path = 'data/atletas.json'
    with open(data_path, 'r', encoding='utf-8') as f:
        return json.load(f)

@st.cache_data
def salvar_dados(dados):
    data_path = 'data/atletas.json'
    with open(data_path, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)

# ==========================================
# CARREGAR DADOS
# ==========================================
atletas = carregar_dados()

# Calcular média para cada atleta
for a in atletas:
    atributos = ['velocidade', 'forca', 'resistencia', 'tatico', 'tecnica', 'aberta', 'precisao']
    a['media_geral'] = round(sum(a.get(attr, 0) for attr in atributos) / len(atributos), 2)

df = pd.DataFrame(atletas)

# ==========================================
# INTERFACE
# ==========================================
st.markdown('<p class="main-header">🏀 Editor de Lançamentos Interativo</p>', unsafe_allow_html=True)
st.markdown("**Clique nos pontos no gráfico ou use a ferramenta de edição abaixo para marcar lançamentos**")

# Filtro de atletas
posicoes_disponiveis = [p for p in df['posicao'].unique() if p.lower() != 'goleiro']

with st.sidebar:
    st.header("🔍 Filtros")
    posicao_selecionada = st.multiselect("Filtrar por Posição", posicoes_disponiveis, default=posicoes_disponiveis)
    media_minima = st.slider("Média Geral Mínima", 0.0, 100.0, 0.0, 1.0)

    df_filtrado = df[(df['posicao'].isin(posicao_selecionada)) & (df['media_geral'] >= media_minima)]

# Selecionar atleta
atleta_selecionado = st.selectbox("Selecione um atleta:", df_filtrado['nome'].tolist())

if atleta_selecionado:
    # Carregar dados do atleta
    atleta_idx = df_filtrado[df_filtrado['nome'] == atleta_selecionado].index[0]
    atleta_dados = df_filtrado.loc[atleta_idx].to_dict()

    # Inicializar session state
    if 'lancamentos_session' not in st.session_state:
        st.session_state.lancamentos_session = atleta_dados.get('lancamentos', [])

    # Informações do atleta
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Posição", atleta_dados['posicao'])
    with col2:
        st.metric("Idade", atleta_dados['idade'])
    with col3:
        st.metric("Média Geral", atleta_dados['media_geral'])
    with col4:
        lancamentos_atuais = st.session_state.lancamentos_session
        acertos_atuais = sum(1 for l in lancamentos_atuais if l.get('resultado') == 'cesto')
        st.metric("Lançamentos", len(lancamentos_atuais),
                  f"✅ {acertos_atuais}" if lancamentos_atuais else "")

    st.markdown("---")

    # Criar campo interativo
    st.markdown("### 🏀 Campo de Basquetebol (Clique para adicionar lançamentos)")

    # Criar figura do campo
    fig = go.Figure()

    # Fundo do campo (meia quadra)
    fig.add_shape(type="rect", x0=-25, y0=-2, x1=25, y1=10,
                  fillcolor="rgba(200,200,200,0.3)", line=dict(color="gray", width=2))

    # Linha do cesto
    fig.add_shape(type="line", x0=-6, y0=0, x1=6, y1=0,
                  line=dict(color="green", width=4))

    # Centro do cesto
    fig.add_shape(type="circle", x0=-1.5, y0=-1.5, x1=1.5, y1=1.5,
                  fillcolor="green", line=dict(color="darkgreen", width=2))

    # Adicionar lançamentos existentes
    if lancamentos_atuais:
        xs = [l['x'] for l in lancamentos_atuais]
        ys = [l['y'] for l in lancamentos_atuais]
        colors = ['#1f77b4' if l['resultado'] == 'cesto' else '#d62728' for l in lancamentos_atuais]

        fig.add_trace(go.Scatter(
            x=xs, y=ys, mode='markers',
            marker=dict(size=12, color=colors, opacity=0.8, line=dict(width=2, color='white')),
            name='Lançamentos',
            text=[f"{l['resultado']}<br> clique para remover" for l in lancamentos_atuais],
            hoverinfo='text'
        ))

    # Configurar layout
    fig.update_layout(
        title=f"Custo de Lançamento - {atleta_selecionado}",
        xaxis=dict(title='Distância Horizontal (m) - 0 = cesto', range=[-28, 28], showgrid=True, zeroline=True),
        yaxis=dict(title='Distância Vertical (m) - 0 = cesto', range=[-8, 12], scaleanchor="x", scaleratio=1),
        xaxis_anchor="y",
        plot_bgcolor='white',
        width=1000, height=600,
        dragmode='select'  # Permite seleção de múltiplos pontos
    )

    # Legenda
    fig.add_trace(go.Scatter(x=[None], y=[None], mode='markers',
                            marker=dict(size=10, color='#1f77b4'), name='Acertou (Cesto)'))
    fig.add_trace(go.Scatter(x=[None], y=[None], mode='markers',
                            marker=dict(size=10, color='#d62728'), name='Falhou'))

    st.plotly_chart(fig, use_container_width=True, key='shot_chart')

    # Estatísticas detalhadas
    st.markdown("---")
    st.markdown("### 📊 Estatísticas dos Lançamentos")

    if lancamentos_atuais:
        col_a, col_b = st.columns(2)
        with col_a:
            st.subheader("Por Tipo de Resultado")
            df_lanc = pd.DataFrame(lancamentos_atuais)
            df_lanc['resultado'] = df_lanc['resultado'].replace({'cesto': 'Acertou', 'falhou': 'Falhou'})
            st.bar_chart(df_lanc.groupby('resultado').size().sort_values(ascending=False))

        with col_b:
            st.subheader("Distribuição por Posição")
            if len(lancamentos_atuais) > 0:
                # Criar histogramas
                fig_dist = go.Figure()
                fig_dist.add_trace(go.Histogram(x=[l['x'] for l in lancamentos_atuais], name='Horizontal', opacity=0.7))
                fig_dist.add_trace(go.Histogram(x=[l['y'] for l in lancamentos_atuais], name='Vertical', opacity=0.7))
                fig_dist.update_layout(showlegend=True, barmode='group')
                st.plotly_chart(fig_dist, use_container_width=True)
    else:
        st.info("Nenhum lançamento cadastrado. Clique no gráfico ou use a ferramenta de edição abaixo.")

# ==========================================
# EDITOR MANUAL
# ==========================================
st.markdown("---")
st.markdown("### ✏️ Editor Manual de Lançamentos")

# Opções de ação
acao = st.radio("Ação:", [
    "Adicionar Lançamento",
    "Editar Lançamento Selecionado",
    "Remover Lançamento",
    "Limpar Todos os Lançamentos"
])

# Adicionar lançamento
if acao == "Adicionar Lançamento":
    st.markdown("**Adicionar novo lançamento manualmente**")
    col_x, col_y = st.columns(2)
    with col_x:
        novo_x = st.number_input("X (Horizontal, -25 a 25)", value=0.0, step=0.5, format="%.2f")
    with col_y:
        novo_y = st.number_input("Y (Vertical, -2 a 10)", value=5.0, step=0.5, format="%.2f")

    novo_resultado = st.selectbox("Resultado", options=["cesto", "falhou"])

    if st.button("➕ Adicionar Lançamento"):
        if -25 <= novo_x <= 25 and -2 <= novo_y <= 10:
            st.session_state.lancamentos_session.append({
                'x': round(novo_x, 2),
                'y': round(novo_y, 2),
                'resultado': novo_resultado
            })
            st.success(f"✅ Lançamento adicionado!")
            st.rerun()
        else:
            st.error("❌ Coordenadas fora dos limites do campo!")

# Listar lançamentos
elif acao == "Editar Lançamento Selecionado" or acao == "Remover Lançamento":
    if st.session_state.lancamentos_session:
        lancamentos_lista = [f"{i+1}. ({l['x']}, {l['y']}) - {l['resultado']}"
                            for i, l in enumerate(st.session_state.lancamentos_session)]

        lanc_idx = st.selectbox(
            "Selecionar lançamento",
            options=range(len(st.session_state.lancamentos_session)),
            format_func=lambda i: lancamentos_lista[i]
        )

        lanc_selecionado = st.session_state.lancamentos_session[lanc_idx]

        if acao == "Editar Lançamento Selecionado":
            st.markdown("**Editar lançamento seleccionado**")

            col_x, col_y = st.columns(2)
            with col_x:
                edit_x = st.number_input("Novo X", value=lanc_selecionado['x'], step=0.5, format="%.2f")
            with col_y:
                edit_y = st.number_input("Novo Y", value=lanc_selecionado['y'], step=0.5, format="%.2f")

            edit_resultado = st.selectbox(
                "Novo Resultado",
                options=["cesto", "falhou"],
                index=0 if lanc_selecionado['resultado'] == 'cesto' else 1
            )

            if st.button("💾 Atualizar Lançamento"):
                st.session_state.lancamentos_session[lanc_idx] = {
                    'x': round(edit_x, 2),
                    'y': round(edit_y, 2),
                    'resultado': edit_resultado
                }
                st.success("✅ Lançamento atualizado!")
                st.rerun()

        else:  # Remover
            st.markdown(f"**Remover lançamento: ({lanc_selecionado['x']}, {lanc_selecionado['y']}) - {lanc_selecionado['resultado']}**")

            if st.button("🗑️ Remover Este Lançamento", type="secondary"):
                st.session_state.lancamentos_session.pop(lanc_idx)
                st.success("✅ Lançamento removido!")
                st.rerun()

    else:
        st.info("Nenhum lançamento para editar/remover.")

# Limpar todos
elif acao == "Limpar Todos os Lançamentos":
    st.warning("⚠️ Isto vai remover TODOS os lançamentos deste atleta!")
    if st.button("🗑️ Sim, Limpar Tudo", type="secondary"):
        st.session_state.lancamentos_session = []
        st.success("✅ Todos os lançamentos foram removidos!")
        st.rerun()

# ==========================================
# SALVARAlterações
# ==========================================
st.markdown("---")
if st.button("💾 Salvar Lançamentos no Arquivo"):
    # Carregar todos os dados
    todos_atletas = carregar_dados()

    # Encontrar e atualizar o atleta
    for atleta in todos_atletas:
        if atleta['codigo'] == atleta_dados['codigo']:
            atleta['lancamentos'] = st.session_state.lancamentos_session
            break

    # Salvar
    salvar_dados(todos_atletas)
    st.success(f"✅ Lançamentos salvos para **{atleta_selecionado}**!")

# ==========================================
# LISTAGEM FINAL
# ==========================================
st.markdown("---")
st.markdown("### 📋 Lista de Lançamentos Atualizados")

if st.session_state.lancamentos_session:
    df_lanc_final = pd.DataFrame(st.session_state.lancamentos_session)
    df_lanc_final.index = range(1, len(df_lanc_final) + 1)
    st.dataframe(df_lanc_final, use_container_width=True, hide_index=False)
else:
    st.info("Nenhum lançamento cadastrado.")