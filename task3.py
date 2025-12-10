class Counter:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration

        value = self.data[self.index]
        self.index += 1

        if value > 100:          # власна логіка зупинки
            raise StopIteration

        return value


numbers = [10, 20, 150, 30]

for x in Counter(numbers):
    print(x)
