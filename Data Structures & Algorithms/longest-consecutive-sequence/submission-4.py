class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums.sort()
        count = 1
        max_count = 1

        for i in range(len(nums) - 1):
            diff = nums[i + 1] - nums[i]

            if diff == 1:
                count += 1
            elif diff > 1:
                max_count = max(max_count, count)
                count = 1

        max_count = max(max_count, count)
        return max_count
            
            

        