#!/usr/bin/env python3
"""
Script de teste para verificar se o InventoryManager está funcionando.
"""

import sys
from pathlib import Path

# Adiciona o diretório pai ao sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from trading_bot_ltm.inventory_model import InventoryManager

def test_inventory_manager():
    """Testa o InventoryManager com simulações."""
    print("=" * 60)
    print("TESTE: InventoryManager")
    print("=" * 60)
    
    # Criar manager
    manager = InventoryManager(initial_cash=10000.0, log_dir="logs")
    
    print(f"\n1. Estado inicial:")
    print(f"   Cash: ${manager.cash:.2f}")
    print(f"   Inventory value: ${manager.get_inventory_value('market1', 0.5):.2f}")
    
    # Simular fills
    print(f"\n2. Simulando fills:")
    
    # Fill 1: BUY 10 YES @ $0.50
    manager.update_on_fill("market1", "BUY", 0.50, 10.0, "order1")
    print(f"   BUY 10 YES @ $0.50")
    print(f"   Cash: ${manager.cash:.2f}")
    print(f"   Inventory: ${manager.get_inventory_value('market1', 0.50):.2f}")
    print(f"   Delta: {manager.get_delta('market1'):.2f}")
    
    # Fill 2: SELL 10 YES @ $0.52
    manager.update_on_fill("market1", "SELL", 0.52, 10.0, "order2")
    print(f"\n   SELL 10 YES @ $0.52")
    print(f"   Cash: ${manager.cash:.2f}")
    print(f"   Inventory: ${manager.get_inventory_value('market1', 0.52):.2f}")
    print(f"   Delta: {manager.get_delta('market1'):.2f}")
    
    # Fill 3: BUY 5 YES @ $0.51 (outro mercado)
    manager.update_on_fill("market2", "BUY", 0.51, 5.0, "order3")
    print(f"\n   BUY 5 YES @ $0.51 (market2)")
    print(f"   Cash: ${manager.cash:.2f}")
    print(f"   Inventory market2: ${manager.get_inventory_value('market2', 0.51):.2f}")
    
    # Snapshot
    print(f"\n3. Snapshot completo:")
    snapshot = manager.get_snapshot({"market1": 0.52, "market2": 0.51})
    print(f"   Total Inventory Value: ${snapshot.total_inventory_value:.2f}")
    print(f"   Total Invested: ${snapshot.total_invested:.2f}")
    print(f"   Unrealized PnL: ${snapshot.unrealized_pnl:.2f}")
    print(f"   Inventory Risk: {snapshot.inventory_risk:.2f}")
    print(f"   Delta Total: {snapshot.delta_total:.2f}")
    print(f"   Num Markets: {len(snapshot.positions)}")
    
    # Salvar snapshot
    manager.save_snapshot(snapshot)
    print(f"\n4. Snapshot salvo em logs/inventory_snapshots_*.csv")
    
    # Exportar timeline
    timeline_file = manager.export_timeline()
    print(f"5. Timeline exportada para: {timeline_file}")
    
    # Stats
    print(f"\n6. Estatísticas:")
    stats = manager.get_stats()
    print(f"   Total Fills: {stats['total_fills']}")
    print(f"   Num Markets: {stats['num_markets']}")
    print(f"   Current Cash: ${stats['current_cash']:.2f}")
    print(f"   Total Inventory Value: ${stats['total_inventory_value']:.2f}")
    
    print("\n" + "=" * 60)
    print("✅ TESTE CONCLUÍDO!")
    print("=" * 60)

if __name__ == "__main__":
    test_inventory_manager()

