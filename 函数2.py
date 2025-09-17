# 函数2
'''
打包封装一段代码到函数里面。可以随时随地使用这段代码
函数的作用域：会把这段代码保护起来，函数里面的变量不能被函数外面使用和修改

闭包：保护变量不能随意的修改 我们也需要自己可以修改
外层函数返回内层函数的函数体
函数体：调用函数会执行的代码

游戏等级 等级变量受到保护

'''
# 升级的函数
def func():
    lv = 1

    # 定义内层函数来修改变量值
    def add(n):
        nonlocal lv
        lv += n
        print(f"当前人物角色升{n}级,现在等级为{lv}")
##        print(lv)

    def minus(n):
        nonlocal lv
        lv -= n
        print(f"当前人物角色减{n}级,现在等级为{lv}")
##        print(lv)
    # add函数作为返回值 返回到函数的外面
    # func函数的结果就是add函数体
    return add,minus

print(func())

up,down = func()
##up(1)
##
##up(2)
##
##down(3)

# 递归 函数自调用 函数自己调用自己
# 相当于死循环 但是会比循环的性能消耗要大
def test(count):

    print('test')
    if count>1:
        test(count-1)


##test(6)

# 匿名函数 没有函数名的函数 只有参数跟返回值

# 定义的关键字 lambda
# 语法lambda 参数名：返回值
# 充当另一个函数的参数使用

f = lambda x,y:x+y
##print(f(1,4))

# 参数要求传入进来的数是一个函数体
def fun1(function):
    print(function(5,6))
    
##fun1(lambda x,y:x+y)
# 回调和闭包会组成装饰器来使用

# 把乘法表用函数封装起来 乘数是可以发生改变的。8*8 10*10
def cheng(num):
    for i in range(1,num+1):
        for j in range(1,i+1):
            print(f'{j}*{i}={j*i}',end=' ')
        print()

cheng(5)


# 判断三个数字内最大值，并且数字是在调用的时候传入进来

'''
sort(key=)函数有一个默认参数，参数名key需要传入一个函数体
sort会执行传入进来的函数
sort会依次获取元素，并且把获取到的元素传入给函数的参数
根据key保存的函数返回值进行排序运算
'''
st = 'awcde'

li = list(st)
li.sort()
print(li)






















