#!/usr/bin/env python3
"""
Script para gerar relatório de inventory por mercado.
"""

import sys
import json
from pathlib import Path
from datetime import datetime

# Adiciona o diretório pai ao sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

def load_inventory_timeline(log_dir="logs"):
    """Carrega timeline de inventory."""
    log_path = Path(log_dir)
    timeline_files = sorted(log_path.glob("inventory_timeline_*.jsonl"), reverse=True)
    
    if not timeline_files:
        print("❌ Nenhum arquivo de inventory timeline encontrado")
        return None
    
    timeline_file = timeline_files[0]
    snapshots = []
    
    try:
        with open(timeline_file, 'r') as f:
            for line in f:
                if line.strip():
                    snapshots.append(json.loads(line))
    except Exception as e:
        print(f"❌ Erro ao carregar timeline: {e}")
        return None
    
    return snapshots, timeline_file

def generate_inventory_report(log_dir="logs"):
    """Gera relatório de inventory por mercado."""
    result = load_inventory_timeline(log_dir)
    if result is None:
        return
    
    snapshots, timeline_file = result
    
    if not snapshots:
        print("❌ Nenhum snapshot encontrado")
        return
    
    print("=" * 60)
    print("    INVENTORY REPORT BY MARKET")
    print("=" * 60)
    print(f"\nTimeline file: {timeline_file.name}")
    print(f"Total snapshots: {len(snapshots)}")
    
    # Pegar último snapshot
    last_snapshot = snapshots[-1]
    
    print("\n" + "=" * 60)
    print("    OVERALL METRICS")
    print("=" * 60)
    print(f"    Cash:                    ${last_snapshot.get('cash', 0):>10.2f}")
    print(f"    Total Inventory Value:   ${last_snapshot.get('total_inventory_value', 0):>10.2f}")
    print(f"    Total Invested:          ${last_snapshot.get('total_invested', 0):>10.2f}")
    print(f"    Unrealized PnL:          ${last_snapshot.get('unrealized_pnl', 0):>10.2f}")
    print(f"    Inventory Risk:           {last_snapshot.get('inventory_risk', 0):>10.2f}")
    print(f"    Delta Total:             {last_snapshot.get('delta_total', 0):>10.2f}")
    print(f"    Num Markets:             {len(last_snapshot.get('positions', {})):>10}")
    
    # Inventory por mercado
    positions = last_snapshot.get('positions', {})
    if positions:
        print("\n" + "=" * 60)
        print("    INVENTORY BY MARKET")
        print("=" * 60)
        
        for market_id, pos_data in sorted(positions.items()):
            if isinstance(pos_data, dict):
                yes_shares = pos_data.get('yes_shares', 0.0)
                no_shares = pos_data.get('no_shares', 0.0)
                yes_avg_price = pos_data.get('yes_avg_price', 0.0)
                no_avg_price = pos_data.get('no_avg_price', 0.0)
                yes_cost = pos_data.get('yes_cost', 0.0)
                no_cost = pos_data.get('no_cost', 0.0)
                delta = yes_shares - no_shares
                
                # Calcular inventory value (aproximação)
                current_price = yes_avg_price if yes_avg_price > 0 else 0.5
                inventory_value = (yes_shares * current_price) + (no_shares * (1.0 - current_price))
                
                print(f"\n    Market {market_id}:")
                print(f"      YES Shares:               {yes_shares:>10.2f}")
                print(f"      YES Avg Price:            ${yes_avg_price:>10.4f}")
                print(f"      YES Cost:                 ${yes_cost:>10.2f}")
                print(f"      NO Shares:                {no_shares:>10.2f}")
                print(f"      NO Avg Price:             ${no_avg_price:>10.4f}")
                print(f"      NO Cost:                  ${no_cost:>10.2f}")
                print(f"      Delta:                    {delta:>10.2f}")
                print(f"      Inventory Value:          ${inventory_value:>10.2f}")
    
    # Timeline summary
    if len(snapshots) > 1:
        first_snapshot = snapshots[0]
        print("\n" + "=" * 60)
        print("    TIMELINE SUMMARY")
        print("=" * 60)
        print(f"    First snapshot:")
        print(f"      Inventory Value:   ${first_snapshot.get('total_inventory_value', 0):>10.2f}")
        print(f"      Cash:              ${first_snapshot.get('cash', 0):>10.2f}")
        print(f"\n    Last snapshot:")
        print(f"      Inventory Value:   ${last_snapshot.get('total_inventory_value', 0):>10.2f}")
        print(f"      Cash:              ${last_snapshot.get('cash', 0):>10.2f}")
        
        inventory_change = last_snapshot.get('total_inventory_value', 0) - first_snapshot.get('total_inventory_value', 0)
        cash_change = last_snapshot.get('cash', 0) - first_snapshot.get('cash', 0)
        print(f"\n    Changes:")
        print(f"      Inventory Change:  ${inventory_change:>10.2f}")
        print(f"      Cash Change:       ${cash_change:>10.2f}")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Generate inventory report by market")
    parser.add_argument("--log-dir", type=str, default="logs", help="Log directory")
    args = parser.parse_args()
    
    generate_inventory_report(log_dir=args.log_dir)

