# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        subtree = root
        smaller = min(p.val, q.val)
        larger = max(p.val, q.val)
        while subtree:
            if subtree.val == p.val:
                return p
            elif subtree.val == q.val:
                return q
            curr = subtree.val
            if curr > smaller and curr < larger:
                return subtree
            elif curr < smaller:
                subtree = subtree.right
            else:
                subtree = subtree.left
        return subtree
        '''
        if root.val == p.val:
            return p
        elif root.val == q.val:
            return q
        smaller = min(p.val, q.val)
        larger = max(p.val, q.val)
        if smaller < root.val and larger > root.val:
            return root
        elif root.val < smaller:
            return self.lowestCommonAncestor(root.right, p, q)
        else:
            return self.lowestCommonAncestor(root.left, p, q)
        '''