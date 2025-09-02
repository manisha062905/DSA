from collections import deque

class BinaryTreeNode:
    def __init__(self,data):
        self.value=data
        self.left=None
        self.right=None

def inorder(node):
    # print("Inorder")
    if node:
        inorder(node.left)
        print(node.value, end=' ')
        inorder(node.right)

        
def preorder(node):
    # print("Preorder")
    if node:
        print(node.value,end=' ')
        preorder(node.left)
        preorder(node.right)
def postorder(node):
    if node:
        preorder(node.right)
        preorder(node.left)
        print(node.value,end=' ')

def level_order_traversal(root):
    if not root:
        return []
    queue = deque([root])
    res=[]
    while queue:
        node = queue.popleft()
        res.append(node.value)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return res


        

root = BinaryTreeNode(1)
root.left = BinaryTreeNode(2)
root.right = BinaryTreeNode(3)
root.left.left = BinaryTreeNode(4)
root.left.right = BinaryTreeNode(5)

print("Inorder",inorder(root))

print("Preorder",preorder(root))

print("Postorder",postorder(root))
print("LevelOrder",level_order_traversal(root))
