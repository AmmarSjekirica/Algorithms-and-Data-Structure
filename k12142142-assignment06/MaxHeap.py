
class MaxHeap:
    def __init__(self, list):
        """
        @param list from which the heap should be created
        @raises ValueError if list is None.
        Creates a bottom-up maxheap in place.
        """
        self.heap = None
        self.size = 0
        # TODO
        if ( list is None):
            raise ValueError("Input list is None!")

        self.heap = list
        self.size = len(self.heap)
        n = int((self.size//2)-1)
        for i in range(n, -1, -1):
            self.heapify(i)

    def get_heap(self):
        # helper function for testing, do not change
        return self.heap

    def get_size(self):
        """
        @return size of the max heap
        """
        return self.size

    def contains(self, val) -> bool:
        """
        @param val to check if it is contained in the max heap
        @return True if val is contained in the heap else False
        @raises ValueError if val is None.
        Tests if an item (val) is contained in the heap. Do not search the entire array sequentially, but use the properties of a heap
        """
        #pass
        # TODO
        if (val is None):
            raise ValueError("val is None!")
        if self._find(0, val):
            return True
        else: return False

    def _find(self, index, val):
        if val == self.heap[index]:
            return True
        if index < self.size//2:        #not leaf
            right = self.get_right_child_index(index)
            left = self.get_left_child_index(index)
            for node in [left,right]:
                if node < self.size :
                    if val <= self.heap[node]:
                        if self._find(node, val):
                           return True

    def is_empty(self):
        """
        @return True if the heap is empty, False otherwise
        """
        #pass
        #TODO

        return self.get_size() == 0

    def get_max(self) -> int:
        """returns the value of the maximum element of the PQ without removing it
        @return the maximum value of the PQ or None if no element exists
        """
        # TODO
        # pass

        if self.is_empty():
            return None
        return self.heap[0]

    def remove_max(self):
        """
        Removes and returns the maximum element of the heap
        @return maximum element of the heap or None if heap is empty
        """
        #pass
        #TODO

        data = self.get_max()
        if data is not None:
            self.size = self.get_size() - 1
            self.heap[0] = self.heap[self.size]
            del self.heap[self.size]
            self.heapify(0)
        return data

    def sort(self):
        """
        This method sorts (ascending) the list in-place using HeapSort, e.g. [1,3,5,7,8,9]
        """
        #pass
        #TODO

        for i in range(self.get_size()-1, 0, -1):
            self.swap(i,0)
            self.size = self.get_size() - 1
            self.heapify(0)

    def heapify(self, index):
        # Bottom-up heap construction

        largest = index
        if (self.has_left_child(index) and
                self.heap[largest] < self.left_child(index)):
            largest = self.get_left_child_index(index)
        if (self.has_right_child(index) and
                self.heap[largest] < self.right_child(index)):
            largest = self.get_right_child_index(index)
        if largest != index:
            self.swap(index, largest)
            self.heapify(largest)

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

if __name__ == "__main__":
    A = [3,9,2,1,4,5]
    test_array = [3, 9, 17, 2, 23, 1, 5, 4, 19, 17, 7, 18, 8, 67, 6, 11, 0]
    test_array_sorted=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 17, 17, 18, 19, 23, 67]
  #  heap = MaxHeap(A)
    heap = MaxHeap(test_array)
    heap.printHeap()
    #heap.remove_max()
    #heap.printHeap()
    el = -3
    print(f"contains {el} {heap.contains(el)}")
    #heap.sort()
    #heap.printHeap()
