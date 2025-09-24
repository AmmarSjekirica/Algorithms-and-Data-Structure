from functools import reduce

class RadixSort:
    def __init__(self):
        self.base = 7
        #                                _________list of bucketlists
        #                               | ________list of buckets -> list of buckets as array here
        #                               || ___________content of a bucket -> buckets as arrays here
        #                               |||
        self.bucket_list_history = []  #[[[]]] -> will look like this in the end

    def get_bucket_list_history(self):
        return self.bucket_list_history

    def sort(self, list):
        """
        Sorts a given list using radixsort in ascending order
        @param list to be sorted
        @returns the sorted list as an 1D array
        @raises ValueError if the list is None
        """
        self.bucket_list_history.clear()    #clear history list at beginning of sorting
        #pass
        #TODO your code starts here
        if list is None:
            raise ValueError("List is None!")

        # scans through the list to get max number of digits
        num_of_digits = self.get_num_of_digits(list)

        for digit in range(0, num_of_digits):
            # create list of buckets
            bucket_list = [[] for i in range(self.base)]
            for item in list:
                # num is the bucket number that the item will be put into
                num = self.get_bucket_number(item,digit)
                bucket_list[num].append(item)
                # Add it to history
            self._add_bucket_list_to_history(bucket_list)

            list = self.merge_buckets(bucket_list)

        return list

    def _add_bucket_list_to_history(self, bucket_list):
        """
        This method creates a snapshot (clone) of the bucketlist and adds it to the bucketlistHistory.
        @param bucket_list is your current bucketlist, after assigning all elements to be sorted to the buckets.
        """
        arr_clone = []
        for i in range(0, len(bucket_list)):
            arr_clone.append([])
            for j in bucket_list[i]:
                arr_clone[i].append(j)

        self.bucket_list_history.append(arr_clone)

    # returns the digit (base7) of val at position pos
    def get_bucket_number(self, val, pos):
        # calculates buckets for position pos
        #pass
        # for descending order
        return self.base - ((val // self.base ** pos % self.base)+1)
       # for asc order
       # return (val // self.base ** pos % self.base)

    def merge_buckets(self, list):
        # Merges bucket lists into one list
        return reduce(lambda x, y: x + y, list)

    def get_num_of_digits(self,list):
        #returns max number of digits
        mx = reduce ((lambda x,y: y if(y>x) else x), list)
        return len(str(mx))

if __name__ == "__main__":
    rs = RadixSort()
    lst =[33, 614, 10216, 2123, 21523, 164504, 5142, 402, 6411, 21, 1123515, 0]
    print(lst)
    #lst = [55, 45, 3, 289, 213, 1, 288, 53, 2]
    #lst = [55, 5, 1, 3,  2]
    print(rs.sort(lst))
    print(rs.get_bucket_list_history())

