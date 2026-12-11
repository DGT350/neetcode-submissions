class Solution:
    def isValid(self, s: str) -> bool:
        #initializing stack
        stack = []
        #hashmap 
        closeToOpen = {")" : "(", "]":"[","}" : "{"}

        #for loop to traverse through the string 
        for c in s:
            #if the closing character is in c 
            if c in closeToOpen:
                #then check if stack is not empty and check if the element in the stack is equal to the value of the key in the hashmap 
                if stack and stack[-1] == closeToOpen[c]:
                    #then remove the the top element 
                        stack.pop()
                #else if not then the string is invalid becaause theyre in oreder
                else:
                    return False
            #add the element to the stack if not a closing one
            else:
                stack.append(c)
        #return true if stack is empty else return false if stack has an element 
        return True if not stack else False
                