# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, till_max):
            if not node :
                return 0
            is_good =1 if node.val>= till_max else 0
            new_max = max(till_max,node.val)
            left_good = dfs(node.left, new_max)
            right_good = dfs(node.right, new_max)

            return is_good+left_good +right_good
        return dfs(root,root.val)