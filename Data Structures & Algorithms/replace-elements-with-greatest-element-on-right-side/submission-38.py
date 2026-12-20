class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        #set right max -1
        rightMax = -1 

        #traverse through the array backwards 
        for i in range(len(arr) -1, -1,-1):
            #set newMax to max between 
            newMax = max(rightMax,arr[i])
            arr[i] = rightMax
            rightMax = newMax

        return arr