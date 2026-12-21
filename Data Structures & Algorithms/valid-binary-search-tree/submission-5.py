# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        queue = deque([(root, float("-inf"), float("inf"))])
        while queue:
            n = len(queue)
            for _ in range(n):
                node, lbound, rbound = queue.popleft()
                if node.left:
                    if node.left.val >= node.val or node.left.val >= rbound or node.left.val <= lbound:
                        return False
                    queue.append((node.left, lbound, node.val))
                if node.right:
                    if node.right.val <= node.val or node.right.val <= lbound or node.right.val >= rbound:
                        return False
                    queue.append((node.right, node.val, rbound))
        return True
                