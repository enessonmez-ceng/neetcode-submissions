# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        k = 1
        carry = 0
        digit = 0
        head = ListNode(0)
        res = head
        while l1 and l2:
            x = l1.val + l2.val + carry
            if x >= 10:
                digit = x % 10
                carry = 1
            else:
                digit = x
                carry = 0
            
            node = ListNode(digit)
            head.next = node
            head = node

            l1 = l1.next
            l2 = l2.next

        temp = None
        if l1:
            temp = l1
        elif l2:
            temp = l2

        while temp:
            x = temp.val + carry
            if x >= 10:
                digit = x%10
                carry = 1
            else:
                digit = x
                carry = 0

            node = ListNode(digit)
            head.next = node
            head = node

            temp = temp.next

        if carry == 1:
            node = ListNode(1)
            head.next = node
            head = node          
        return res.next