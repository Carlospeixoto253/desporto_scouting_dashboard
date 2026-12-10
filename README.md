# 🥅 Dashboard de Análise de Atletas - Basquetebol em Cadeira de Rodas

| 🎯 Scouting, | 🏀 Basquetebol Adaptado, | 📊 Dados, | 🎥 Vídeos |

---

## 🤝 Partilha com o Colega

Este projeto pode ser partilhado de duas formas:

### 1. Via Docker (Partilha Local)
```bash
# Correr o dashboard
docker build -t scouting-dashboard .
docker run -p 8501:8501 scouting-dashboard

# O colega acede ao teu IP local: http://TEU_IP:8501
```

### 2. Via Streamlit Community Cloud (Recomendado)
1. Faz push do projeto para GitHub (ver abaixo)
2. Criar conta em [streamlit.io/cloud](https://streamlit.io/cloud)
3. Connectar o repositório
4. Dashboard fica online automaticamente

---

## 👥 Colabore no GitHub

```bash
# 1. Fork ou clone
git clone https://github.com/Carlospeixoto253/desporto_scouting_dashboard.git
cd desporto_scouting_dashboard

# 2. Criar branch para novas funcionalidades
git checkout -b minha-funcionalidade

# 3. Fazer alterações e commit
git add .
git commit -m "Descrição das alterações"
git push origin minha-funcionalidade

# 4. Criar Pull Request no GitHub
```

---

## 📌 O Que É Este Projeto?

Este é uma ferramenta de **análise e scouting** para basquetebol em cadeira de rodas (sem goleiros). O sistema lê dados de performance de atletas e gera dashboards profissionais para ajudam técnicos e diretores na seleção e avaliação.

---

## 🔍 Funcionalidades Principais

### ✅ Included
- **Análise por Atributos**: Velocidade, Força, Resistência, Tática, Técnica, Abertura
- **Cálculo de Médias**: média geral por atleta e por posição
- **Ordenação Automática**: ranking por performance (do melhor para o pior)
- **Identificação de Alertas**: atletas com atributos abaixo do limite mínimo
- **Links de Vídeo**: links do YouTube para cada atleta
- **Dashboard Resumido**: versão rápida com dados principais
- **Estatísticas Gerais**: média do time por atributo

### 📊 Quais Métricas Importam no Basquetebol Adaptado?

| Atributo | Importância | Explicação |
|----------|------------|------------|
| **Velocidade** | Muito Alta | Driblear, chutes rápidos, movimento rápido na quadra |
| **Força** | Essencial | Empurrar na posse de bola, luta física na cadeira |
| **Resistência** | Alta | Jogos prolongados, stamina de longa duração |
| **Tático** | Moderada | Coordenar movimento com a equipe |
| **Técnica** | Alta | Passe preciso, controle na cadeira |
| **Aberta** | Alta | Boa visão, ataque em angulares |

- **Precisão de lançamentos**: estatística por atleta (acertos/total × 100)

**Dica**: No basquetebol adaptado, diferente do basquetebol tradicional, jogos podem durar bem mais tempo devido às demandas físicas.

---

## 🚀 Como Executar (Dashboard Web)

### Opção 1: Streamlit (Recomendado)
```bash
pip3 install streamlit pandas plotly
streamlit run app.py
```
Acede em: http://localhost:8501

### Opção 2: Docker
```bash
docker build -t scouting-dashboard .
docker run -p 8501:8501 scouting-dashboard
```

### Opção 3: HTML Estático
Abrir `dashboard.html` no navegador (dados embutidos).

---

## 📂 Estrutura do Projeto

```
desporto_scouting_dashboard/
├── README.md                          <-- Este arquivo
├── app.py                              <-- App principal Streamlit (interactive)
├── dashboard.html                      <-- Versão HTML estática
├── Dockerfile                          <-- Para Dockerização
├── requirements.txt                  <-- Dependências Python
├── data/atletas.json                 <-- Dados dos atletas
├── PARTILHAR.md                      <-- Guia para partilhar
└── EXECUTAR.md                       <-- Guia de execução
```

---

## 📝 Como Adicionar Novos Atletas

### Editar o Arquivo `data/atletas.json`

Abra o arquivo e adicione novos atletas:

```json
[
  {
    "codigo": "BBL050",
    "nome": "Novo Atleta",
    "posicao": "Extremo Direito",
    "idade": 25,
    "velocidade": 85,
    "forca": 78,
    "resistencia": 82,
    "tatico": 75,
    "tecnica": 80,
    "aberta": 77,
    "precisao": 88,
    "video": "https://www.youtube.com/watch?v=video aqui",
    "lancamentos": []
  }
]
```

---

## 🎥 ARQUIVOS PARA EDIÇÃO DE VÍDEO

A pasta `video_cuts/` contém todas as versões cortadas e editáveis para vídeo. Abra o arquivo `INDEX.HTML` para navegar entre todos.

### Fluxo Sugerido para Vídeo:

1. **Abertura (5s)** - `quick_transition.html`
2. **Resumo Executivo (8s)** - `summary_cards.html`
3. **Tabela de atletas (6s)** - `dashboard_clipped.html`
4. **Shot Chart (12s)** - `shot_chart_viewer.html` ou `shot_chart_interactive.html`
5. **Comparação (10s)** - `comparacao_atletas.html` ou `comparison_split.html`
6. **Stats em tempo real (live)** - `stats_overlay.html`
7. **Tela Final (5s)** - `fullscreen_stats.html`
8. **Exportação (5s)** - `export_tools.html`

## 📦 Ficheiros Criados para Partilha

| Ficheiro | Propósito |
|----------|-----------|
| `Dockerfile` | Build Docker |
| `requirements.txt` | Dependências Python |
| `.dockerignore` | Ignorar ficheiros no build |
| `PARTILHAR.md` | Guia para partilhar |
| `EXECUTAR.md` | Guia de execução |

---

**Desenvolvido com 💪 usando Python 3**

🤖 [Claude Code](https://claude.ai) - Assistente de Linguagens de Programação