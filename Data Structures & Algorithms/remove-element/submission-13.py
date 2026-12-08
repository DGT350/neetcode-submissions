class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        #set counter to 0
        k = 0 
        #for loop to traverse through the array
        for i in range(len(nums)):
            #if the current element is not equal to the value
            if nums[i] != val:
                #move the element to kth position
                nums[k] = nums[i]
                #add one to the counter
                k += 1
        return k
        