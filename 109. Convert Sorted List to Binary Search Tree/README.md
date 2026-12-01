# 109. Convert Sorted List to Binary Search Tree

### Difficulty: Medium

## Description
Given the head of a singly linked list where elements are sorted in ascending order, convert it to a height-balanced binary search tree.

 
Example 1:


Input: head = [-10,-3,0,5,9]
Output: [0,-3,9,-10,null,5]
Explanation: One possible answer is [0,-3,9,-10,null,5], which represents the shown height balanced BST.


Example 2:


Input: head = []
Output: []


 
Constraints:


	The number of nodes in head is in the range [0, 2 * 104].
	-105 <= Node.val <= 105

## Submission Details
- **Status**: Accepted
- **Runtime**: 6
- **Memory**: 24168000
- **Language**: python3

## Code
```python3
class Solution:
    def sortedListToBST(self, head):
        nums = []
        while head:
            nums.append(head.val)
            head = head.next
        def build(l, r):
            if l > r:
                return None
            mid = (l + r) // 2
            root = TreeNode(nums[mid])
            root.left = build(l, mid - 1)
            root.right = build(mid + 1, r)
            return root
        return build(0, len(nums) - 1)
```
