#!/usr/bin/env python3
"""
Script standalone para análise EV do paper trading.
"""

import sys
from pathlib import Path

# Adiciona o diretório pai ao sys.path para que trading_bot_ltm seja importável
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

try:
    from trading_bot_ltm.ev_analysis import EVAnalyzer
except ImportError:
    print("Erro: Não foi possível importar EVAnalyzer. Certifique-se de que 'pandas' está instalado e o ambiente virtual está ativado.")
    print("Tente: source venv/bin/activate && python3 scripts/analyze_ev.py")
    sys.exit(1)

# Configura logging básico para o script
import logging
logging.basicConfig(level=logging.WARNING, format='%(levelname)s: %(message)s')

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Analyze paper trading EV")
    parser.add_argument("--log-dir", type=str, default="logs", help="Log directory")
    parser.add_argument("--trades", type=str, help="Specific trades CSV file to analyze")
    parser.add_argument("--scans", type=str, help="Specific scans CSV file to analyze")
    parser.add_argument("--list", action="store_true", help="List all available trades files")
    args = parser.parse_args()

    analyzer = EVAnalyzer(log_dir=args.log_dir)
    
    # Se --list, mostrar arquivos disponíveis
    if args.list:
        from pathlib import Path
        import csv
        log_dir = Path(args.log_dir)
        trades_files = sorted(log_dir.glob("trades_*.csv"), reverse=True)
        
        print("Arquivos de trades disponíveis:")
        print("=" * 60)
        for i, f in enumerate(trades_files[:20], 1):
            try:
                with open(f, 'r') as file:
                    reader = csv.DictReader(file)
                    rows = list(reader)
                    count = len(rows)
                print(f"{i}. {f.name} - {count} trades")
            except Exception as e:
                print(f"{i}. {f.name} - Erro ao ler: {e}")
        print("=" * 60)
        print("\nPara analisar um arquivo específico:")
        print(f"  python3 scripts/analyze_ev.py --trades logs/trades_YYYYMMDD_HHMMSS.csv")
        return 0
    
    # Se arquivo específico foi fornecido, usar ele
    if args.trades:
        from pathlib import Path
        trades_file = Path(args.trades)
        scans_file = Path(args.scans) if args.scans else None
        analysis = analyzer.analyze(trades_file=trades_file, scans_file=scans_file)
    else:
        analysis = analyzer.analyze()
    
    if analysis:
        print(analyzer.format_report(analysis))
        return 0
    else:
        print("❌ No trades found for EV analysis.")
        print("\n💡 Dica: Use --list para ver arquivos disponíveis")
        return 1

if __name__ == "__main__":
    sys.exit(main())

