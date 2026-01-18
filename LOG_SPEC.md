# 📋 Especificação de Logs - Polymarket Trading Bot

Este documento define o padrão de logging para o projeto.

---

## 📊 Formato Padrão

### Console (Tempo Real)

```
[LEVEL] | [TIMESTAMP] | [MODULE] | [MESSAGE]
```

**Exemplo:**
```
INFO    | 2025-01-16 10:30:15 | market_maker_bot | [MM CYCLE #183] mid=0.5170 | vol=0.0132 (high) | spread=1.60%
```

### Arquivo (Detalhado)

```
[TIMESTAMP] | [LEVEL] | [MODULE] | [FUNCTION:LINE] | [MESSAGE]
```

**Exemplo:**
```
2025-01-16 10:30:15.123 | DEBUG    | market_maker_bot | _log_mm_cycle:183 | [MM CYCLE #183] mid=0.5170 | vol=0.0132 (high) | base_spread=2.00% | adjusted_spread=1.60% | bid=0.5094 x 12 | ask=0.5254 x 12 | delta=0.00 | inventory=$0.00
```

### JSON Estruturado (Análise)

```json
{
  "timestamp": "2025-01-16T10:30:15.123Z",
  "event": "quote|fill|skip|snapshot|requote|order",
  "data": {
    "mid": 0.5170,
    "bid": 0.5094,
    "ask": 0.5254,
    "spread": 0.016,
    "volatility": 0.0132,
    "delta": 0.00,
    "inventory": 0.00
  }
}
```

---

## 🎯 Eventos Padrão

### `[MM CYCLE]` - Ciclo do Market Maker

**Quando:** A cada ciclo do market maker (~100ms)  
**Nível:** DEBUG  
**Módulo:** `market_maker_bot`

**Formato:**
```
[MM CYCLE #N] mid=X.XXXX | vol=X.XXXX (regime) | base_spread=X.XX% | adjusted_spread=X.XX% | bid=X.XXXX x SIZE | ask=X.XXXX x SIZE | delta=X.XX | inventory=$X.XX
```

**Campos:**
- `N`: Número do ciclo
- `mid`: Preço médio (mid price)
- `vol`: Volatilidade atual
- `regime`: Regime de volatilidade (`low`, `medium`, `high`)
- `base_spread`: Spread base configurado
- `adjusted_spread`: Spread ajustado pela volatilidade
- `bid`: Preço de compra (bid)
- `ask`: Preço de venda (ask)
- `SIZE`: Tamanho da ordem
- `delta`: Delta da posição (YES - NO)
- `inventory`: Valor total do inventory

**Exemplo:**
```
[MM CYCLE #183] mid=0.5170 | vol=0.0132 (high) | base_spread=2.00% | adjusted_spread=1.60% | bid=0.5094 x 12 | ask=0.5254 x 12 | delta=0.00 | inventory=$0.00
```

---

### `[SKIP]` - Decisão de Não Cotar

**Quando:** Bot decide não cotar por algum motivo  
**Nível:** DEBUG  
**Módulo:** `market_maker_bot`

**Formato:**
```
[SKIP] reason=REASON | delta=X.XX | inventory=$X.XX | vol=X.XXXX
```

**Razões comuns:**
- `delta_limit`: Delta muito alto (> 80% do máximo)
- `inventory_limit`: Inventory muito alto
- `volatility_too_high`: Volatilidade extrema (> 5%)
- `too_close_to_settlement`: Muito próximo do settlement (< 60s)
- `no_liquidity`: Sem liquidez suficiente
- `risk_limit`: Limite de risco atingido

**Exemplo:**
```
[SKIP] reason=delta_limit | delta=0.98 | inventory=$96.00 | vol=0.0123
```

---

### `[REQUOTE]` - Re-quote por Movimento de Preço

**Quando:** Preço moveu além do threshold de requote  
**Nível:** INFO  
**Módulo:** `order_manager` ou `market_maker_bot`

**Formato:**
```
[REQUOTE] price_move=X.XX% > threshold=X.XX% | old_price=X.XXXX | new_price=X.XXXX | market_id=XXX
```

**Exemplo:**
```
[REQUOTE] price_move=0.75% > threshold=0.50% | old_price=0.5170 | new_price=0.5209 | market_id=btc-updown-15m-1234567890
```

---

### `[FILL]` - Ordem Executada

**Quando:** Ordem foi executada (fill)  
**Nível:** INFO  
**Módulo:** `trading` ou `order_manager`

**Formato:**
```
[FILL] side=BUY/SELL | price=X.XXXX | size=X.XX | order_id=XXX | market_id=XXX | delta=X.XX
```

