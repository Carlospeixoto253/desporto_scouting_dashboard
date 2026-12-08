# 📋 Comandos para Testar o Dashboard de Scouting

Siga estes comandos na ordem no seu terminal do VS Code.

---

## 1. Instalar as dependências (executar uma única vez)

```bash
cd ~/desporto_scouting_dashboard && pip install streamlit plotly reportlab pandas kaleido
```

---

## 2. Gerar dados de lançamentos (mapa de shot chart)

```bash
cd ~/desporto_scouting_dashboard && python3 gerar_lancamentos.py
```

> Isso cria coordenadas simuladas de arremessos para todos os atletas.

---

## 3. Testar a exportação para PDF

```bash
cd ~/desporto_scouting_dashboard && python3 analise_atletas.py --pdf
```

> Será criado o arquivo `relatorio_scouting.pdf` na pasta do projeto.

---

## 4. Testar o modo resumo no terminal

```bash
cd ~/desporto_scouting_dashboard && python3 analise_atletas.py --resumo
```

---

## 5. Abrir o Dashboard Web (Streamlit)

```bash
cd ~/desporto_scouting_dashboard && python3 -m streamlit run app.py
```

> Uma aba do navegador abrirá em `http://localhost:8501`. Navegue até a sessão **🏀 Mapa de Lançamentos (Shot Chart)** para ver o gráfico interativo.