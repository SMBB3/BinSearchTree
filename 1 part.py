import random

class BSTNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class BinarySearchTree:
    def __init__(self):
        self.root = None
    
    def insert_recursive(self, node, val):
        if val < node.val:
            if node.left is None:
                node.left = BSTNode(val)
            else:
                self.insert_recursive(node.left, val)
        elif val > node.val:
            if node.right is None:
                node.right = BSTNode(val)
            else:
                self.insert_recursive(node.right, val)
    
    def insert(self, val):
        if self.root is None:
            self.root = BSTNode(val)
        else:
            self.insert_recursive(self.root, val)

    def search_recursive(self, node, val):
        if node is None:
            return False
        if node.val == val:
            return node
        elif val < node.val:
            return self.search_recursive(node.left, val)
        else:
            return self.search_recursive(node.right, val)
    
    def search(self, val):
        return self.search_recursive(self.root, val)
    
    def remove(self, val):
        self.root = self.remove_node(val, self.root)
    
    def remove_node(self, val, node):
        if node is None:
            return None
        
        if val < node.val:
            node.left = self.remove_node(val, node.left)
            return node
        elif val > node.val:
            node.right = self.remove_node(val, node.right)
            return node
        if val == node.val:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                original = node
                node = node.right
                while node.left:
                    node = node.left
                node.left = original.left
                node.right = self.remove_node(node.val, original.right)
                return node

    def inorder_traversal(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.val)
            self.inorder_traversal(node.right, result)
        return result
    
if __name__ == "__main__":
    array = [19, 14, 53, 3, 15, 26, 59, 23, 55, 54]
    bst = BinarySearchTree()
    
    for el in array:
        bst.insert(el)
    
    sorted_values = bst.inorder_traversal(bst.root)
    print("Значения дерева по возрастанию:", sorted_values)