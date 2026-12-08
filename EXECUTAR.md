# 🚀 Como Executar o Scouting Dashboard

## 🐳 Método Docker (Recomendado para partilha)

```bash
docker build -t scouting-dashboard .
docker run -p 8501:8501 scouting-dashboard
```

Aceder: http://localhost:8501

---

## 💻 Método Local (sem Docker)

```bash
# Instalar dependências (só uma vez)
pip3 install streamlit pandas plotly

# Executar
cd /Users/carlospedrosousapeixoto/desporto_scouting_dashboard
python3 -m streamlit run app.py
```

Aceder: http://localhost:8501

---

## 🌐 Partilhar com colega

Enviar estes ficheiros ao colega:
- app.py
- data/ (pastas completas)
- requirements.txt

O colega corre:
```bash
pip3 install -r requirements.txt
python3 -m streamlit run app.py
```

Aceder em: http://LOCAL_IP:8501