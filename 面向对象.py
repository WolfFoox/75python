# 面向对象
'''
许多相似或者相同事务的综合 类：类别
封装：对程序进一步封装 对函数和变量 把有关联的多个函数多个变量封装到类中
函数-> 类-> 模块-> 包-> 项目
定义类的关键字：class
语法结构：
class 类名：
    相关联的变量
    相关联的函数

使用类里面的变量和函数
类名.变量名
类名.函数名()
'''



class Person:
    name = 'Lila'
    agd = 16
    def eat():
        print('eat')

    def sleep():
        print('睡觉')
'''
print(Person.name)
Person.eat()
'''

# 初始化函数 会在创建实例化对象的时候自动调用
# 会把对象本身作为第一个参数传入
class Small_cart:
    color = 'azul'
    WHEEL = 4
    SEAT = 5
    def __init__(self,color,name = 'Bon'):
        self.color = color
        self.name = name
        
        
    def run(self):
        print('驾驶汽车到指定的位置')

    def __del__(self):
        print(f'{self.name}被删除了')

# 析构函数没有删除的功能 删除对象的时候自动调用

# 实例化对象 流水线制造车
ford = Small_cart('azul','Bob')
jili = Small_cart('rojo')
##jili.color = 'rojo'
'''
print(ford)

print(jili.color)
print(ford.color)
'''
# 对象调用方法，会把对象本身传到方法里面
##ford.run()

'''
对象是具体的东西 类是抽象的
'''

# 删除对象通过del 释放内存
##del ford

# 继承和重用
# 继承

class Animal:
    def __init__(self,name,color,food):
        self.name = name
        self.color = color
        self.food = food

    def eat(self):
        print(f'{self.name}会吃{self.food}')

class Cat(Animal):
    pass # 补全结构不报错 没有其他功能

# 当父类方法不满足子类的方法时 可以在子类里面重新写该方法
class Dog(Animal):
    # 重写方法
    def eat(self):
        print(f'{self.name}会吃骨头')


mimi = Cat('White','white','mice')
##mimi.eat()

wangcai = Dog('旺财','黄色','骨头')


class Father:
    def sing(self):
        print('唱民歌')


class Mother:
    def sing(self):
        print('唱流行音乐')

    def dance(self):
        print('跳民族舞')

class Son(Father,Mother):
    def sing(self):
        # 安装继承顺序调用父类方法
        super().sing() # 调用父类的方法
        # 指定调用父类的方法
        Mother.sing(self)
        
        print('唱摇滚')
'''
son = Son()
son.sing()
son.dance()
'''

# 查看继承类的第一个类 son.__base__
# 查看继承的所有的类 son.__bases__
# 查看调用方法的执行顺序 mro()

class A:
    def test(self):
        print('a')

class B(A):
    def test(self):
        print('b')

class C(B):
    pass




'''
定义一个账户类，可以创建账号、存款、取款、查询余额、以及销户等操作


现在三个人分别去开户，存款 和 销户，请利用上面的类实现出来
属性 id 用户名 密码 余额

通过循环和判断 加操作界面
保存账户 如果账户已经被注册了，那么就不能选择这个账户名进行注册

优化：
1、校验 2、操作
校验：正确的校验 错误校验 边界校验
如果输入正确
如果输入错误
如果刚刚好是临界值

操作界面完善

欢迎来到***ATM***
菜单 开户 登录 退出

登录之后
菜单 存款 取款 查询余额
'''
import time
##print(time.time())
import random
##print(random.randint(10,99))
class Account:
    def __init__(self,username,password,saving=0):
        # 银行卡号程序生成卡号 唯一的 创建办卡的时间+两位随机数
        self.ID = int(time.time())*100+random.randint(10,99)
        self.username = username
        self.password = password
        self.saving = saving
        print(f'尊敬的{self.username},您已成功开户，账号为{self.ID}')

    def login(self):
        n = 0
        pwd = input('请输入您的密码')
        

    def save(self,money):
        # 如果输入的不是数字类型
        if not isinstance(money,(int,float)):
            print('输入的金额有误')
            return False
        elif money<0:
            print('输入的金额不能小于0')
            return False
        else:
            self.saving += money
            print(f'存入了{money}元')
            print(f'账号余额为{self.saving}元')
            return True

    def withdrawal(self,money):
        if not isinstance(money,(int,float)):
            print('输入的金额有误')
            return False
        elif money<0:
            print('输入的金额不能小于0')
            return False
        elif money>self.saving:
            print('余额不足')
            return False
        else:
            self.saving -= money
            print(f'取出了{money}元')
            print(f'账号余额为{self.saving}元')
            return True
        

    def check_balance(self):
        print(f'账号余额为{self.saving}元')


    def __del__(self):
        print(f'尊敬的{self.username},您的账号{self.ID}已成功销户')



