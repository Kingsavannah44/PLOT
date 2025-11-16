class Node:
    def __init__(self, key):
        self.leftChild = None
        self.rightChild = None
        self.data = key
def Preorder_Traversal(root):
    if root:
        print(root.data)
        Preorder_Traversal(root.leftChild)
        Preorder_Traversal(root.rightChild)
if __name__ == "__main__":
    root = Node(3)
    root.leftChild = Node(26)
    root.leftChild.leftChild = Node(54)
    root.leftChild.rightChild = Node(65)
    root.rightChild = Node(12)
    root.rightChild.leftChild = Node(8)
    print("Preorder traversal of binary tree")
    Preorder_Traversal(root)