# ① for 的真身
s = "abc"


it = iter(s)
print(next(it))
print(next(it))
print(next(it))


try:
	print(next(it))
except StopIteration: 
	print("没有了")

# ② 用完了就用完了
it2 = iter([1, 2, 3])
print(list(it2))


for x in it2:
	print(x)

# ③ 生成器吃两遍
g = (i * i for i in range(1, 4))
print(list(g))
print(list(g))
