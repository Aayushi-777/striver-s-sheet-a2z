class TreeNode:
    def __init__(self, data):
        self.data=data
        self.left=None
        self.right=None
class Solution:
    def build_tree(self, preorder):
        idx=0
        def solve(upper_bound):
            nonlocal idx
            if idx==len(preorder):
                return None
            if preorder[idx]>upper_bound:
                return None
            root=TreeNode(preorder[idx])
            idx+=1
            root.left=solve(root.data)
            root.right=solve(upper_bound)
            return root
        return solve(float("inf"))

from collections import deque
def level_order(root):
    if root is None:
        return []
    ans=[]
    q=deque([root])
    while q:
        node=q.popleft()
        ans.append(node.data)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return ans

if __name__=="__main__":
    sol=Solution()
    preorder = [8, 5, 1, 7, 10, 12]
    root=sol.build_tree(preorder)
    ans=level_order(root)
    print(ans)