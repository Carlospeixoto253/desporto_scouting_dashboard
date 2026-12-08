import streamlit as st
import json
import pandas as pd
import random

# Configuração da página
st.set_page_config(
    page_title="Scouting - Basquetebol Adaptado",
    page_icon="🏀",
    layout="wide"
)

# Estilo visual moderno
st.markdown("""
    <style>
    .main-header {
        font-size: 2.2rem;
        color: #1E3D59;
        font-weight: 700;
        margin-bottom: 0px;
    }
    .sub-header {
        color: #576574;
        font-size: 1.1rem;
        margin-bottom: 25px;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">🏀 Dashboard de Scouting - Basquetebol em Cadeira de Rodas</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Análise de performance, atributos, lançamentos e scouting de atletas.</p>', unsafe_allow_html=True)

# Carregar dados
@st.cache_data
def carregar_dados():
    with open('data/atletas.json', 'r', encoding='utf-8') as f:
        return json.load(f)

atletas = carregar_dados()

# Calcular média para cada atleta e adicionar ao DataFrame
for a in atletas:
    atributos = ['velocidade', 'forca', 'resistencia', 'tatico', 'tecnica', 'aberta', 'precisao']
    a['media_geral'] = round(sum(a.get(attr, 0) for attr in atributos) / len(atributos), 2)

df = pd.DataFrame(atletas)

# ==========================================
# 📊 MÉTRICAS PRINCIPAIS (KPIs)
# ==========================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total de Atletas", len(df))
with col2:
    st.metric("Média Geral da Equipa", f"{df['media_geral'].mean():.2f}")
with col3:
    melhor_atleta = df.loc[df['media_geral'].idxmax()]
    st.metric("Melhor Atleta", melhor_atleta['nome'], f"⭐ {melhor_atleta['media_geral']}")
with col4:
    idade_media = int(df['idade'].mean())
    st.metric("Idade Média", f"{idade_media} anos")

st.markdown("---")

# ==========================================
# 🔍 BARRA LATERAL - FILTROS
# ==========================================
st.sidebar.header("🔍 Filtros de Scouting")

# Filtro por Posição - exclui Goleiro
posicoes_disponiveis = [p for p in df['posicao'].unique() if p.lower() != 'goleiro']
posicao_selecionada = st.sidebar.multiselect("Filtrar por Posição", posicoes_disponiveis, default=posicoes_disponiveis)

# Filtro por Idade
min_idade, max_idade = int(df['idade'].min()), int(df['idade'].max())
idade_filtro = st.sidebar.slider("Faixa de Idade", min_idade, max_idade, (min_idade, max_idade))

# Filtro por Média Mínima
media_minima = st.sidebar.slider("Média Geral Mínima", 0.0, 100.0, 0.0, 1.0)

# Aplicar Filtros
df_filtrado = df[
    (df['posicao'].isin(posicao_selecionada)) &
    (df['idade'] >= idade_filtro[0]) & (df['idade'] <= idade_filtro[1]) &
    (df['media_geral'] >= media_minima)
]

# ==========================================
# 📋 TABELA DE ATLETAS
# ==========================================
st.subheader(f"📋 Lista de Atletas Filtrados ({len(df_filtrado)})")

colunas_exibicao = ['codigo', 'nome', 'posicao', 'idade', 'media_geral', 'velocidade', 'forca', 'resistencia', 'tatico', 'tecnica', 'aberta', 'precisao']
colunas_disponiveis = [c for c in colunas_exibicao if c in df_filtrado.columns]

st.dataframe(
    df_filtrado[colunas_disponiveis].sort_values(by='media_geral', ascending=False),
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 📈 VISUALIZAÇÕES E GRÁFICOS
# ==========================================
st.markdown("---")
st.subheader("📊 Análise Comparativa de Atributos")

nomes_atletas = df_filtrado['nome'].tolist()
atletas_selecionados = st.multiselect(
    "Selecione atletas para comparar no gráfico:",
    options=nomes_atletas,
    default=nomes_atletas[:5] if len(nomes_atletas) >= 5 else nomes_atletas
)

if atletas_selecionados:
    df_grafico = df_filtrado[df_filtrado['nome'].isin(atletas_selecionados)]
    atributos_disponiveis = ['velocidade', 'forca', 'resistencia', 'tatico', 'tecnica', 'aberta', 'precisao']
    attrs_escolhidos = st.multiselect("Selecione os atributos:", options=atributos_disponiveis, default=atributos_disponiveis)

    if attrs_escolhidos:
        df_chart = df_grafico.set_index('nome')[attrs_escolhidos]
        st.bar_chart(df_chart)
else:
    st.info("Selecione pelo menos um atleta acima para visualizar o gráfico comparativo.")

# ==========================================
# 🏀 MAPA DE LÂNCIES (SHOT CHART)
# ==========================================
st.markdown("---")
st.subheader("🏀 Mapa de Lançamentos (Shot Chart)")

if 'lancamentos' in df_filtrado.columns and len(df_filtrado) > 0:
    atleta_para_visualizar = st.selectbox("Selecione um atleta para ver seu mapa de lançamentos:", df_filtrado['nome'].tolist())

    if atleta_para_visualizar:
        atleta_dados = df_filtrado[df_filtrado['nome'] == atleta_para_visualizar].iloc[0]
        lancamentos = atleta_dados.get('lancamentos', [])

        # Preparar dados para Plotly
        if lancamentos:
            try:
                import plotly.graph_objects as go
                from plotly.subplots import make_subplots

                xs = [l['x'] for l in lancamentos]
                ys = [l['y'] for l in lancamentos]
                cores = ['#1f77b4' if l['resultado'] == 'cesto' else '#d62728' for l in lancamentos]

                # Criar figura com fundo de meia quadra
                fig = go.Figure()

                # Adicionar fundo (meia quadra desenhada como retângulo)
                fig.add_shape(type="rect", x0=-25, y0=-2, x1=25, y1=10,
                              fillcolor="rgba(200,200,200,0.2)", line=dict(color="gray", width=2))

                # Cesto (linha)
                fig.add_shape(type="line", x0=-6, y0=0, x1=6, y1=0,
                              line=dict(color="green", width=4))

                # Pontos de lançamento
                fig.add_trace(go.Scatter(x=xs, y=ys, mode='markers',
                                         marker=dict(size=10, color=cores, opacity=0.8),
                                         name='Lançamentos', text=[l['resultado'] for l in lancamentos],
                                         hoverinfo='text'))

                # Eixos
                fig.update_layout(
                    title=f"Shot Chart - {atleta_para_visualizar}",
                    xaxis=dict(title='Distância Horizontal (m) - 0 = cesto', range=[-28, 28], showgrid=True),
                    yaxis=dict(title='Distância Vertical (m) - 0 = cesto', range=[-5, 12], scaleanchor="x", scaleratio=1),
                    xaxis_anchor="y",
                    plot_bgcolor='white',
                    width=800, height=500
                )

                # Legenda personalizada
                fig.add_trace(go.Scatter(x=[None], y=[None], mode='markers',
                                         marker=dict(size=10, color='#1f77b4'), name='Cesto'))
                fig.add_trace(go.Scatter(x=[None], y=[None], mode='markers',
                                         marker=dict(size=10, color='#d62728'), name='Falhou'))

                st.plotly_chart(fig, use_container_width=True)

                # Estatísticas rápidas
                acertos = sum(1 for l in lancamentos if l['resultado'] == 'cesto')
                total = len(lancamentos)
                st.caption(f"✅ {acertos} acertos de {total} lançamentos ({acertos/total*100:.1f}%)")

            except ImportError:
                st.warning("Instale o plotly: `pip install plotly`")
        else:
            st.info("Este atleta não possui dados de lançamentos cadastrados.")
else:
    st.info("Para visualizar os mapas de lançamentos, primeiro gere os dados com `python3 gerar_lancamentos.py`")

# ==========================================
# 🎥 EDITOR DE LANÇAMENTOS INTERATIVO
# ==========================================
st.markdown("---")
st.subheader("✏️ Editor de Lançamentos")

# Seletor de atleta
atleta_editor = st.selectbox(
    "Selecione o atleta para editar lançamentos:",
    df_filtrado['nome'].tolist() if not df_filtrado.empty else []
)

if atleta_editor:
    # Carregar dados do atleta
    atleta_info = df_filtrado[df_filtrado['nome'] == atleta_editor].iloc[0].to_dict()

    # Inicializar session state para lançamentos
    if 'lancamentos_editor' not in st.session_state:
        st.session_state.lancamentos_editor = atleta_info.get('lancamentos', [])

    # Mostrar estatísticas
    lancamentos = st.session_state.lancamentos_editor
    acertos = sum(1 for l in lancamentos if l.get('resultado') == 'cesto')
    falhas = sum(1 for l in lancamentos if l.get('resultado') == 'falhou')

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Lançamentos", len(lancamentos))
    with col2:
        st.metric("Acertos", acertos)
    with col3:
        st.metric("Taxa de Acerto", f"{(acertos/len(lancamentos)*100):.1f}%" if lancamentos else "N/A")

    # === MODOS DE EDIÇÃO ===
    st.markdown("---")

    modo = st.radio("Modo de Edição", [
        "📊 Visualizar/Modificar Existente",
        "➕ Adicionar Novo Lançamento",
        "🗑️ Limpar Todos os Lançamentos"
    ], horizontal=True)

    if modo == "📊 Visualizar/Modificar Existente":
        if lancamentos:
            # Mostrar tabela de lançamentos
            df_lanc = pd.DataFrame(lancamentos)
            df_lanc.index = df_lanc.index + 1  # Começar do 1
            st.dataframe(df_lanc, use_container_width=True, hide_index=False)

            # Selecionar lançamento para editar
            idx_to_edit = st.number_input(
                "Editar lançamento #",
                min_value=1,
                max_value=len(lancamentos),
                value=1,
                step=1
            )

            if 1 <= idx_to_edit <= len(lancamentos):
                lanc = lancamentos[idx_to_edit - 1]

                st.markdown("**Editar Lançamento Selecionado**")

                # Coordenadas - escala do campo (x: -25 a 25, y: -2 a 10)
                col_x, col_y = st.columns(2)
                with col_x:
                    novo_x = st.number_input("X (Horizontal, -25 a 25)",
                                            value=lanc['x'],
                                            step=0.1,
                                            format="%.2f")
                with col_y:
                    novo_y = st.number_input("Y (Vertical, -2 a 10)",
                                            value=lanc['y'],
                                            step=0.1,
                                            format="%.2f")

                # Resultado
                novo_resultado = st.selectbox(
                    "Resultado",
                    options=["cesto", "falhou"],
                    index=0 if lanc['resultado'] == 'cesto' else 1
                )

                if st.button("💾 Salvar Alteração"):
                    st.session_state.lancamentos_editor[idx_to_edit - 1] = {
                        'x': round(novo_x, 2),
                        'y': round(novo_y, 2),
                        'resultado': novo_resultado
                    }
                    st.success("✅ Lançamento atualizado!")
                    st.rerun()
        else:
            st.info("📋 Este atleta não possui lançamentos cadastrados.")

    elif modo == "➕ Adicionar Novo Lançamento":
        st.markdown("**Adicionar Novo Lançamento**")

        col_a, col_b = st.columns(2)
        with col_a:
            novo_x = st.number_input("X (Horizontal, -25 a 25)", value=0.0, step=0.5, format="%.2f", key="add_x")
        with col_b:
            novo_y = st.number_input("Y (Vertical, -2 a 10)", value=5.0, step=0.5, format="%.2f", key="add_y")

        novo_resultado = st.selectbox("Resultado", options=["cesto", "falhou"], key="add_resultado")

        if st.button("➕ Adicionar Lançamento"):
            if -25 <= novo_x <= 25 and -2 <= novo_y <= 10:
                st.session_state.lancamentos_editor.append({
                    'x': round(novo_x, 2),
                    'y': round(novo_y, 2),
                    'resultado': novo_resultado
                })
                st.success(f"✅ Lançamento adicionado: ({novo_x}, {novo_y}) - {novo_resultado}")
                st.rerun()
            else:
                st.error("❌ Coordenadas fora dos limites do campo!")

    elif modo == "🗑️ Limpar Todos os Lançamentos":
        st.warning("⚠️ Isso vai apagar TODOS os lançamentos deste atleta!")
        if st.button("🗑️ Sim, Apagar Tudo", type="secondary"):
            st.session_state.lancamentos_editor = []
            st.success("✅ Lançamentos limpos!")
            st.rerun()

    # Botão para salvar alterações no arquivo
    if st.button("💾 Salvar Lançamentos no Arquivo"):
        # Carregar todos os dados
        with open('data/atletas.json', 'r', encoding='utf-8') as f:
            todos_atletas = json.load(f)

        # Encontrar e atualizar o atleta
        for atleta in todos_atletas:
            if atleta['codigo'] == atleta_info['codigo']:
                atleta['lancamentos'] = st.session_state.lancamentos_editor
                break

        # Salvar
        with open('data/atletas.json', 'w', encoding='utf-8') as f:
            json.dump(todos_atletas, f, indent=2, ensure_ascii=False)

        st.success(f"✅ Lançamentos salvos para {atleta_editor}!")
        st.rerun()

# ==========================================
# 🎥 LINKS DE VÍDEOS DOS ATLETAS
# ==========================================
st.markdown("---")
st.subheader("🎥 Vídeos de Scouting")

if not df_filtrado.empty:
    atleta_video = st.selectbox("Selecione um atleta para ver o link do vídeo:", df_filtrado['nome'].tolist())
    if atleta_video:
        atleta_info = df_filtrado[df_filtrado['nome'] == atleta_video].iloc[0]
        st.markdown(f"**Atleta:** {atleta_info['nome']} ({atleta_info['posicao']})")
        st.markdown(f"🔗 **Link do Vídeo:** [Abrir Vídeo no YouTube]({atleta_info['video']})")
else:
    st.info("Nenhum atleta encontrado com os filtros atuais.")