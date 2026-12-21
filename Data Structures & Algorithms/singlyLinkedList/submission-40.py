class LinkNode:
   def __init__ (self, val, next_node = None):
    self.val = val
    self.next = next_node

class LinkedList:
    
    def __init__(self):
        self.head = LinkNode(-1)
        self.tail = self.head



    
    def get(self, index: int) -> int:
        curr = self.head.next 
        i = 0 
        while curr:
            if i == index:
                return curr.val
            curr = curr.next 
            i += 1
        return -1

    def insertHead(self, val: int) -> None:
        new_node = LinkNode(val)
        new_node.next = self.head.next
        self.head.next = new_node

        if not new_node.next:
            self.tail = new_node 



    def insertTail(self, val: int) -> None:

        self.tail.next = LinkNode(val)
        self.tail = self.tail.next 

    def remove(self, index: int) -> bool:
        i = 0
        #start at next node of the dummy node
        curr = self.head
        #traverse while index i is less than the target and curr is non empty 
        while i < index and curr:
            #set curr to next node
            curr = curr.next 
            i += 1 
            #if the next node is the last node
        if curr and curr.next:
          if curr.next == self.tail:
                #then set the previouse to the tail
            self.tail = curr
            #set the next node to the NULL
          curr.next = curr.next.next
            #return True if removed 
          return True 
              
        return False 


            

    def getValues(self) -> List[int]:
        curr = self.head.next
        res = []

        while curr: 
            res.append(curr.val)
            curr = curr.next

        return res
