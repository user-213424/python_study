nums = [1, 2, 3, 4]


def square(x):
    return x * x


print(list(map(square, nums)))
print(list(filter(lambda x: x % 2 ==0, range(1, 11))))
print(list(map(lambda x: x * 2, filter(lambda x: x % 2 == 0, range(1, 11)))))


words = ["banana", "kiwi", "apple"]
print(sorted(words, key=len))
print(sorted(words))
