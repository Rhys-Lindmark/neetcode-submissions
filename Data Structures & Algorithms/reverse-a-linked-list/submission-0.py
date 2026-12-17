# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        currentNode = head 
        prevNode = None
        while currentNode != None:
            nextNode = currentNode.next
            currentNode.next = prevNode
            prevNode = currentNode
            currentNode = nextNode
        return prevNode

    def build(values: List[int]) -> Optional[ListNode]:
        head = None
        for v in reversed(values):
            head = ListNode(v, head)
        return head


    def to_pylist(head: Optional[ListNode]) -> List[int]:
        out = []
        while head:
            out.append(head.val)
            head = head.next
        return out

        