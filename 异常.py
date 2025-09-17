# 异常
'''
了解
迭代器协议
加在类里面，将类变为一个可迭代对象 可以被for循环迭代
也可以通过next内置函数获取数据
return

生成器：yield
    1、会将函数变为一个生成器，不会执行函数里面的代码
    2、要执行函数里面的代码，可以通过next激活
    3、通过naxt激活之后
    
返回值：return
'''

def func():
    print(1)
    yield 4
    print(2)
    yield 5
    print(3)
    yield 6

res = func()
##print(res)
##
##print(next(res))
##next(res)
'''
总结：yield关键字会暂停函数的执行，使用next激活继续往后执行
如果后面没有yield关键字，则报错停止迭代，同时每次会将yield关键字后面的数据返回
如果函数里面使用了yield关键字，则调用函数返回的是一个生成器对象
爬虫
'''
def game():
    print(f'游戏人物等级一级')
    yield '布甲'
    print(f'游戏人物等级二级')
    yield '长剑'
    print(f'人物等级三级')
    yield '头盔'
    print(f'游戏人物等级四级')
    yield '靴子'

res = game()
num = 100
'''
if num >=100:
    print(next(res))
'''

##print(next(res))
# 获取多少个斐波那契数列是数字
def fibonacci(end):
    # 第一个数 # 第二个数 n 代表当前是第几个数字
    a,b,n = 0,1,0
    yield a
    yield b
    n+=1
    # 第三个数 = 第一个数 + 第二个数
    while n<end:
        a,b = b,a+b
        yield b
        n+=1

res = fibonacci(5)

'''
装饰器
本质是一个函数 闭包+回调
功能：在不改变原有函数的情况下增加额外的功能，对函数做升级

定义装饰器：本质上就是定义一个额外的函数

'''

# 回调函数 把函数体作为参数传递给另一个函数使用
def play(func):
    func()
    print('lila可以玩游戏')

def work():
    print('lila已经完成了今天的作业')

##play(work)

# 闭包函数 外层函数返回内层函数的函数体
def funcc():
    def func1():
        print('这是内部函数一')
    def func2():
        print('这是内部函数二')
    return func1,func2

##print(funcc())
# 让装饰器函数不受装饰器参数个数的影响
def upgrade(f):
##    print('装饰器',f)
    def backflip(*args):
        # 升级的功能
        print('后空翻')
        # 保留原有的功能
        f(*args)
    return backflip

@upgrade
def cat(name):
    print('会抓老鼠')

   
@upgrade
def dog():
    print('会看门')


b = cat
##print(b)

##cat('Beka')

##dog()

'''
异常处理
提前预判可能会出现的问题，处理程序的报错，给出对应的解决方案

原因：报错会直接终止程序的执行
语法规则：
    try:
        可能会出现报错的代码
    except:
        对报错进行处理 如果try里面的代码报错了会执行的
    else:
        如果try里面的代码没报错才会执行的
    finaly:
        不管try里面的代码是否报错都会执行的
'''

def func(name,password):
    if name == 'lila' and password == '12345':
        print('登录成功')

'''
try:
    func()
except TypeError:
    print('参数个数不对')
else:
    print('函数调用正确')
finally:
    print('执行结束')
'''
    
'''
try:
    x = float(input('请输入被除数'))
    y = float(input('请输入除数'))
    res = x/y
except ValueError:
    print('输入的字符不是数字')
except ZeroDivisionError:
    print('除数不能为0')

except Exception as e:
    print(e)

else:
    print(res)
finally:
    print('程序结束')
'''
# 断言 assert
li = []
##assert li

'''
1、利用装饰器，记录函数的运行次数
2、打开一个r模式文件，如果文件不存在，则去创建这个文件，如果文件存在，就打印文件内容
'''

def count(f):
    n = 0
    def addup(*args):
        nonlocal n
        f(*args)
        n += 1
        print(f'函数{f}运行了{n}次')
    return addup

@count        
def fun():
    print('执行函数')

fun()
fun()
fun()

##st = 'TEST.txt'
##f = open(st,'r')
##f.close()

@count
def fun2():
    print('执行函数2')


fun2()
fun2()


##############################
try:
    st = 'TEST.txt'
    f = open(st,'r',encoding = 'utf-8')
except Exception as e:
    print(e)
    print(f'创建{st}')
    with open(st,'w',encoding = 'utf-8') as fp:
        fp.write('蟒蛇')
else:
   print(f.read())
   f.close()
finally:
    print('程序结束')



