'''
Z3 = Account('张三',123456,100)
Z3.save(100)
Z3.withdrawal(300)

L4 = Account('李四',654321,10000)
L4.withdrawal(100)

W5 = Account('王五',135246,500)
W5.check_balance()

del Z3
del L4
del W5

'''
# 想要创建的用户都保存，用户没有执行销户的操作时，用户不能被删除
# 字典 键是唯一的 ID唯一
def fun1(i):
    while True:
        print(f'欢迎{i.username}')
        menu = input('菜单：1 存款   2 取款   3 查询余额   4 销户   5 退出')
        if menu =='1':
            print('--------------存款----------------')
            
            money = input('请输入您要存款的金额')
            if money.isdigit():
                money = float(money)
            i.save(money)

        elif menu == '2':
            print('--------------取款----------------')
            money = input('请输入您要存款的金额')
            if money.isdigit():
                money = float(money)
            i.withdrawal(money)
                               

        elif menu =='3':
            print('--------------查询余额----------------')
            i.check_balance()
        elif menu == '4':
            # 销户 如果卡余额大于0，提示先取钱，再销户
            money = i.saving
            if money > 0:
                print(f'账号还有{money}元，请取出后再进行销户的操作')
            else:
                del dic[name]
                return 'ok'
                
        elif menu == '5':
            print('成功退出')
            break
        else:
            print('输入有误')
dic = {}
while True:
    print('欢迎使用***ATM***')
    menu = input('菜单：1 开户   2 登录   3 退出')
    if menu =='1':
        print('--------------开户----------------')
        # 实例化对象的操作
        name = input('请输入您的用户名')
        while name in dic:
            print('该用户名已经被使用，请重新输入用户名')
            name = input('请输入您的用户名')
        password = input('请输入您的密码')
        password_re = input('请再次输入您的密码')
        # 判断第一次和第二次输入的密码是否一致 while 条件判断
        while password != password_re:
            prin('两次密码不一致，请重新输入')
            password = input('请输入您的密码')
            password_re = input('请再次输入您的密码')
        
        # 创建用户并添加到字典里面
        
        dic[name] = Account(name,password)

    elif menu == '2':
        print('--------------登录----------------')
        name = ''
        while name == '':
            number = input('请输入您的卡号')
            if number.isdigit():
                number = int(number)
            else:
                print('输入有误，请重新输入')
                continue
            for j in dic:
                if dic[j].ID == number:
                    name = j
                    break
            if name == '':
                print('未查询到您的用户，请重新输入')
        
            

        for i in range(3):          
            password = input('请输入您的密码')
            if dic[name].password == password:
                print('登录成功')
                fun1(dic[name])
                break
        else:
            print('输入密码错误次数超过3次，银行卡被锁定')
            
            
            
            

    elif menu =='3':
        print('成功退出')
        break

'''
python 完成功能的操作
mysql 完成数据的保存
html+css+js 完成操作界面展示
'''






























