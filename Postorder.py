class Node:
    def __init__(self, key):
        self.leftChild = None
        self.rightChild = None
        self.data = key
def Postorder_Traversal(root):
    if root:
        Postorder_Traversal(root.leftChild)
        print(root.data)
        Postorder_Traversal(root.rightChild)
        Postorder_Traversal(root.rightChild)
if __name__ == "__main__":
    root = Node(3)
    root.leftChild = Node(26)
    root.leftChild.leftChild = Node(54)
    root.leftChild.rightChild = Node(65)
    root.rightChild = Node(12)
    root.rightChild.leftChild = Node(8)
    print("Postorder traversal of binary tree")
    Postorder_Traversal(root)