**Exemplo:**
```
[FILL] side=BUY | price=0.5094 | size=12.0 | order_id=0x123... | market_id=btc-updown-15m-1234567890 | delta=0.00
```

---

### `[SNAPSHOT]` - Snapshot Periódico

**Quando:** Snapshot periódico (a cada 1 segundo)  
**Nível:** INFO  
**Módulo:** `statistics`

**Formato JSON:**
```json
{
  "event": "snapshot",
  "timestamp": 1234567890.123,
  "pnl": 12.34,
  "inventory": 56.78,
  "total_trades": 42,
  "winning_trades": 32,
  "losing_trades": 10,
  "win_rate": 0.7619,
  "avg_pair_cost": 0.9876,
  "delta": 0.12,
  "active_orders": 2
}
```

---

### `[ORDER]` - Eventos de Ordem

**Quando:** Ordem criada, cancelada, ou atualizada  
**Nível:** INFO  
**Módulo:** `order_manager`

**Formato:**
```
[ORDER] action=CREATED/CANCELLED/UPDATED | side=BUY/SELL | price=X.XXXX | size=X.XX | order_id=XXX | market_id=XXX
```

**Exemplo:**
```
[ORDER] action=CREATED | side=BUY | price=0.5094 | size=12.0 | order_id=0x123... | market_id=btc-updown-15m-1234567890
```

---

### `[RISK]` - Alertas de Risco

**Quando:** Limites de risco próximos ou atingidos  
**Nível:** WARNING  
**Módulo:** `risk_manager`

**Formato:**
```
[RISK] type=TYPE | current=X.XX | limit=X.XX | pct=X.XX%
```

**Tipos:**
- `daily_loss`: Perda diária
- `position_size`: Tamanho de posição
- `trades_per_day`: Trades por dia
- `balance_utilization`: Utilização de saldo

**Exemplo:**
```
[RISK] type=daily_loss | current=$85.00 | limit=$100.00 | pct=85.00%
```

---

### `[WS]` - Eventos WebSocket

**Quando:** Eventos de conexão/reconexão WebSocket  
**Nível:** INFO/WARNING  
**Módulo:** `wss_market`

**Formato:**
```
[WS] event=CONNECTED/DISCONNECTED/RECONNECTING | market_id=XXX | attempt=N
```

**Exemplo:**
```
[WS] event=RECONNECTING | market_id=btc-updown-15m-1234567890 | attempt=3
```

---

## 📊 Níveis de Log

| Nível | Quando Usar | Exemplo |
|-------|-------------|---------|
| **DEBUG** | Ciclos MM, skips, decisões internas | `[MM CYCLE]`, `[SKIP]` |
| **INFO** | Fills, requotes, snapshots, ordens | `[FILL]`, `[REQUOTE]`, `[SNAPSHOT]` |
| **WARNING** | Limites próximos, reconexões | `[RISK]`, `[WS]` (reconexão) |
| **ERROR** | Erros de API, falhas não críticas | Erros de parsing, timeouts |
| **CRITICAL** | Falhas que param o bot | Erro fatal, sem conexão |

---

## 📁 Estrutura de Arquivos de Log

```
logs/
├── bot_20250116.log          # Log principal (rotação diária)
├── bot_20250115.log          # Backup anterior
├── trades.json               # Trades críticos (JSON)
├── structured_20250116.jsonl  # Logs estruturados (JSON Lines)
└── timeline_20250116.json    # Timeline de PnL + inventory
```

---

## 🔍 Análise de Logs

### Com pandas

```python
import pandas as pd
import json

# Carregar logs estruturados
logs = []
with open("logs/structured_20250116.jsonl") as f:
    for line in f:
        logs.append(json.loads(line))

df = pd.DataFrame(logs)
df['timestamp'] = pd.to_datetime(df['timestamp'])

# Análise de quotes
quotes = df[df['event'] == 'quote']
print(quotes.groupby('volatility_regime')['spread'].mean())
```

### Com grep (CLI)

```bash
# Ver todos os fills
grep "\[FILL\]" logs/bot_20250116.log

# Ver skips por razão
grep "\[SKIP\]" logs/bot_20250116.log | grep "reason=delta_limit"

# Ver requotes
grep "\[REQUOTE\]" logs/bot_20250116.log
```

---

## ✅ Checklist de Implementação

- [x] Todos os ciclos MM são logados
- [x] Todas as decisões de skip são logadas
- [x] Todos os fills são logados
- [x] Requotes são logados
- [x] Snapshots periódicos funcionando
- [x] Logs estruturados em JSON
- [x] Timeline de PnL funcionando
- [x] Rotação de logs configurada
- [x] Níveis de log configuráveis via env

---

**Última atualização:** Janeiro 2025

