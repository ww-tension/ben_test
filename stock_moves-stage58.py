# === Stage 58: Добавь простую систему пользовательских представлений списка ===
# Project: StockMoves
class View:
    def __init__(self, name, body):
        self.name = name
        self.body = body

    def __call__(self, moves):
        return self.body(moves)


class ListView(View):
    def __init__(self, name, columns, render=None):
        super().__init__(name, self._build(columns, render))
        self.columns = columns
        self.render = render or self._default

    def _build(self, columns, render):
        def body(moves):
            lines = [self.render(moves, columns)]
            return "\n".join(lines)
        return body

    @staticmethod
    def _default(moves, columns):
        rows = []
        for m in moves:
            cells = []
            for col in columns:
                val = m.get(col)
                cells.append("" if val is None else str(val))
            rows.append("  ".join(cells))
        return "\n".join(rows)


VIEW = ListView("standard", ["date", "type", "qty", "balance"])
