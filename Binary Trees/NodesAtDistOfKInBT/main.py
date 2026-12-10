class TreeNode:
    def __init__(self, data):
        self.data=data
        self.left=None
        self.right=None
class Solution:
    def distance_k(self, root, target, k):
        ans=[]
        def find_target(node):
            if node is None:
                return -1
            if node.data==target:
                collect(node, k)
                return 0
            left_dist=find_target(node.left)
            if left_dist!=-1:
                if left_dist+1==k:
                    ans.append(node.data)
                else:
                    collect(node.right, k-left_dist-2)
                return left_dist+1
            right_dist=find_target(node.right)
            if right_dist!=-1:
                if right_dist+1==k:
                    ans.append(node.data)
                else:
                    collect(node.left, k-right_dist-2)
                return right_dist+1
            return -1
        def collect(node, dist):
            if node is None or dist<0:
                return
            if dist==0:
                ans.append(node.data)
                return 
            collect(node.left, dist-1)
            collect(node.right, dist-1)
        find_target(root)
        return ans

if __name__=="__main__":
    sol=Solution()
    root = TreeNode(3)
    root.left = TreeNode(5)
    root.right = TreeNode(1)
    root.left.left = TreeNode(6)
    root.left.right = TreeNode(2)
    root.right.left = TreeNode(0)
    root.right.right = TreeNode(8)
    root.left.right.left = TreeNode(7)
    root.left.right.right = TreeNode(4)
    target=5
    k=2
    ans=sol.distance_k(root, target, k)
    print(ans)
