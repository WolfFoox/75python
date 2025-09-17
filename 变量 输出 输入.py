year = 2024
month = 11
date = 12
'''
s = f"{year}年{month}月{date}日"
print(s)

print("今天收获了%s" %"巧克力")

print("%05d" % 3)
print("{:0<5d}".format(3))
print(f'{month}')

print('不知为啥{1:s}想要{0:s}'.format('apple','Dave'))

print('圆周率为{:06.2f}'.format(3.1419526))

# format f默认格式有8位，限制不大于8则不会有任何改变

name = '李新睿'
print(f'我在{2024:d}年{11:02d}月{12:02d}日开始{"python":s}的学习，我{name:s}一定可以学好，我的身高是{153.115:.2f}cm')

# 高精度模块 decimal
print(1.2-1.1)
import decimal
num = decimal.Decimal('1.2')-decimal.Decimal('1.1')
print(num)
'''

# 变量 输出 输入
'''
变量名命名规则 见名知意
1.不可以以数值开头
2.不可以用关键字和内置函数命名
3.不能用空格隔开（可以用下划线连接）

定义的规范
1.英文字母+下划线+数字
2.见名知意
3.不推荐用中文或拼音
'''
'''
# 查看关键字 keyword
import keyword
print(keyword.kwlist)

# 查看内置函数
print(dir(__builtins__))
'''
'''
# 输出 print() end = '\n' 换行 sep = ' '
print(111,end = '')
print(222)
print(1,2,3,sep='+')


# 输入内置函数
'''
'''
功能：接受用户数据
使用：input('提升内容')
'''
'''
name = input('请输入您的用户名:')
print(f'欢迎{name}来到直播间')
# input接收到的都是字符串
luckynumber = input('请输入您的幸运数字：')
print(type(luckynumber))
'''


import math
pi = math.pi
r = float(input('请输入圆的半径'))
c = 2*pi*r
s = r**2*pi

print(f'圆的周长为{c:.2f}')
print(f'圆的面积为{s:.2f}')


































































