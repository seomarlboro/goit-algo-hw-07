class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

def find_max_recursive(root):
    if root is None:
        return None
    
    if root.right is None:
        return root.key if hasattr(root, 'key') else root.val
    
    return find_max_recursive(root.right)

def find_max_node(root):
    if root is None:
        return None
    
    current = root
    while current.right is not None:
        current = current.right
    
    return current


print("=" * 50)
print("ТЕСТУВАННЯ НА ЗВИЧАЙНОМУ ДДП")
print("=" * 50)

root = Node(5)
root.left = Node(3)
root.right = Node(7)
root.left.left = Node(2)
root.left.right = Node(4)
root.right.left = Node(6)
root.right.right = Node(8)

print("Дерево структура:")
print("       5")
print("      / \\")
print("     3   7")
print("    / \\ / \\")
print("   2  4 6  8")
print()

max_val_recursive = find_max_recursive(root)
print(f"Рекурсивний пошук максимуму: {max_val_recursive}")

empty_root = None
print(f"Максимум у порожному дереві: {find_max_recursive(empty_root)}")

single_node = Node(77)
print(f"Максимум у дереві з одним вузлом: {find_max_recursive(single_node)}")

print("\n" + "=" * 50)
print("ТЕСТУВАННЯ НА AVL-ДЕРЕВІ")
print("=" * 50)

avl_root = AVLNode(10)
avl_root.left = AVLNode(5)
avl_root.right = AVLNode(15)
avl_root.left.left = AVLNode(3)
avl_root.left.right = AVLNode(7)
avl_root.right.left = AVLNode(12)
avl_root.right.right = AVLNode(20)

print("AVL-дерево:")
print("       10")
print("      /  \\")
print("     5    15")
print("    / \\   / \\")
print("   3  7  12  20")
print()

max_avl_recursive = find_max_recursive(avl_root)
print(f"Рекурсивний пошук максимуму в AVL: {max_avl_recursive}")


max_node = find_max_node(avl_root)
print(f"Вузол з максимальним значенням: {max_node.key}\n")
