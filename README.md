# 🥅 Dashboard de Análise de Atletas - Basquetebol em Cadeira de Rodas

| 🎯 Scouting, | 🏀 Basquetebol Adaptado, | 📊 Dados, | 🎥 Vídeos |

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