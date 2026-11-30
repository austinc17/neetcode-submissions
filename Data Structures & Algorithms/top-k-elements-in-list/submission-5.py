class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts={}
        for number in nums:
            counts[number]=counts.get(number,0)+1
        
        buckets=[[] for _ in range(len(nums)+1)]
        for number, freq in counts.items():
            buckets[freq].append(number)
        
        res=[]
        for freq in range(len(buckets)-1,0,-1):
            for number in buckets[freq]:
                res.append(number)
                if len(res)==k:
                    return res
        return res

        