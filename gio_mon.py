class Basket:
    def __init__(self, items=()):
        self._capacity = max(1, len(items))
        self._size = 0
        self._data = [None] * self._capacity
        self.moves = self.checks = 0
        for item in items:
            self._data[self._size] = item
            self._size += 1

    def __len__(self):
        return self._size

    def items(self):
        return [self._data[j] for j in range(self._size)]

    def _normalize_index(self, index):
        if index < 0:
            index += self._size
        if not 0 <= index < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return index

    def pop(self, index=-1):
        index = self._normalize_index(index)
        value = self._data[index]
        last_index = self._size - 1
        for position in range(index, last_index):
            self._data[position] = self._data[position + 1]
        self._data[last_index] = None
        self._size -= 1
        self.moves += last_index - index
        return value

    def remove(self, value):
        for index in range(self._size):
            self.checks += 1
            if self._data[index] == value:
                self.pop(index)
                return
        raise ValueError("không tìm thấy món")


if __name__ == "__main__":
    basket = Basket(["Phở bò", "Trà đá", "Bánh mì", "Trà đá", "Chè"])
    print("Lấy món cuối:", basket.pop(), "| giỏ:", basket.items())
    print("Lấy món đầu:", basket.pop(0), "| giỏ:", basket.items())
    basket.remove("Trà đá")
    print("Bỏ một Trà đá:", basket.items(), "| số món:", len(basket))
    try:
        basket.remove("Cơm tấm")
    except ValueError as error:
        print("Bỏ Cơm tấm:", error)
