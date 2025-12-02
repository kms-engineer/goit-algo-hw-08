import heapq
import random

class KListsMerger:

    def __init__(self, lists: list[list]):
        self.lists = lists
        self.result = []

    def merge(self) -> list:
        if not self.lists:
            return []

        heap = []
        for list_idx, lst in enumerate(self.lists):
            if lst:
                heapq.heappush(heap, (lst[0], list_idx, 0))

        self.result = []
        while heap:
            val, list_idx, elem_idx = heapq.heappop(heap)
            self.result.append(val)

            next_idx = elem_idx + 1
            if next_idx < len(self.lists[list_idx]):
                heapq.heappush(heap, (self.lists[list_idx][next_idx], list_idx, next_idx))

        return self.result

    @staticmethod
    def generate_sorted_list(size: int, min_val: int = 0, max_val: int = 100) -> list:
        return sorted([random.randint(min_val, max_val) for _ in range(size)])


if __name__ == "__main__":
    print("Test 1: Manual lists")
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merger = KListsMerger(lists)
    print("Input:", lists)
    print("Output:", merger.merge())

    print("\nTest 2: Random lists")
    random_lists = [
        KListsMerger.generate_sorted_list(5),
        KListsMerger.generate_sorted_list(4),
        KListsMerger.generate_sorted_list(6)
    ]
    merger.lists = random_lists
    print("Input:", random_lists)
    print("Output:", merger.merge())