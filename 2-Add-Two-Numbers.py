# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# First way
node1 = ListNode(2)
node2 = ListNode(4)
node3 = ListNode(3)
node1.next = node2
node2.next = node3

# Second method
l1 = ListNode(2, ListNode(4, ListNode(3)))
l2 = ListNode(5, ListNode(6, ListNode(4)))

def listNode_to_list(listNode):
    current = listNode
    res = []
    while current:
        res.append(current.val)
        current = current.next
    return res

def list_to_listNode(arr):
    dummy = ListNode(0)
    current = dummy
    for val in arr:
        current.next = ListNode(val)
        current = current.next
    return dummy.next

def add_two_num(l1, l2):
    l1 = listNode_to_list(l1)
    l2 = listNode_to_list(l2)
    num1 = int("".join(str(x) for x in reversed(l1)))
    num2 = int("".join(str(x) for x in l2[::-1]))
    res = num1 + num2
    res = [int(c) for c in str(res)[::-1]]
    return list_to_listNode(res)

print(listNode_to_list(l1))
print(listNode_to_list(l2))
print(add_two_num(l1, l2))
