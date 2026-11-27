"""
Assessment 3.7: Sorting Algorithms + Binary Tree Traversals

Part 1 - Sorting
  - Array created from the full name
  - Duplicate letters are discarded
  - Symbols (and spaces, numbers) are excluded
  - Two arrays shown: unsorted and sorted (Bubble Sort)

Part 2 - Binary Tree
  - Tree built from the name letters, filled level by level
  - PreOrder, InOrder, and PostOrder are determined

Run in PyCharm: right-click main.py -> Run 'main'
"""
from collections import deque

FULL_NAME = "Paul Antequina"   # <-- change to your full name (used for sorting)
TREE_NAME = "ANTEQUINA"        # <-- letters used for the binary tree


# ======================= PART 1: SORTING =======================
def create_array(name):
    """Keeps letters only, uppercase, and discards duplicate letters."""
    array = []
    for ch in name.upper():
        if ch.isalpha() and ch not in array:   # excludes symbols, skips duplicates
            array.append(ch)
    return array


def bubble_sort(arr):
    """Sorts a copy of the array from A to Z using Bubble Sort."""
    data = arr[:]                  # copy so the unsorted array stays unchanged
    n = len(data)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        print(f"Pass {i + 1}: {data}")
        if not swapped:            # already sorted, stop early
            break
    return data


# ======================= PART 2: BINARY TREE =======================
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build_tree(letters):
    r"""Fills the tree level by level, left to right.

                A
              /   \
            N       T
           / \     / \
          E   Q   U   I
         / \
        N   A
    """
    root = Node(letters[0])
    queue = deque([root])
    i = 1
    while i < len(letters):
        current = queue.popleft()
        current.left = Node(letters[i])
        queue.append(current.left)
        i += 1
        if i < len(letters):
            current.right = Node(letters[i])
            queue.append(current.right)
            i += 1
    return root


def preorder(node, result):        # Root -> Left -> Right
    if node:
        result.append(node.data)
        preorder(node.left, result)
        preorder(node.right, result)
    return result


def inorder(node, result):         # Left -> Root -> Right
    if node:
        inorder(node.left, result)
        result.append(node.data)
        inorder(node.right, result)
    return result


def postorder(node, result):       # Left -> Right -> Root
    if node:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(node.data)
    return result


def print_tree(node, prefix="", label="Root"):
    if node:
        print(f"{prefix}{label}: {node.data}")
        if node.left or node.right:
            print_tree(node.left, prefix + "    ", "L")
            print_tree(node.right, prefix + "    ", "R")


def fmt(items):
    return " - ".join(items)


def main():
    # ---------- Part 1 ----------
    print("=" * 50)
    print(" PART 1: SORTING (Bubble Sort)")
    print("=" * 50)
    print("Full Name :", FULL_NAME)

    unsorted_array = create_array(FULL_NAME)
    print("\nBubble Sort steps:")
    sorted_array = bubble_sort(unsorted_array)

    print("\nUnsorted Array:", unsorted_array)
    print("Sorted Array  :", sorted_array)

    # ---------- Part 2 ----------
    print("\n" + "=" * 50)
    print(f" PART 2: BINARY TREE ({TREE_NAME})")
    print("=" * 50)
    root = build_tree(TREE_NAME)
    print_tree(root)

    print("\nPreOrder  :", fmt(preorder(root, [])))
    print("InOrder   :", fmt(inorder(root, [])))
    print("PostOrder :", fmt(postorder(root, [])))


if __name__ == "__main__":
    main()
