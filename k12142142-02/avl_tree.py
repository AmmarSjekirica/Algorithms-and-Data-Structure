from avl_node import AVLNode

class AVLTree:
    class NodeGroup:
        def __init__(self):
            self.a = None
            self.b = None
            self.c = None
            self.t0 = None
            self.t1 = None
            self.t2 = None
            self.t3 = None

    def __init__(self):
        self.root = None
        self.size = 0
        self.to_restruct = None

    def get_tree_root(self):
        return self.root

    def get_tree_height(self):
        if self.root is None:
            return -1
        else:
            return self.get_tree_root().height

    def get_tree_size(self):
        return self.size

    def find_by_key(self, key):
        if key is None:
            raise ValueError("Cannot search for null key!")
        current = self.root
        while current is not None:
            if current.key == key:
                return current.value
            elif current.key < key:
                current = current.right
            else:
                current = current.left

        return None

    def insert(self, key, value):
        if key is None or value is None:
            raise ValueError("Null keys and values are not allowed!")

        path = []

        if self.root is None:
            self.root = AVLNode(key, value)
            self.root.height = 1
            path.append(self.root)  # Add the root to the path
        else:
            current = self.root
            while True:
                path.append(current)
                if current.key == key:
                    return False
                elif current.key < key:
                    if current.right is not None:
                        current = current.right
                    else:
                        current.right = AVLNode(key, value)
                        current.right.parent = current
                        break
                else:
                    if current.left is not None:
                        current = current.left
                    else:
                        current.left = AVLNode(key, value)
                        current.left.parent = current
                        break

        self.size += 1
        # Update heights and rebalance from bottom to top
        self._update_and_balance_from_node(path[-1])

        return True

    def _update_and_balance_from_node(self, node):
        while node is not None:
            self._update_height(node)
            if not self._is_balanced(node):
                self._restructure(node)
            node = node.parent

    def _get_height(self, node):
        "Helper method to get the height of a node."
        if node is None:
            return -1
        return node.height

    def _update_height(self, node):
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))

    def _is_balanced(self, node):
        return abs(self._get_height(node.left) - self._get_height(node.right)) <= 1

    def _restructure(self, node):
        # for rotations
        balance_factor = self._get_height(node.left) - self._get_height(node.right)

        # Left heavy subtree
        if balance_factor > 1:
            if self._get_height(node.left.left) >= self._get_height(node.left.right):
                # Right rotation
                self._rotate_right(node)
            else:
                # Left-right rotation
                self._rotate_left(node.left)
                self._rotate_right(node)

        # Right heavy subtree
        elif balance_factor < -1:
            if self._get_height(node.right.right) >= self._get_height(node.right.left):
                # Left rotation
                self._rotate_left(node)
            else:
                # Right-left rotation
                self._rotate_right(node.right)
                self._rotate_left(node)

        self._update_height(node)
        if node.parent:
            self._update_height(node.parent)
        if node.left:
            self._update_height(node.left)
        if node.right:
            self._update_height(node.right)

    def _rotate_left(self, z):
        y = z.right
        t2 = y.left

        # Perform rotation
        y.left = z
        z.right = t2

        # Update parents
        if t2:
            t2.parent = z
        y.parent = z.parent
        if z.parent is None:
            self.root = y
        elif z == z.parent.left:
            z.parent.left = y
        else:
            z.parent.right = y
        z.parent = y

        # Update heights
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))

    def _rotate_right(self, y):
        x = y.left
        t2 = x.right

        # Perform rotation
        x.right = y
        y.left = t2

        # Update parents
        if t2:
            t2.parent = y
        x.parent = y.parent
        if y.parent is None:
            self.root = x
        elif y == y.parent.left:
            y.parent.left = x
        else:
            y.parent.right = x
        y.parent = x

        # Update heights
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        x.height = 1 + max(self._get_height(x.left), self._get_height(x.right))

    def remove_by_key(self, key):
        if key is None:
            raise ValueError("Cannot remove null key!")

        # Find the node to remove and its parent.
        node_to_remove, parent = self._find_node_and_parent(key)
        if not node_to_remove:
            return False

        # Remove the node and get the new subtree root.
        new_sub_root = self._remove_node(node_to_remove)

        # Connect the new subtree root with the parent of the removed node.
        if parent is None:
            self.root = new_sub_root
        elif parent.left == node_to_remove:
            parent.left = new_sub_root
        else:
            parent.right = new_sub_root

        # Update the parent reference of the new subtree root.
        if new_sub_root:
            new_sub_root.parent = parent

        self.size -= 1

        # Update heights and rebalance from the parent of the removed node up to the root.
        self._update_and_balance_from_node(parent if parent else self.root)

        return True

    def _remove_node(self, node_to_remove):
        # Case 1: Node has no children (it is a leaf node)
        if node_to_remove.left is None and node_to_remove.right is None:
            return None

        # Case 2: Node has one child
        if node_to_remove.left is None:  # The node has only a right child
            return node_to_remove.right
        if node_to_remove.right is None:  # The node has only a left child
            return node_to_remove.left

        # Case 3: Node has two children
        # Replace with in-order predecessor or successor
        parent_of_predecessor = node_to_remove
        in_order_predecessor = node_to_remove.left
        while in_order_predecessor.right:
            parent_of_predecessor = in_order_predecessor
            in_order_predecessor = in_order_predecessor.right

        # Copy the predecessor's key and value to the node_to_remove
        node_to_remove.key = in_order_predecessor.key
        node_to_remove.value = in_order_predecessor.value

        # remove the predecessor node
        if parent_of_predecessor.right == in_order_predecessor:
            parent_of_predecessor.right = self._remove_node(in_order_predecessor)
        else:
            parent_of_predecessor.left = self._remove_node(in_order_predecessor)

        return node_to_remove  # Return the node that has been updated with the predecessor's data

    def _find_node_and_parent(self, key):
        parent = None
        current = self.root
        while current is not None:
            if current.key == key:
                return current, parent
            parent = current
            current = current.left if key < current.key else current.right
        return None, None

    #auxiliary functions

    def _remove_bst(self, old_sub_root):
        new_sub_root = None
        if old_sub_root.left is None and old_sub_root.right is None:
            new_sub_root = None
            self.to_restruct = old_sub_root.parent
        elif old_sub_root.left is None:
            new_sub_root = old_sub_root.right
            self.to_restruct = new_sub_root
        elif old_sub_root.right is None:
            new_sub_root = old_sub_root.left
            self.to_restruct = new_sub_root
        elif old_sub_root.left.right is None:
            new_sub_root = old_sub_root.left
            self.set_right(new_sub_root, old_sub_root.right)
            self.to_restruct = new_sub_root
        elif old_sub_root.right.left is None:
            new_sub_root = old_sub_root.right
            self.set_left(new_sub_root, old_sub_root.left)
            self.to_restruct = new_sub_root
        else:
            new_sub_root = old_sub_root.left
            while new_sub_root.right is not None:
                new_sub_root = new_sub_root.right
            predecessor_p = new_sub_root.parent
            self.set_right(predecessor_p, new_sub_root.left)
            self.set_right(new_sub_root, old_sub_root.right)
            self.set_left(new_sub_root, old_sub_root.left)
            self.to_restruct = predecessor_p

        return new_sub_root

    def set_left(self, parent, child):
        parent.left = child
        if child is not None:
            child.parent = parent

    def set_right(self, parent, child):
        parent.right = child
        if child is not None:
            child.parent = parent
