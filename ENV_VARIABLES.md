# 🔧 Variáveis de Ambiente

Documentação completa das variáveis de ambiente do projeto.

---

## 📋 Categorias

### API Credentials

```env
POLYMARKET_API_KEY=your_api_key_here
POLYMARKET_API_SECRET=your_api_secret_here
POLYMARKET_API_PASSPHRASE=your_passphrase_here
POLYMARKET_PRIVATE_KEY=your_private_key_here
POLYMARKET_SIGNATURE_TYPE=1
```

### Market Configuration

```env
POLYMARKET_MARKET_SLUG=btc-updown-15m-1234567890
POLYMARKET_MARKET_ID=
POLYMARKET_YES_TOKEN_ID=
POLYMARKET_NO_TOKEN_ID=
POLYMARKET_WS_URL=wss://ws-subscriptions-clob.polymarket.com
```

### Trading Parameters

```env
TARGET_PAIR_COST=0.99          # Custo máximo do par YES+NO
BALANCE_SLACK=0.15             # Tolerância de desbalanceamento
ORDER_SIZE=50                  # Tamanho da ordem
ORDER_TYPE=FOK                 # Tipo: FOK, GTC, FAK
YES_BUY_THRESHOLD=0.45         # Threshold para comprar YES
NO_BUY_THRESHOLD=0.45          # Threshold para comprar NO
```

### Risk Management

```env
MAX_DAILY_LOSS=100             # Perda máxima diária (0 = desabilitado)
MAX_POSITION_SIZE=500          # Tamanho máximo de posição (0 = desabilitado)
MAX_TRADES_PER_DAY=50          # Máximo de trades por dia (0 = desabilitado)
MIN_BALANCE_REQUIRED=10.0      # Saldo mínimo necessário
MAX_BALANCE_UTILIZATION=0.8    # Utilização máxima do saldo (80%)
```

### Market Maker (Bot 2)

```env
MM_BASE_SPREAD=0.02            # Spread base (2%)
MM_MAX_POSITION=100            # Posição máxima por lado
MM_REQUOTE_THRESHOLD=0.005     # Threshold de requote (0.5%)
MM_VOLATILITY_LOOKBACK=100    # Janela de volatilidade
```

### Logging

```env
LOG_LEVEL=INFO                 # DEBUG, INFO, WARNING, ERROR
LOG_FILE=logs/bot.log          # Arquivo de log
LOG_MAX_BYTES=10485760         # Tamanho máximo (10MB)
LOG_BACKUP_COUNT=5             # Número de backups
```

### LTM (Liquidity Time Model)

```env
USE_LTM=false                  # Habilitar LTM
LTM_POLICY_PATH=ltm_policy.yaml
LTM_USE_DECAY=true             # Usar modelo de decay
```

### Performance

```env
USE_WSS=true                   # Usar WebSocket
USE_UVLOOP=false               # Usar uvloop (requer instalação)
USE_ORJSON=false               # Usar orjson (requer instalação)
```

### Mode

```env
DRY_RUN=true                   # Paper trading (true) ou real (false)
VERBOSE=false                  # Logs verbosos
COOLDOWN_SECONDS=10            # Cooldown entre trades
SIM_BALANCE=1000               # Saldo simulado (paper trading)
```

### Statistics

```env
ENABLE_STATS=true              # Habilitar estatísticas
TRADE_LOG_FILE=trades.json     # Arquivo de log de trades
USE_RICH_OUTPUT=true           # Usar rich para output colorido
```

---

## 📝 Exemplo Completo

Crie um arquivo `.env` na raiz do projeto:

```env
# API
POLYMARKET_API_KEY=your_key
POLYMARKET_API_SECRET=your_secret
POLYMARKET_PRIVATE_KEY=your_private_key

# Trading
TARGET_PAIR_COST=0.99
ORDER_SIZE=50
DRY_RUN=true

# Logging
LOG_LEVEL=DEBUG

# Risk
MAX_DAILY_LOSS=100
```

---

**Última atualização:** Janeiro 2025

