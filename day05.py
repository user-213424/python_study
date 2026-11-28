height = 1.75
weight = 80.5

bmi = weight / (height ** 2)

if bmi < 18.5:
    result = "过轻"
elif bmi < 25:
    result = "正常"
elif bmi < 28:
    result = "过重"
elif bmi < 32:
    result = "肥胖"
else:
    result = "严重肥胖"

print(f"小明的BMI指数是：{bmi:.1f}，体质状况属于：{result}")