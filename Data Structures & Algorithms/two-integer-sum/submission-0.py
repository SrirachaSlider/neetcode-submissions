class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            index = target - nums[i]
            if index in seen:
                return [seen[index], i]
            seen[nums[i]] = i