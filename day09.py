word = 'programming'
print(word[::-1])  # 输出 'gnimmargorp'
print(word[::2])
print(word[-3:])

nested = [[1, 2], [3, 4]]
copy = nested[:]
copy[0].append(100)
print(nested)  # 输出 [[1, 2, 100], [3, 4]]
print(copy)    # 输出 [[1, 2, 100], [3, 4]]

s = 'abcdef'
#print(s[100])

s2 = 'abc'
s2[0] = 'X'
print(s2)