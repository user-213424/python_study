def min_max(nums):
    return min(nums), max(nums)
result = min_max([3, 1, 7, 2])
print(result)
print(min_max([3, 1, 7, 2]))

places = {}
places[(116,39)] = '北京'
places[(121,31)] = '上海'
print(places[(116,39)])
try:
    places[[116,39]] = '广州'
    print('存进去了')
except TypeError as e:
    print('存不进去了：', e)