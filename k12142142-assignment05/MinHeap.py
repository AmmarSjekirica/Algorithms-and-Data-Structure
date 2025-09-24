class MinHeap:
    def __init__(self):
        self.heap = []

    def get_heap(self):
        """for testing purposes only
        """
        return self.heap

    def insert(self, integer_val: int) -> None:
        """inserts integer_val into the min heap
        @param integer_val: the value to be inserted
        @raises ValueError if integer_val is None
        """
        # TODO
        # pass

        if ( integer_val is None):
            raise ValueError("The integer_val is None or it is not an integer!")

        self.heap.append(integer_val)      # Adds the element to the end of the list
        self.up_heap(self.get_size() - 1)  # Re-arranges the heap to maintain the heap property

    def is_empty(self) -> bool:
        """returns True if the min heap is empty, False otherwise
        @return True or False
        """
        # TODO
        # pass

        return self.get_size() == 0

    def get_min(self) -> int:
        """returns the value of the minimum element of the PQ without removing it
        @return the minimum value of the PQ or None if no element exists
        """
        # TODO
        # pass

        if self.is_empty():
            return None
        return self.heap[0]

    def remove_min(self) -> int:
        """removes the minimnot (um element from the PQ and returns its value
        @return the value of the removed element or None if no element exists
        """
        # TODO
        # pass

        data = self.get_min()
        if data is not None:
            self.heap[0] = self.heap[self.get_size() - 1]
            del self.heap[self.get_size() - 1]
            self.down_heap(0)
        return data

    def get_size(self) -> int:
        """returns the number of elements in the PQ
        @return number of elements
        """
        # TODO
        # pass

        return len(self.heap)

    def up_heap(self, index):
        # Performs up-heap recursion, starting at inserted element.
        # invoked to make sure elements are in right order after insert

        if self.has_parent(index) and self.parent(index) > self.heap[index]:
            self.swap(self.get_parent_index(index), index)
            self.up_heap(self.get_parent_index(index))

    def down_heap(self, index):
        # Performs down-heap recursion, starting at index i.
        # invoked to make sure elements are in right order after delete

        smallest = index
        if (self.has_left_child(index) and
                self.heap[smallest] > self.left_child(index)):
            smallest = self.get_left_child_index(index)
            if (self.has_right_child(index) and
                    self.heap[smallest] > self.right_child(index)):
                smallest = self.get_right_child_index(index)
            if smallest != index:
                self.swap(index, smallest)
                self.down_heap(smallest)

    def get_parent_index(self, index) -> int:
        # returns a parent index located at floor((i-1)/2)
        return (index - 1) // 2

    def has_parent(self, index) -> bool:
        # returns true or false if an element has a parent
        return self.get_parent_index(index) >= 0

    def parent(self, index):
        # The parent is located at floor((i-1)/2)
        return self.heap[self.get_parent_index(index)]

    def get_left_child_index(self, index) -> int:
        # The left child is located at 2 * i + 1
        return 2 * index + 1

    def has_left_child(self, index) -> bool:
        # true if an element index is less than a heap size
        return self.get_left_child_index(index) < self.get_size()

    def left_child(self, index):
        # The left child is located at 2 * i + 1
        return self.heap[self.get_left_child_index(index)]

    def get_right_child_index(self, index) -> int:
        # The right child is located at 2 * i + 2
        return 2 * index + 2

    def has_right_child(self, index) -> bool:
        # true if an element index is less than a heap size
        return self.get_right_child_index(index) < self.get_size()

    def right_child(self, index):
        # The right child is located at 2 * i + 2
        return self.heap[self.get_right_child_index(index)]

    def swap(self, index1, index2):
        # swaps elements at positions index1 and index2
        self.heap[index1], self.heap[index2] = self.heap[index2], self.heap[index1]

    def printHeap(self):
        print(self.heap)  # Prints the heap


#######################################################

def main():
    heap = MinHeap()
    #[0, 1, 2, 3, 4]
    # heap.insert(3)
    # heap.insert(4)
    heap.insert(0)
    heap.insert(1)
    heap.insert(2)
    # heap.insert(2)
    # heap.insert(22)
    print(heap.get_size())
    print(heap.heap[0])
    heap.printHeap()
    print(f"min is {heap.get_min()}")
    heap.remove_min()
    heap.printHeap()
    print(heap.get_heap())
if __name__ == "__main__":
    main()
