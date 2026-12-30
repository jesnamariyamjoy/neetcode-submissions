import heapq
from typing import List


class FoodRatings:
    def __init__(self, foods: List[str], cuisines: List[str], ratings: List[int]):
        self.food_info: dict[str, list] = {}
        self.cuisine_heaps: dict[str, list[tuple[int, str]]] = {}

        for food, cuisine, rating in zip(foods, cuisines, ratings):
            self.food_info[food] = [cuisine, rating]
            heap = self.cuisine_heaps.setdefault(cuisine, [])
            heapq.heappush(heap, (-rating, food))

    def changeRating(self, food: str, newRating: int) -> None:
        cuisine, _ = self.food_info[food]
        self.food_info[food][1] = newRating
        heapq.heappush(self.cuisine_heaps[cuisine], (-newRating, food))

    def highestRated(self, cuisine: str) -> str:
        heap = self.cuisine_heaps[cuisine]
        while heap:
            neg_rating, food = heap[0]
            if -neg_rating == self.food_info[food][1]:
                return food
            heapq.heappop(heap)
        return ""