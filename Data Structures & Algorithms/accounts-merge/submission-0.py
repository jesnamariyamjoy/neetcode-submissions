from collections import defaultdict
from typing import List


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                parent[ra] = rb
            elif rank[ra] > rank[rb]:
                parent[rb] = ra
            else:
                parent[rb] = ra
                rank[ra] += 1

        email_to_acc: dict[str, int] = {}
        for i, account in enumerate(accounts):
            for email in account[1:]:
                if email in email_to_acc:
                    union(i, email_to_acc[email])
                else:
                    email_to_acc[email] = i

        merged_emails: dict[int, list[str]] = defaultdict(list)
        for email, acc_idx in email_to_acc.items():
            root = find(acc_idx)
            merged_emails[root].append(email)

        result: list[List[str]] = []
        for root, emails in merged_emails.items():
            name = accounts[root][0]
            result.append([name] + sorted(emails))

        return result