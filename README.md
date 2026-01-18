# Polymarket Trading Bot & Backtest Framework

Sistema completo para **trading em tempo real** e **backtesting** de estratégias Delta-Neutral em mercados binários de 15 minutos do Polymarket (BTC, SOL, etc).

---

## 📋 Índice

- [Visão Geral](#visão-geral)
- [Funcionalidades](#funcionalidades)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Instalação](#instalação)
- [Trading em Tempo Real](#trading-em-tempo-real)
- [Backtesting](#backtesting)
- [Configuração](#configuração)
- [Estratégias](#estratégias)
- [LTM - Liquidity Time Model](#ltm---liquidity-time-model)
- [Exemplos de Uso](#exemplos-de-uso)

---

## 🎯 Visão Geral

Este projeto combina:

1. **Bot de Trading em Tempo Real** (`trading_bot_ltm/`)
   - Bot 1: Arbitragem simples (taker)
   - Bot 2: Market Maker (maker)
   - Suporte para múltiplos mercados
   - WebSocket em tempo real

2. **Framework de Backtesting** (`main.py`)
   - Backtest com dados históricos ou simulados
   - Análise de performance
   - Métricas avançadas
   - Visualizações

---

## ✨ Funcionalidades

### Trading em Tempo Real
- ✅ **Bot de Arbitragem** - Compra YES+NO quando spread < $1.00
- ✅ **Market Maker Bot** - Cria liquidez, quotes bid/ask
- ✅ **WebSocket em tempo real** - Atualizações instantâneas
- ✅ **Gestão de risco** - Stop loss, limites de posição
- ✅ **LTM (Liquidity Time Model)** - Adapta ao tempo restante
- ✅ **Multi-mercado** - BTC, SOL, ETH
- ✅ **Paper trading** - Teste sem risco

### Backtesting
- ✅ **Backtest básico** - Estratégia simples
- ✅ **Backtest com LTM** - Modelo temporal avançado
- ✅ **Coleta de dados** - API do Polymarket
- ✅ **Análise de spreads** - Estatísticas detalhadas
- ✅ **Métricas de performance** - Sharpe, drawdown, win rate
- ✅ **Relatórios visuais** - Gráficos e charts

---

## 📁 Estrutura do Projeto

```
bot-paper/
├── trading_bot_ltm/          # Bot de trading em tempo real
│   ├── simple_arb_bot.py     # Bot 1: Arbitragem
│   ├── market_maker_bot.py   # Bot 2: Market Maker
│   ├── config.py             # Configurações
│   ├── trading.py            # Cliente de trading
│   ├── risk_manager.py       # Gestão de risco
│   ├── wss_market.py         # WebSocket client
│   ├── ltm/                  # Liquidity Time Model
│   │   ├── collector.py
│   │   ├── policy.py
│   │   ├── decay.py
│   │   └── bandit.py
│   └── mm/                   # Market Making modules
│       ├── volatility.py
│       ├── delta_hedge.py
│       └── order_manager.py
│
├── src/                      # Framework de backtesting
│   ├── backtest_engine.py
│   ├── ltm_backtest_engine.py
│   ├── data_collector.py
│   ├── market_analyzer.py
│   ├── metrics.py
│   ├── visualizer.py
│   └── ltm/                  # LTM para backtest
│
├── config/                   # Configurações
│   ├── settings.py
│   ├── risk_params.py
│   └── ltm_policy.yaml
│
├── data/                     # Dados
│   ├── raw/                  # Dados brutos
│   ├── processed/            # Dados processados
│   └── results/              # Resultados
│
├── main.py                   # CLI para backtesting
├── requirements.txt
└── README.md
```

---

## 🚀 Instalação

### Requisitos
- Python 3.9+
- pip

### Passo a passo

```bash
# 1. Clone o repositório
cd /root/bot-paper

# 2. Crie e ative ambiente virtual
python3 -m venv venv
source venv/bin/activate

# 3. Instale dependências
pip install -r requirements.txt
```

### Dependências principais
```
httpx>=0.25.0          # HTTP client
pandas>=2.0.0          # Data manipulation
numpy>=1.24.0          # Numerical computing
matplotlib>=3.7.0      # Visualization
websockets>=12.0       # WebSocket client
python-dotenv          # Environment variables
```

---

## 🤖 Trading em Tempo Real

### Bot 1: Arbitragem Simples

Estratégia: Compra YES + NO quando `Preço YES + Preço NO < $1.00`

```bash
# Ativar ambiente virtual
source venv/bin/activate

# Executar bot
python -m trading_bot_ltm
```

**Configuração** (`.env` ou `trading_bot_ltm/.env`):
```env
POLYMARKET_API_KEY=your_key
POLYMARKET_API_SECRET=your_secret
POLYMARKET_PRIVATE_KEY=your_private_key
POLYMARKET_MARKET_SLUG=btc-updown-15m-1234567890
TARGET_PAIR_COST=0.99
ORDER_SIZE=50
DRY_RUN=true  # Paper trading
```

### Bot 2: Market Maker

Estratégia: Cria liquidez, quotes bid/ask, ajusta spread por volatilidade

```bash
# Executar market maker bot
python -m trading_bot_ltm.market_maker_bot
```

**Configuração adicional**:
```env
MM_BASE_SPREAD=0.02
MM_MAX_POSITION=100
MM_REQUOTE_THRESHOLD=0.005
USE_WSS=true
```

### Comparação dos Bots

| Aspecto | Bot 1 (Arbitrage) | Bot 2 (Market Maker) |
|---------|-------------------|----------------------|
| Tipo | Taker (FOK) | Maker (GTC) |
| Profit/trade | ~2-4% | ~0.3-1% |
| Trades/hora | 5-20 | 50-200 |
| Risco | Baixo | Médio |
| Capital mínimo | $100 | $500+ |
| Complexidade | Simples | Avançado |

---

## 📊 Backtesting

### Comandos Disponíveis

```bash
# Ver todos os comandos
python main.py --help
```

### 1. Coletar Dados

```bash
# Coletar últimos 90 dias de mercados SOL
python main.py collect --days 90 --asset SOL

# Coletar com histórico de preços
python main.py collect --days 90 --asset BTC --fetch-prices
```

### 2. Analisar Dados

```bash
# Análise padrão
python main.py analyze

# Com arquivos específicos
python main.py analyze \
  --markets data/raw/btc_markets.csv \
  --prices data/processed/btc_prices.parquet
```

### 3. Backtest Básico

```bash
# Backtest simples
python main.py backtest --capital 5000

# Com parâmetros customizados
python main.py backtest \
  --capital 10000 \
  --spread-threshold -0.02 \
  --max-exposure 0.8
```

### 4. Backtest com LTM

```bash
# LTM básico
python main.py ltm-backtest --capital 5000

# LTM com bandit learning
python main.py ltm-backtest \
  --capital 10000 \
  --use-bandit \
  --policy config/ltm_policy.yaml
```

### 5. Teste Rápido (Dados Simulados)

```bash
# Teste básico
python main.py test --capital 5000

# Teste LTM com comparação
python main.py ltm-test --capital 5000 --n-markets 200
```

---

## ⚙️ Configuração

### Parâmetros de Risco (`config/risk_params.py`)

```python
class RiskParams:
    # Spread
    MIN_SPREAD_TO_ENTER = -0.02    # YES + NO < 0.98
    TARGET_SPREAD = -0.03
    
    # Posição
    MAX_PER_MARKET_PCT = 0.15      # 15% do capital
    MAX_PER_MARKET_USD = 750
    MIN_ORDER_SIZE = 10
    
    # Exposição
    MAX_TOTAL_EXPOSURE = 0.70      # 70% máximo
    MAX_ACTIVE_MARKETS = 5
    
    # Tempo
    MIN_TIME_REMAINING = 120       # 2 min antes do fim
    
    # Stop Loss
    STOP_LOSS_PCT = 0.10           # 10%
```

### Configuração do Bot (`.env`)

```env
# API
POLYMARKET_API_KEY=your_key
POLYMARKET_API_SECRET=your_secret
POLYMARKET_PRIVATE_KEY=your_private_key

# Mercado
POLYMARKET_MARKET_SLUG=btc-updown-15m-1234567890
POLYMARKET_YES_TOKEN_ID=token_id
POLYMARKET_NO_TOKEN_ID=token_id

# Trading
TARGET_PAIR_COST=0.99
ORDER_SIZE=50
ORDER_TYPE=FOK
DRY_RUN=true

# Risk
MAX_DAILY_LOSS=100
MAX_POSITION_SIZE=500
MAX_TRADES_PER_DAY=50

# LTM
USE_LTM=true
LTM_POLICY_PATH=ltm_policy.yaml
```

---

## 📈 Estratégias

### Estratégia Delta-Neutral (Arbitragem)

**Como funciona:**

Em mercados binários do Polymarket:
- **YES** = aposta que vai subir
- **NO** = aposta que vai descer
- No settlement: um paga **$1.00**, outro paga **$0.00**

**Oportunidade:**
```
Preço YES + Preço NO < $1.00
```

**Exemplo:**
```
YES = $0.48
NO  = $0.49
Total = $0.97 (spread de -$0.03)

Comprar 100 YES + 100 NO = $97.00
Settlement (qualquer resultado) = $100.00
Lucro garantido = $3.00 (3.1% ROI)
```

### Market Making

**Como funciona:**

1. Calcula mid price do mercado
2. Ajusta spread baseado em volatilidade
3. Coloca bid e ask simultaneamente
4. Mantém posição delta-neutral
5. Re-quota quando preço move

**Vantagens:**
- Mais trades (mais volume)
- Cria liquidez
- Menor risco por trade
- Melhor para mercados líquidos

---

## 🕐 LTM - Liquidity Time Model

O LTM adapta o comportamento baseado no **tempo restante** do mercado.

### Fases do Mercado (15 buckets de 60s)

| Bucket | Tempo Restante | Fase | Comportamento |
|--------|----------------|------|---------------|
| 0-4 | 600-900s | EARLY | Conservador |
| 5-10 | 240-600s | MIDDLE | Agressivo |
| 11-12 | 120-240s | LATE | Conservador |
| 13-14 | 0-120s | FINAL | Stop trading |

### Por que LTM?

- **Início**: Liquidez ainda se formando → conservador
- **Meio**: Melhor liquidez e spreads → agressivo
- **Final**: Risco de não conseguir fechar → para trading

### Usar LTM

```bash
# No bot de trading
USE_LTM=true

# No backtest
python main.py ltm-backtest --capital 5000
```

---

## 💡 Exemplos de Uso

### Pipeline Completo

```bash
# 1. Coletar dados
python main.py collect --days 30 --asset BTC --fetch-prices

# 2. Analisar
python main.py analyze

# 3. Backtest
python main.py ltm-backtest --capital 10000 --use-bandit

# 4. Trading em tempo real (paper)
python -m trading_bot_ltm
```

### Paper Trading

```bash
# Bot de arbitragem em modo paper
DRY_RUN=true python -m trading_bot_ltm

# Market maker em modo paper
DRY_RUN=true python -m trading_bot_ltm.market_maker_bot
```

### Análise de Logs

```bash
# Analisar trades do bot
python -m trading_bot_ltm.analyze_logs logs/
```

---

## 📊 Métricas

### Métricas de Performance

| Métrica | Descrição |
|---------|-----------|
| Total Return | Retorno total % |
| Sharpe Ratio | Retorno ajustado ao risco |
| Max Drawdown | Maior queda |
| Win Rate | % trades lucrativos |
| Profit Factor | Lucros / Perdas |
| Avg Pair Cost | Custo médio do par YES+NO |

---


## 📝 Notas

- **Paper Trading**: Sempre teste em `DRY_RUN=true` primeiro
- **Capital Mínimo**: Recomendado $500+ para market making
- **Latência**: Importante para market making, menos crítico para arbitragem
- **Múltiplos Mercados**: Bot 2 suporta operar vários mercados simultaneamente

---

## 📄 Licença

MIT License

---

**Desenvolvido com Claude + Leandro - Janeiro 2025**
