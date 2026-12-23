from collections import defaultdict
from itertools import combinations
from typing import List


class Solution:
    def mostVisitedPattern(
        self, username: List[str], timestamp: List[int], website: List[str]
    ) -> List[str]:
        visits_by_user = defaultdict(list)
        for t, user, site in sorted(zip(timestamp, username, website)):
            visits_by_user[user].append(site)

        pattern_scores = defaultdict(int)
        for sites in visits_by_user.values():
            unique_patterns = set(combinations(sites, 3))
            for pattern in unique_patterns:
                pattern_scores[pattern] += 1

        best_pattern = min(
            pattern_scores, key=lambda pattern: (-pattern_scores[pattern], pattern)
        )
        return list(best_pattern)