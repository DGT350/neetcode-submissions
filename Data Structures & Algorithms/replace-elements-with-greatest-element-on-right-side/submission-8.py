class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        maxright = -1 

        for i in range(len(arr) -1, -1, -1):
            newMax = max(maxright,arr[i])
            arr[i] = maxright
            maxright = newMax

        return arr
                