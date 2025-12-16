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

def find_min_recursive(root):
    if root is None:
        return None
    
    if root.left is None:
        return root.key if hasattr(root, 'key') else root.val
    
    return find_min_recursive(root.left)


def find_min_node(root):
    if root is None:
        return None
    
    current = root
    while current.left is not None:
        current = current.left
    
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

min_val_recursive = find_min_recursive(root)
print(f"Рекурсивний пошук мінімуму: {min_val_recursive}")

empty_root = None
print(f"\nМінімум у порожному дереві: {find_min_recursive(empty_root)}")

single_node = Node(77)
print(f"Мінімум у дереві з одним вузлом: {find_min_recursive(single_node)}")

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

min_avl_recursive = find_min_recursive(avl_root)
print(f"Рекурсивний пошук мінімуму в AVL: {min_avl_recursive}")

min_node = find_min_node(avl_root)
print(f"Вузол з мінімальним значенням: {min_node.key}")


