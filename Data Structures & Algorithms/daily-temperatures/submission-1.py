class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res=[0]*len(temperatures)
        stack=[]

        for i, temp in enumerate(temperatures):
            while stack and temp>temperatures[stack[-1]]:
                previdx=stack.pop()
                res[previdx]=i-previdx
            stack.append(i)
        return res
        