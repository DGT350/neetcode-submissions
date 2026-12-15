class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        #set the last index to -1 
        rightMax = -1 

        for i in range(len(arr) -1, -1, -1):
            #set the newMax to the greater number bewtween the current element and last greater number seen
            newMax = max(rightMax, arr[i])
            #Replace the current element with rightMax
            arr[i] = rightMax
            # Update rightMax for the next iteration
            rightMax = newMax
            


        return arr