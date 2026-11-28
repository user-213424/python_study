import sys

def describe(x):
    return f"{x} 是 {type(x).__name__}，占 {sys.getsizeof(x)} 字节"

print(describe(5))
print(describe('abc'))
print(describe([1, 2]))
print(describe(1.5))
print(describe(True))

L = [1, 2, 3]
s2 = 'hello'
print(list.append(L,4))
print(str.upper(s2))
print(L)

x = 5
if type(x) == int:
    print('是整数')
else:
    print('不是整数')

x = 5
print(type(x) == int)
print(isinstance(x, int))
print(isinstance(x, (int, float)))

class Cat:
    pass



