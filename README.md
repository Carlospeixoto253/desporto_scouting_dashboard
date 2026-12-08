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

## 🚀 Como Usar

### Pré-requisitos

Você precisa de:
- Python 3.7 ou superior
- (Navegador para abrir links do YouTube)

### Instalação

1. **Clone ou baixe o projeto**
   ```bash
   cd desporto_scouting_dashboard
   ```

2. **Verifique se o Python está instalado**
   ```bash
   python3 --version
   ```

### Como Rodar

#### Modo Completo (Dashboard Completo)
```bash
python3 analise_atletas.py
```

**Saída completa** com ranking, alertas, estatísticas e vídeos.

---

#### Modo Resumido (Fast Mode)
```bash
python3 analise_atletas.py --resumo
python3 analise_atletas.py -r
```

**Saída rápida** com:
- Top 5 atletas por média
- Atletas em destaque por posição
- Média geral do time
- Total de vídeos disponíveis

---

## 📂 Estrutura do Projeto

```
desporto_scouting_dashboard/
├── README.md                      <-- Este arquivo
├── analise_atletas.py              <-- Script principal
└── data/
    └── atletas.json                <-- Dados dos atletas (vídeos inclusos)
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
    "posicao": "Goleiro",
    "idade": 30,
    "velocidade": 80,
    "forca": 85,
    "resistencia": 88,
    "tatico": 90,
    "tecnica": 82,
    "aberta": 85,
    "video": "https://www.youtube.com/watch?v=seu_video_aqui"
  },
  {
    "codigo": "BBL051",
    "nome": "Outro Jogador",
    "posicao": "Pivot",
    "idade": 28,
    "velocidade": 60,
    "forca": 95,
    "resistencia": 92,
    "tatico": 85,
    "tecnica": 78,
    "aberta": 80
  }
]
```

### Regras:

- **Velocidade**: 0-100 (quanto maior, melhor)
- **Forca**: Importante do basquetebol adaptado para posse de bola
- **Resistência**: Atletas usam mais energia na cadeira
- **Tático**: Coordenação com a equipe
- **Técnica**: Controle na cadeira, passes, chutes
- **Aberta**: Visão, divisão de jogo
- **Video**: Valor atual vazio `"video": ""`, adicione link do YouTube quando disponível

---

### Atletas Atuais
- **82 atletas** (excluindo goleiros)
- **Precisão de lançamentos** calculada para cada atleta (acertos/total)
- **8 goleiros removidos** - esta ferramenta foca em jogadores de ataque/defesa

---

## 📋 Métodos do Script

O arquivo `analise_atletas.py` possui as seguintes funções:

| Função | Descrição |
|--------|-----------|
| `carregar_atletas(arquivo_json)` | Lê e valida o arquivo JSON |
| `calcular_media_atleta(atleta)` | Calcula média geral de um atleta |
| `ordenar_atletas_por_media(atletas)` | Ordena por média (maior → menor) |
| `encontrar_atletas_quebraria(atletas, limite_min)` | Encontra atletas com atributos baixos |
| `criar_dashboard(atletas, ...)` | Cria dashboard (modifica com tipo) |
| `criar_dashboard_texto(...)` | Dashboard limpo e completo |
| `criar_dashboard_resumo(...)` | Dashboard resumido rápido |
| `main()` | Função principal do programa |

---

## 💡 Personalização Sugerida

### Ajustar Limite Mínimo de Alertas

No script, altere a linha:
```python
atletas_quebraria = encontrar_atletas_quebraria(atletas, limite_min=70)
```

### Adicionar Mais Atributos

Edite o JSON e o script para incluir novas métricas.

### Salvar Dashboard em Arquivo

Adicionar função para salvar o resultado em:
- `.txt` → arquivo de texto
- `.csv` → tabela para Excel
- `.html` → página web

Exemplo:
```python
with open('relatorio_dashboard.txt', 'w') as f:
    f.write(dashboard_texto)
```

---

## 🎓 O Que Você Está Aprendendo

Este projeto ensina programação Python aplicando:

### Básico
- ✅ Variáveis e dicionários
- ✅ Listas e loops `for`
- ✅ Funções
- ✅ Arquivos (ler JSON)

### Intermediário
- ✅ Manipulação de dados
- ✅ Cálculos estatísticos (média)
- ✅ Ordenação de dados
- ✅ Tratamento de erros

### Avançado
- ✅ Interface em texto
- ✅ Formatação condicional
- ✅ Lógica de negócio (idade/hora)

---

## 🔮 Próxima Versão - Ideias

- [ ] Salvar relatório em arquivo automático
- [ ] Filtro por posição, idade, performance
- [ ] Exportar para CSV/Excel
- [ ] Interface visual com tabular
- [ ] Comparação time X time
- [ ] Bônus de posição (ex: pivot precisa mais de força)
- [ ] Rank por atributo específico

---

## 📞 Suporte / Comandos Úteis

```bash
# Modo completo
python3 analise_atletas.py

# Modo resumido
python3 analise_atletas.py -r

# Modo resumido (long option)
python3 analise_atletas.py --resumo
```

---

## 📄 Licença

Este projeto foi criado para fins educacionais e práticos.

---

## 🙏 Por que Scouting em Basquetebol Adaptado?

Essa ferramenta foi criada pensando specificamente no **basquetebol em cadeira de rodas**, desporto que:
- É muito competitivo a nível internacional
- Diferencia muito por atributos físicos (força resistência)
- Precisa de técnicos experientes para identificar talentos
- Pode salvar carreiras de atletas

Você não precisa ser jogador para entender os números!

---

**Desenvolvido com 💪 usando Python 3**

🤖 [Claude Code](https://claude.ai) - Assistente de Linguagens de Programação