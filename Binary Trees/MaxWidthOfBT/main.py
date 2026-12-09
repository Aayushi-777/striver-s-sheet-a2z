class TreeNode:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class Solution:
    def dfs(self, node, level, index, first, max_wid):
        if node is None:
            return
        if len(first)==level:
            first.append(index)
        width=index-first[level]+1
        max_wid[0]=max(max_wid[0], width)
        self.dfs(node.left, level+1, 2*index+1, first, max_wid)
        self.dfs(node.right, level+1, 2*index+2, first, max_wid)
    def width_of_bt(self, root):
        if root is None:
            return 0
        first=[]
        max_wid=[0]
        self.dfs(root, 0, 0, first, max_wid)
        return max_wid[0]

if __name__=="__main__":
    sol=Solution()
    root = TreeNode(1)
    root.left = TreeNode(3)
    root.right = TreeNode(2)
    root.left.left = TreeNode(5)
    root.left.right = TreeNode(3)
    root.right.right = TreeNode(9)
    print(sol.width_of_bt(root))
