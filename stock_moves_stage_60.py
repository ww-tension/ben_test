def demo():
    """Примеры использования команд StockMoves."""
    print("=== StockMoves: примеры команд ===")
    print("$ add item 'Винт М6'")
    print("$ add lot 'Винт М6' qty=100 price=2.5")
    print("$ add receipt 'Винт М6' qty=50 price=3.0")
    print("$ add issue 'Винт М6' qty=20")
    print("$ show lots 'Винт М6'")
    print("$ report items")
    print()
    print("Структура партии:")
    print("  id, товар, дата, qty, price, сумма, остаток")
    print()
    print("Структура прихода/расхода:")
    print("  id, тип, товар, дата, qty, price")
    print()
    print("Команды:")
    print("  add item <название>       - создать товар")
    print("  add lot <товар> qty=<n>   - создать партию с остатком")
    print("  add lot <товар> qty=<n> price=<p> - партия с себестоимостью")
    print("  add receipt <товар> qty=<n> [price=<p>] - приход")
    print("  add issue <товар> qty=<n> - расход")
    print("  show lots <товар> - список партий")
    print("  report items - отчёт по остаткам и сумме")
    print("  help - эта справка")


def main() -> None:
    """Точка входа проекта StockMoves."""
    print("StockMoves: демонстрационный запуск")


if __name__ == "__main__":
    demo()
