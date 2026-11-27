class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        myDict = set()
        for i in range(len(nums)):
            if nums[i] in myDict:
                return True
            myDict.add(nums[i])
        return False