# 列表推导表达式 三目运算符
'''
快速生成一个1-100的列表
'''
'''
li = [i for i in range(1,101)]
print(li)
# 添加条件
li = [i for i in range(1,101) if i%2==0]
print(li)
# 如果要对添加进去的元素做两种操作 奇数*10 偶数*100
li = [i*100  if i%2==0 else i*10 for i in range(1,101)]
print(li)

# 元组 （不能被修改的列表）
# 只能查看不能修改 增加 删除
#定义元组 ()
# 定义一个元素的元组，在元素的后面加逗号代表元组
# 如果没有加逗号则会认为是数学运算符里面的()代表优先运算
tu = (1,2,3,4,5)
print(tu)
# 可以通过下标获取值
print(tu[2])
# 可以通过切片获取部分数据
print(tu[1:3])
# 通过元素获取对应下标值
print(tu.index(5))
# 计数方法
print(tu.count(5))
#拆包 带*的元素只能有一个
a,b,*c = tu
print(a,b,c)
'''

# 散列类型
'''
字典
数据结构为键值对格式
键需要是字符串类型的，键是唯一的
'name':'lili'
数据是无序的，不可以通过下标获取值
定义空字典{}

集合
没有值的字典
定义集合{}
'''
'''
Bob = {'name':'Bob','age':30,'sex':'male'}
print(Bob)

# 通过键来获取值
print(Bob['sex'])
# 通过内置函数来定义字典
dic = dict(name='Alice',age=25,gender='female')
print(dic)
# 字典的增删改查的方法
# 查
# 通过键获取值
# 如果键不存在则会报错
# get()键不存在会返回None,也可以自定义返回内容
print(dic.get('city','没有这个键'))
# 增
res = dic.setdefault('test',123)
res = dic.setdefault('test',234) # 没有对应键会添加，有对应键只会查询不会修改
print(dic)
# 修改
dic['age']=31
print(dic)
# 批量修改
dic.update({'aaa':123,'b':234,'c':345})
print(dic)
# 获取方法
# 得到字典中所有的键
res = dic.keys()
print(res)
# 得到字典中所有的值
res = dic.values()
print(res)
# 得到字典中所有的键值对
res = dic.items()
print(res)
# 删 pop popitem
# 根据键删除值
dic.pop('aaa')
# 默认删除最后一个
dic.popitem()
# 清空字典所有的数据
dic.clear()
print(dic)


# 集合
#定义空集合
se = set()
# 定义一个有数据的集合
se = {1,2,3,1,2,3}
li = [1,2453,1,4,4,4,3,2,1]
li = set(li)
li = list(li)
print(li)
print(se)
# 集合每一个值是唯一的，并且也是无序的
# 集合运算 交集，并集，差
set1 = {1,2,3,4,5,6}
set2 = {3,4,5,6,7,8}
# 交集
se = set1&set2
# 并集
se = set1|set2
# 差
se = set1-set2
print(se)
# 集合只有增加和删除
# 增加 add update
# 添加一个add
set1.add('a')

# 批量添加 update
set1.update({'aaa','bbb','ccc'})

# 删除 pop remove
# pop随机删除
set1.pop()

# 指定删除
set1.remove('bbb')
print(set1)

# 集合的判断
print(set1,set2)
# 判断是否没有交集 没有True 有False
res = set1.isdisjoint(set2)
# 判断是否包含
res = set1.issuperset(set2)
# 判断是否被包含
res = set1.issubset(set2)
print(res)
'''
'''
1.统计一串字符中，每个字母a-z的出现频率，忽略大小写
'''
al = "abcdefghijklmnopqrstuvwxyz"
str1 = 'asdewlhiowhvJDFHLQAJCJLSD'
dic = {}
al = al.lower()
##print(al)
for i in al:
    dic.update({i:str1.count(i)})

    
print(dic)
'''
2.利用26字母和10个数字，随机生成10个8位密码
'''
dic2 = {}
import random #随机数
st = "abcdefghijklmnopqrstuvwxyz0123456789"
##print(random.choice(st))
for i in range(1,11):
    passli = random.choices(st,k=8)
    password = ''.join(passli)
    dic2.update({f'第{i}个密码':password})
##    print(password)
print(dic2)

'''
3.判断用户输入的是不是一个手机号码
'''
phone = input('请输入一个手机号码')

if phone[0]=='1':
    if len(phone)==11:
        if phone.isdigit():
            print('输入的是手机号码')
        else:
            print('输入的不是手机号码')
    else:
        print('输入的不是手机号码')
            
else:
    print('输入的不是手机号码')

























