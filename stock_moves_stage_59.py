# === Stage 59: Добавь диагностику производительности основных операций ===
# Project: StockMoves
def perf_diagnostics(movements):
    print("ДИАГНОСТИКА ПРОИЗВОДИТЕЛЬНОСТИ")
    print("=" * 40)
    total = len(movements)
    by_type = {}
    by_date = {}
    for m in movements:
        t = m["type"]
        by_type[t] = by_type.get(t, 0) + 1
        by_date[m["date"]] = by_date.get(m["date"], 0) + 1
    print(f"Всего записей: {total}")
    print(f"Уникальных дат: {len(by_date)}")
    for t, c in sorted(by_type.items()):
        print(f"  приход/расход '{t}': {c}")
    slowest = {}
    for m in movements:
        key = m["date"]
        slowest[key] = slowest.get(key, 0) + 1
    top = sorted(slowest.items(), key=lambda x: -x[1])[:3]
    print("Топ-3 загруженные даты:")
    for d, c in top:
        print(f"  {d}: {c} записей")
    batch_size = max(1, total // 10)
    print(f"Рекомендованный размер батча: {batch_size}")
