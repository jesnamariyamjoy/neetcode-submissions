class StockSpanner:
    def __init__(self) -> None:
        # Stack stores tuples of (price, span) in strictly decreasing price order
        self.stack: list[tuple[int, int]] = []

    def next(self, price: int) -> int:
        span = 1

        while self.stack and self.stack[-1][0] <= price:
            _, prev_span = self.stack.pop()
            span += prev_span

        self.stack.append((price, span))
        return span