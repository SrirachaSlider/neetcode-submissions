class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i, num in enumerate(nums):
            if i > 0 and num == nums[i - 1]:
                continue
            l = i + 1
            r = len(nums) - 1
            while l < r:
                mySum = num + nums[l] + nums[r]
                if mySum < 0:
                    l += 1
                elif mySum > 0:
                    r -= 1
                else:
                    res.append([num, nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
        return res

        '''
        values = set(nums)
        res = []
        for i in range(len(nums)):
            for j in range(i + 1, len(nums), 1):
                target = -(nums[i] + nums[j])
                if target in values and target is not nums[i] and target is not nums[j]:
                    triplet = sorted([nums[i], nums[j], -target])
                    if triplet not in res:
                        res.append(triplet)
        return res
        '''
