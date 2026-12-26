class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count = self.count + 1


c1 = Counter()
c2 = Counter()
c1.increment()
c1.increment()
c2.increment()

print("c1", c1.count)

print("c2", c2.count)

