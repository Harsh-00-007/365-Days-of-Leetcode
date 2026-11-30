from typing import List


class Solution:
    def totalHammingDistance(self, nums: List[int]) -> int:
        n = len(nums)
        total = 0

        # Check bits 0 through 30 (covers all 32-bit non-negative ints up to 2^31 - 1)
        for bit in range(31):
            ones = 0
            mask = 1 << bit
            for num in nums:
                if num & mask:
                    ones += 1
            zeros = n - ones
            total += ones * zeros

        return total