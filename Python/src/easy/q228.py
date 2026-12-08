class Solution:
    """
    Leetcode 228: Summary Ranges
    """

    def summaryRanges(self, nums: list[int]) -> list[str]:
        if not nums:
            return []
        
        result = []

        start = 0
        for end in range(len(nums)):
            if end == len(nums)-1 or (nums[end+1] - nums[end]) > 1:
                # capture window
                if start == end:
                    result.append(str(nums[end]))
                else:
                    result.append(f"{nums[start]}->{nums[end]}")

                start = end + 1
            else:
                # keep extending window
                continue

        return result