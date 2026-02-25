nums = [1, 2, 3]

it = iter(nums)
print(next(it))  # 1
print(next(it))  # 2
print(next(it))  # 3

def gen_numbers(n):
    for i in range(1, n + 1):
        yield i
for x in gen_numbers(5):
    print(x)


def gen_evens(n):
    for i in range(n + 1):
        if i % 2 == 0:
            yield i
print(list(gen_evens(10)))


def long_words(words):
    for word in words:
        if len(word) > 4:
            yield word


words = ["cat", "tiger", "dog", "elephant"]
print(list(long_words(words)))


class Countdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.start < 0:
            raise StopIteration
        value = self.start
        self.start -= 1
        return value


for x in Countdown(3):
    print(x)


def square_generator():
    i = 1
    while True:
        yield i * i
        i += 1


gen = square_generator()
for _ in range(5):
    print(next(gen))