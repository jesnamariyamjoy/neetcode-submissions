class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0
        
        # Shift both numbers right until they share the exact same prefix
        while left < right:
            left >>= 1
            right >>= 1
            shift += 1
            
        # Shift the common prefix back to its original bit position
        return left << shift