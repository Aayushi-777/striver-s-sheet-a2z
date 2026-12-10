from collections import deque
class TreeNode:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class Solution:
    def min_time(self, root, target):
        if root is None:
            return 0
        parent={}
        target_node=None
        q=deque([root])
        while q:
            node=q.popleft()
            if node.data==target:
                target_node=node
            if node.left:
                parent[node.left]=node
                q.append(node.left)
            if node.right:
                parent[node.right]=node
                q.append(node.right)
        if target_node is None:
            return 0
        q=deque([target_node])
        visited={target_node}
        time=0
        while q:
            size=len(q)
            burned=False
            for _ in range(size):
                node=q.popleft()
                if node.left and node.left not in visited:
                    visited.add(node.left)
                    q.append(node.left)
                    burned=True
                if node.right and node.right not in visited:
                    visited.add(node.right)
                    q.append(node.right)
                    burned=True
                if node in parent and parent[node] not in visited:
                    visited.add(parent[node])
                    q.append(parent[node])
                    burned=True
            if burned:
                time+=1
        return time

def build_tree(arr):
    if not arr or arr[0] is None:
        return None
    root=TreeNode(arr[0])
    q=deque([root])
    i=1
    while q and i<len(arr):
        node=q.popleft()
        if i<len(arr) and arr[i] is not None:
            node.left=TreeNode(arr[i])
            q.append(node.left)
        i+=1
        if i<len(arr) and arr[i] is not None:
            node.right=TreeNode(arr[i])
            q.append(node.right)
        i+=1
    return root

if __name__=="__main__":
    sol=Solution()
    arr=[1, 2, 3, 4, None, 5, 6, None, 7]
    target=1
    root=build_tree(arr)
    ans=sol.min_time(root, target)
    print(ans)
