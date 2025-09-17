# 成员运算符 深浅复制

'''
用于判断
身份运算符：比较的是内存地址
特殊：存在内存池，范围内都是一样的 [-5,256]
变量保存的值是可以发生改变的
'''
li = [1,2,3]
li2 = li

print(li2 is li)

li3 = li.copy()

print(li3 is li)

a = 100
b = 100
print(a is b)

c = -100
print(c is a)

# in 成员运算符
# 不管是序列类型还是散列类型都可以用成员运算符
# 数值类型是不可以判断的，因为数值类型只有一个值
print('成员运算符 in')
print(1 in li)
print(1 not in li)

str1 = 'abcd'
print('a' in str1)


# 总结
'''
判断依据：是否可以根据下标获取值
序列类型：字符串 列表 元组
散列类型：字典 集合
数值类型既不属于散列类型也不属于序列类型

判断依据：修改过后还是不是原本的内存地址
可变类型：列表list 字典dict 集合set
不可变类型：数值类型（整型int 浮点型float 布尔型bool）字符串str 元组tuple
'''

tu = (1,2,3,[1,2,3],{'name':"Bob"})
tu[3][0]=0
print(tu)

# 深浅复制
li = [1,2,3,[4,5,6]]
li1 = li.copy()
print(id(li),id(li1))
print(id(li[3]),id(li1[3])) # 地址相同

# 深复制
import copy
li4 = copy.deepcopy(li)

print(id(li[3]),id(li4[3]))



# 快速获取26个字母
import string
ca = string.ascii_lowercase
num = string.digits
print(ca)
print(num)
# 快速获取10个数字
##num = ''.join([i for i in range(1,11)])
li = [str(i) for i in range(10)]
print(li)
num = ''.join(li)
print(num)
















