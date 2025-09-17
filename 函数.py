# 函数

# 函数的参数
def func(i):
    print(i+1)

##func(2)

# 默认参数
'''
定义函数的时候定义默认参数
def func(x,y=100)
'''

def func2(x,y=100):
    print(x+y)

# 不定长参数
'''
不定长参数
元组不定长：*参数名，args 会把传入的值保存到元组中
字典不定长：**参数名，kwargs 会把传入的值保存到字典中
'''
# 调用的时候 优先给必备和默认传值，剩下都给不定长
# 调用的时候也可以不给不定长参数传值，保存的就是一个空元组
# 字典不定长传值需要是键值对的方式，并且建只能字符串

def func3(x,y=100,*args,**kwargs):
    print(x+y)
    print(args)
    print(kwargs)


##func3(1,2,3,4,5,a=6,b=7)
def add(x,y,z):
    print(x+y+z)
# 函数调用拆包
# 元组 列表拆包
t=(6,7,8)
##add(*t)
# 字典拆包 字典的键需要跟函数的参数名保持一致

dic = {"name":"Bob","pwd":"12345","hometown":"NewYork"}
def inf(name,pwd,hometown):
    print(name)
    print(pwd)
    print(hometown)

##inf(**dic)

# 函数的作用域
'''
函数里面可以使用该函数外面的变量，但是不能修改
函数外面不可以使用函数里面的变量，也不能修改
函数外面的变量跟函数里面的变量有隔离，
'''
# global 关键字声明局部变量为全局变量
x = 100
def func():
    global x

# nonlocal 内部函数需要修改外层函数的变量
# 内层函数需要修改全局变量的值，需要通过global声明

'''
解决函数外面不可以使用也不可以修改函数里面的值
return
1、结束函数
2、把函数里面的变量值返回给到函数的外面
'''
def func():
    y = 100
    # 将y作为函数的结果返回出去
    return y

##print(func())
# 内置函数：python帮我们定义好的函数，我们可以直接拿过来使用



def IsOrder(st):
    l = len(st)
    up = 0
    down = 0
    for i in range(l-1):
        if(st[i]<=st[i+1]):
            up+=1
        elif st[i]>=st[i+1]:
            down+=1
    if up==l-1:
        return 'UP'
    elif down==l-1:
        return 'DOWN'
    else:
        return False

up = '123456'
down = '654321'
f = '123321'
print(IsOrder(up))
print(IsOrder(down))
print(IsOrder(f))
        
li = [(1,4,5,6),(1,2,6,7),(2,3,7,8),(5,6,8,9)]
li = sorted(li,key=lambda l: l[1])
print(li)






























