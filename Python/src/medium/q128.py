class Solution:
    """
    Leetcode 128: Longest Consecutive Sequence
    """

    def longestConsecutive(self, nums: list[int]) -> int:
        # sliding window + hashset
        if not nums:
            return 0

        unique_nums = set(nums)

        max_len = 0

        # check whether each number can be start of a streak (aka a consecutive increasing sequence)
        # i.e. assume a full number table have these in nums: [1,2,3,4,5,100,101,102] -> 12345 is a streak
        for start in unique_nums:
            if start-1 not in unique_nums: 
                # there is a gap from previous streak (ie it's not in an existing streak in our nums)
                # n is eligible for becoming a start of a streak
                end = start + 1

                while end in unique_nums:
                    # check how long current streak can be
                    end += 1

                # compare with best length and replace if needed
                # end is the end of streak, end - start is length of current streak
                max_len = max(max_len, end - start)

        return max_len

if __name__ == "__main__":
    sol = Solution()
    print(sol.longestConsecutive([0,3,7,2,5,8,4,6,0,1]))