# 📤 Como Partilhar o Scouting Dashboard

## 🐳 Opção 1: Docker (Recomendado)

### Passos para construir e correr:

```bash
# 1. Entrar na pasta do projecto
cd desporto_scouting_dashboard

# 2. Construir a imagem Docker
docker build -t scouting-dashboard .

# 3. Correr o container
docker run -p 8501:8501 scouting-dashboard
```

### Como aceder:

- **Tu** acedes a: `http://localhost:8501`
- **Colega** acede a: `http://TEU_IP_LOCAL:8501`

### Para descobrir o teu IP local:

```bash
# No macOS/Linux
ifconfig | grep "inet " | grep -v 127.0.0.1

# No Windows
ipconfig
```

## ☁️ Opção 2: Streamlit Community Cloud (Grátis!)

1. Criar conta em: https://streamlit.io/cloud
2. Fazer push do projecto para GitHub
3. Connectar o repositorio ao Streamlit Cloud
4. Dashboard fica online automaticamente

## 💡 Como o colega acede:

- Depois de correr `docker run`, o colega pode aceder ao teu IP local
- Ou se usares Streamlit Cloud, partilha a URL pública

## 📱 Aplicações incluídas no Docker:

✅ Dashboard de atletas completo  
✅ Shot Charts (mapas de lançamentos)  
✅ Editor de lançamentos  
✅ Filtros avançados  
✅ Exportação de dados