import functools
def log(func):
   def wrapper(*args,**kw):
      print("开始行动", func.__name__)
      result = func(*args,**kw)
      print("结束执行", func.__name__,"返回值 =", result)
      return result
   return wrapper
   
def now():
 print("2026-12-03")


f=log(now)
f()
print("now 的名字:", now.__name__)

# ② @ 语法糖
@log
def say_hello():
   print("hello")


say_hello()
print("say_hello 的名字: ", say_hello.__name__)


# ③ 装饰带参数的函数
@log
def add(x,y):
    return x+y


print("add(3,5) =", add(3,5))


# ④ functools.wraps
def log2(func):
   @functools.wraps(func)
   def wrapper(*args,**kw):
      print("调用", func.__name__)
      return func(*args, **kw)
   return wrapper

@log2
def greet(name):
   print("你好，",name)


greet("董相伯")
print("greet 的名字: ",greet.__name__)