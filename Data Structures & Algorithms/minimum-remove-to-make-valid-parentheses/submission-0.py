class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        open_stack = []
        invalid_indices = set()

        for i, ch in enumerate(s):
            if ch == "(":
                open_stack.append(i)
            elif ch == ")":
                if open_stack:
                    open_stack.pop()
                else:
                    invalid_indices.add(i)

        invalid_indices.update(open_stack)

        return "".join(ch for i, ch in enumerate(s) if i not in invalid_indices)