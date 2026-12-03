def make_adder(n):
    def adder(x):
        return x + n
    return adder

add5 = make_adder(5)
print(add5(3)) 
def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

c1 = make_counter()
print(c1())  # Output: 1
print(c1())  # Output: 2
print(c1())  # Output: 3
c2 = make_counter()
print(c2())  # Output: 1
print(c1())  # Output: 2

add10 = make_adder(10)
print(add10(3))  # Output: 13

def make_funcs():
    fs = []
    for i in range(3):
        fs.append(lambda: i)
        return fs


for f in make_funcs():
    print(f())  # Output: 2, 2, 2