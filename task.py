import heapq


class CableConnector:

    def __init__(self, cables: list[int]):
        self.cables = cables

    def connect(self) -> int:
        if len(self.cables) <= 1:
            return 0

        heap = self.cables.copy()
        heapq.heapify(heap)
        total_cost = 0

        while len(heap) > 1:
            first = heapq.heappop(heap)
            second = heapq.heappop(heap)
            merged = first + second
            heapq.heappush(heap, merged)
            total_cost += merged

        return total_cost


if __name__ == "__main__":
    cables = [5, 1, 2, 14, 4, 9, 8, 10]

    connector = CableConnector(cables)
    result = connector.connect()

    print(f"Cables: {cables}")
    print(f"Minimum cost: {result}")