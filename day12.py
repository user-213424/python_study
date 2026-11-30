squares = [ i * i for i in range(1, 11)]
print(squares)
evens = [i for i in range(1, 11) if i % 2 == 0]
print(evens)
def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

g = count_up(5)
print(next(g))
print(next(g))
print(list(count_up(5)))
