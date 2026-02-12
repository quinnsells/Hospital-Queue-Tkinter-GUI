class MaxHeap:
    def __init__(self):
        self.data = []

    def size(self):
        return len(self.data)
    
    def insert(self, item):
        self.data.append(item)
        self._bubble_up(self.size() - 1)

    def extract_max(self):
        if not self.data:
            return None
        top = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            self._bubble_down(0)
        return top
    
    def _bubble_up(self, index):
        parent = (index - 1) // 2
        while index > 0 and self.data[index] > self.data[parent]:
            self.data[index], self.data[parent] = self.data[parent], self.data[index]
            index = parent
            parent = (index - 1) // 2

    def _bubble_down(self, index):
        n = len(self.data)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index
            
            if left < n and self.data[left] > self.data[largest]:
                largest = left
            if right < n and self.data[right] > self.data[largest]:
                largest = right
            if largest == index:
                break
            self.data[index], self.data[largest] = self.data[largest], self.data[index]
            index = largest
    
    def peek(self):
        if not self.data:
            return None
        return self.data[0]