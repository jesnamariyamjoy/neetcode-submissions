from typing import List

class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        n = len(arr)
        if n < 2:
            return n
        
        up = 1      # Length of turbulent subarray ending with arr[i - 1] < arr[i]
        down = 1    # Length of turbulent subarray ending with arr[i - 1] > arr[i]
        max_len = 1
        
        for i in range(1, n):
            if arr[i] > arr[i - 1]:
                up = down + 1
                down = 1
            elif arr[i] < arr[i - 1]:
                down = up + 1
                up = 1
            else:
                up = 1
                down = 1
                
            max_len = max(max_len, up, down)
            
        return max_len