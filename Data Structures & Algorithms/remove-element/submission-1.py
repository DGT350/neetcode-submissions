class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        #k will be used to update the number of duplicates 
        k = 0
        #for loop top traverse through the array
        for i in range(len(nums)):
            #if statement the current element nums[i] does not equal to val 
            if nums[i] != val:
                #
                nums[k] = nums[i]
                k += 1
        return k