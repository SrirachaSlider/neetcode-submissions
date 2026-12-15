class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        count = {}
        maxHeap = []
        for num in nums:
            count[num] = count.get(num, 0) + 1
            heapq.heappush(maxHeap, -count[num])
        returnList = []
        for i in range(k):
            returnList.append(-heapq.heappop(maxHeap))
        return returnList
        '''
        '''count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        maxHeap = []
        for num, freq in count.items():
            heapq.heappush(maxHeap, (-freq, num))

        returnList = []
        for i in range(k):
            freq, num = heapq.heappop(maxHeap)
            returnList.append(num)
        return returnList
        '''
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        for num, cnt in count.items():
            freq[cnt].append(num)

        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res