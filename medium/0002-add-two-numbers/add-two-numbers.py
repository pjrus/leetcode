# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #digits are stored in reverse order.
        curr1 = l1
        nums1 = []
        while curr1 is not None:
            nums1.append(curr1.val)
            curr1 = curr1.next

        nums1 = nums1[::-1]
        num1 = 0

        print(nums1)
        for j in range(len(nums1)):
            d = (len(nums1)-j-1)
            num1 += (10**d)*nums1[j]
        print(num1)
        curr2 = l2
        nums2 = []
        while curr2 is not None:
            nums2.append(curr2.val)
            curr2 = curr2.next

        nums2 = nums2[::-1]
        num2 = 0
        for j in range(len(nums2)):
            d = (len(nums2)-j-1)
            num2 += (10**d)*nums2[j]

        res = str(num1+num2)
        dummy = ListNode(0)
        curr = dummy

        for digit in reversed(res):
            curr.next = ListNode(int(digit))
            curr = curr.next

        return dummy.next
