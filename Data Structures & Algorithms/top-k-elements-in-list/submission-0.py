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
        count = {}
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