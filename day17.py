import functools
int2 = functools.partial(int, base=2)

print(int2('1010'))
print(int2('1111')) 
print(int("1010"))

max2 = functools.partial(max, 10)

print(max2(5, 6, 7))
print(max2(20,3))

  # 输出 10