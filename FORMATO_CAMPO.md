# 🏀 FORMATO DO CAMPO DE BASQUETEBOL

## 📐 Especificações Técnicas

O campo de basquetebol foi atualizado para o padrão profissional.

### Coordenadas
- **Dimensões:** 48m × 32m (meia quadra ofensiva)
- **ViewBox:** `-25 -8 50 36` (coordenadas otimizadas)
- **Cesto:** No ponto (0, 15)
- **X:** [-24, 24] metros (largura)
- **Y:** [-4, 15] metros (altura)

### Visualização
```
     ←─────────────── 48m ───────────────→
     
  -4 ┌─────────────────────────────────┐
      │                                 │
      │         MEIA QUADRA             │ 15
      │        (Ofensiva)               │
      │          ╭───────╮              │
      │          │   🏀  │ ← Cesto      │
      │          ╰───────╯              │
  0  └─────────────────────────────────┘
```

## ✨ Melhorias Aplicadas

- **Borda arredondada** no campo (rx=2)
- **Arco do cesto** mais preciso
- **Aro do cesto** visível
- **Cores mais profissionais** (#1e3d59, #16a34a, #94a3b8)
- **Meia quadra destacada** com fundo diferenciado

## 📊 Coordenadas dos Lançamentos

### Sistema de Coordenadas
- **Origem (0,0):** Centro do campo
- **Cesto:** (0, 15) - 15 metros da linha de fundo
- **Limites X:** -24 a +24 metros
- **Limites Y:** -4 a +15 metros

### Exemplo de Lançamentos
```json
{
  "lancamentos": [
    {"x": 5.3, "y": 20.2, "resultado": "cesto"},  // Cesto de 3 pontos
    {"x": -3.47, "y": 8.25, "resultado": "cesto"}, // Cesto próximo
    {"x": -12.5, "y": 18.5, "resultado": "falhou"}  // Fora de jogo
  ]
}
```

## 🛠️ Como Atualizar os Dados

1. **Manter coordenadas válidas:** -24 ≤ x ≤ 24, -4 ≤ y ≤ 15
2. **Cesto está em (0, 15)** - acertos perto desse ponto são mais prováveis
3. **Use o editor no dashboard** para marcar novos lançamentos

## 📈 Visualização

O campo agora mostra:
- ✅ Arco completo do cesto
- ✅ Aro visível
- ✅ Cesta de madeira
- ✅ Meia quadra destacada
- ✅ Linhas de limite visíveis