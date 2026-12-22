class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        return [
            name
            for _, name in sorted(
                zip(heights, names), key=lambda pair: pair[0], reverse=True
            )
        ]