# 面向对象高级
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def eat(self):
        print(f'{self.name}吃饭')

    def __getattr__(self,item):
        print('no atrribute',item)

    def __repr__(self):
        print('repr')
        return self.name

    def __str__(self):
        return self.name

    
# 常用内置函数
'''
getattr() 获取对象对应的属性值
hasattr() 判断对象是否拥有对应属性
setattr() 用于设置对应属性的属性值 属性可以不存在
delattr() 函数对应的属性
'''


lila = Person('Lila',19)

'''
if hasattr(lila,'gender'):
    print(getattr(lila,'gender'))
else:
    print('该对象没有这个属性，重新增添该属性')
    setattr(lila,'gender','女')
    print(getattr(lila,'gender'))
'''

##delattr(lila,'gender')
##print(hasattr(lila,'gender'))

# dir() 查看对象里所有的成员
##print(dir(lila))
##print(dir(object))

# 属性调用过程
# __getatrribute__ 接受用户传入进来的属性进行自动判断，来实现调用属性如果不存在则不会报错的功能
# 总结：如果希望操作属性，不存在不会出现报错影响程序，可以重写__getattr__方法

# 对象关系方法 isinstance 判断实例是否是后面的实例
# type 也可以判断
issubclass(Person,object) # 判断第一个类是否是后面的子类
isinstance(lila,Person)
'''
"1213" 对象  str 类
123 对象     int 类
isinstance包容性比较大，可以判断实例化对象的类也可以判断对应的父类
type会更严谨一点，不会兼容父类
'''
# 魔法方法
'''
两个下划线开头 两个下划线结尾
魔法方法不需要自己调用，会在某种特定的场景自动执行
'''
# 输出魔法方法
# 想要输入对象得到的数据不是地址值 重写输出魔法方法
# __repr__ 在终端(交互模式)输入输出对象时执行
##print(lila)
# __str__ 在程序编辑模式通过print输出对象的时候执行
# 判断是否有重写str方法 如果有重写则调用str，如果没有则会调用repr

# __new__
class Earth:
    # 重写的new方法没有创建对象的功能，想要有创建对象的功能
    def __init__(self):
        print('init')
        
    def __new__(cls):
        
        print('new')
##        self.__init__(self)
        # 调用父类的new方法创建对象，通过return放回出现
        return super().__new__(cls)

'''
实例化对象的时候在调用初始化函数之前会调用new方法
init还没有被执行，并且阻拦了init的执行
什么时候执行new方法：实例化对象的时候自动调用，是第一个被调用的方法，在初始化之前并且会影响初始化的调用
new方法的作用：其实类的实例化，创建对象是由__new__方法来执行的，是用来创建对象的
'''
##e = Earth()

'''
Earth()创建对象的正确步骤：
1、调用object类的__new__创建指定类的对象
2、调用自己类的__init__，对创建对象进行初始化，出厂设置
先给new创建，然后把创建好的对象给init初始化
'''
# 单利模式 只能生一个 该类只有一个实例对象
class Moon:
    def __new__(cls,name):
        # 创建的对象给到类的一个属性来保存
##        cls._instance = super().__new__(cls)
        # 判断要创建对象的类，是否有对象,是否有一个孩子
        # 如果没有孩子，则创建一个
        if not hasattr(cls,'_instance'):
            cls._instance = super().__new__(cls)
        # 放回创建的对象
        return cls._instance
    def __init__(self,name):
        self.name = name

# 第一次实例化对象，没有cls._instance，就创建对象
e = Moon('Lila')
a = Moon('Lenu')
# 后面不管创建多少个对象，返回的都是第一次创建的对象
# 防止操作对象没有及时更新 实现对象之间的数据互通

# 协议 迭代器协议 可以通过迭代把数据一一遍历出来
# 迭代器 可以通过next内置函数依次获取到里面的内容
# for循环迭代 自定义一个类和range内置函数一样 可以被for循环迭代
# 不管是集合 列表 元组 字典 字符串都是属于可迭代对象
# 想要让可迭代对象变成迭代器 还需要__next__方法
# 可以利用iter内置函数，让可迭代对象变成一个迭代器

li = [1,2,3,4,5]
tu = (1,2,3,4,5)
dic = {'a':1,'b':2,'c':3}
set1 = {3,6,2,7,5}

##for i in set1:
##    print(i)

# 自己定义一个迭代器的对象，可以通过重写iter和next方法来实现

import decimal

class Myrange:
    def __init__(self,start, end = None,step = 1):
        if not isinstance(start,(float,int)):
            print(1)
            raise TypeError
        elif end and not isinstance(end,(float,int)):
            print(2)
            raise TypeError
        elif not isinstance(step,(float,int)):
            print(3)
            raise TypeError
        elif step<=0:
            print(4)
            raise StopIteration
        else:
            # 判断传入的参数个数是否为1个
            if not end:
                start,end = 0,decimal.Decimal(str(start))
            else:
                start,end = decimal.Decimal(str(start)),decimal.Decimal(str(end))

        if end<start:
            print(5)
            raise StopIteration
        else:
            self.step = decimal.Decimal(str(step))
            
        self.start = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        # 定义一个变量保存初始值
        res = self.start
        # 判断初始值跟结束值是否一致
        if self.start >= self.end:
            # 如果一致则报错 停止执行
            raise StopIteration
        # 步长设置为1
        self.start += self.step
        # 把每次的数字返回出去
        return res

for i in Myrange(0,5,1.2):
    print(i)


# range不可以使用小数做步长，实现一个可迭代对象，实现小数步长
'''
range(10) 结束值 end
range(1,10) 开始值 start 结束值 end
range(1,10,2) 开始值 start 结束值 end 步长值 step
range函数至少要传一个参数 可以传三个参数
'''

























