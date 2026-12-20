class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = cnt = 0

        for num in nums:
            if num != 0:
                
                cnt +=1
                res = max(res,cnt)
            else:
                cnt = 0
        return max(res,cnt)