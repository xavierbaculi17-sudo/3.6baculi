r"""Assessment 3.6 - DFS Methods in Tree (FRANCIS BACULI binary tree).

Letters of FRANCIS BACULI are filled in level by level, from left to right:

Level 0:                F
                    /       \
Level 1:           R         A
                 /   \     /   \
Level 2:        N     C   I     S
               / \   / \ / \
Level 3:      B   A C  U L  I

The three DFS methods differ in WHEN the node is visited:
  Pre-order  : Node -> Left -> Right
  In-order   : Left -> Node -> Right
  Post-order : Left -> Right -> Node
"""
from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def build_tree(letters):
    """Build a binary tree by filling each level from left to right."""
    if not letters:
        return None
    root = Node(letters[0])
    queue = deque([root])
    i = 1
    while i < len(letters):
        parent = queue.popleft()
        parent.left = Node(letters[i])
        queue.append(parent.left)
        i += 1
        if i < len(letters):
            parent.right = Node(letters[i])
            queue.append(parent.right)
            i += 1
    return root


def preorder(node, order=None):
    """Visit the node first, then the left subtree, then the right subtree."""
    if order is None:
        order = []
    if node is None:
        return order
    order.append(node.value)
    preorder(node.left, order)
    preorder(node.right, order)
    return order


def inorder(node, order=None):
    """Visit the left subtree first, then the node, then the right subtree."""
    if order is None:
        order = []
    if node is None:
        return order
    inorder(node.left, order)
    order.append(node.value)
    inorder(node.right, order)
    return order


def postorder(node, order=None):
    """Visit the left subtree, then the right subtree, then the node last."""
    if order is None:
        order = []
    if node is None:
        return order
    postorder(node.left, order)
    postorder(node.right, order)
    order.append(node.value)
    return order


if __name__ == "__main__":
    root = build_tree(list("FRANCISBACULI"))
    print("DFS Methods in Tree for: FRANCIS BACULI")
    print("Pre-order :", " - ".join(preorder(root)))
    print("In-order  :", " - ".join(inorder(root)))
    print("Post-order:", " - ".join(postorder(root)))
