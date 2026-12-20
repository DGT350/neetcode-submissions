class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        #initialize the cnt and res to 0
        res = cnt = 0
        #for loop to traverse through the array
        for num in nums:
            #if statement see if the number not equal to 0 
            if num !=0:
                #add to the counter
                cnt +=1
                #set res to max to compare between res and cnt 
                res = max(res,cnt)
            else:
                #if num is equal to 0 then restart 
                cnt = 0
        #return max(res,cnt) because res is set to zero 
        return res