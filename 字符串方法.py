# 字符串方法
'''
字符串本身不可修改
如果需要修改会生成一个新的字符

正下标 从0开始 从左往右
负下标 从-1开始 从右往左

'''
str1 = 'hello world'
print(str1)
# 通过切片获取指定长度的字符 结束值对应的字符获取不到

# 替换 replace
str2 = str1.replace('o','a')
print(str2)
# 后面的数字代表的是替换的个数
str2 = str1.replace('o','a',1)
print(str2)


# 字符串的切割
# split()会把单词拆分成一个一个的字符串放到列表里面
str2 = str2.split()
print(str2)
# 指定切割符
str2 = str1.split('o')
print(str2)
# 指定切割的次数
str2 = str1.split('o',1)
print(str2)
# 如果在同一个地方切了两次，会生成空字符
# 可以指定多个字符为切割符
str2 = str1.split('ll')
print(str2)

# 把列表转为字符串
# 通过str内置函数转换，会把中括号当作普通的字符放到字符串里面
# 通过join拼接，前面的内容是不同数据之间的连接符
# join拼接字符串 限制列表里面的元素都要是字符串类型
str3 = '*'.join(str2)
print(str3)
str3 = ':'.join(['20','42','56'])
print(str3)

# 字符串的查找
# index 通过字符找下标
# 如果字符串里面有多个该字符，只能从前往后获取下标值
str2 = str1.index('o')
print(str2)
str2 = str1.index('o',5)
print(str2)
# 如果找不到元素就会报错
# find 通过字符找下标
# 如果找不到元素不会报错，会得到-1代表没有找到
# 优先使用find方法，因为报错会终止程序的执行
str2 = str1.find('o',8)
print(str2)

# 统计字符在字符串里面出现的次数
str1 = '123123123'
print(str1.count('1'))

# 字符串的判断方法 得到的结果为bool值
str1 = 'hello world'
str2 = 'a123'
str3 = '123456'
str4 = '你好世界'
# 判断是否全是中文或者字母
print(str1.isalpha())
print(str4.isalpha())
# 判断是否全是数字
print(str3.isdigit())
# 判断是否全是小写字母
print(str1.islower())
# 判断是否全是大写字母
print(str1.isupper())
'''
# find()

# '\a' 提示音 '\n'换行 
#'\t'制表符 一个 '\t'代表8个空格 补齐8个长度
# r'' 取消转义
print(r'hello \n world')

# 列表 可以存放不同类型的数据
li = [1,10,2,3,'A',False,'python',10,10]
##print(li[5][0])

# 列表的增删改查
# 1.通过下标拿到指定的数据
print(li.index('python'))
# 列表没有find方法
# 统计元素在列表中出现的次数 count()
print(li.count(1))

# 列表的增加
# append 添加到后面
li.append(0.5)
# insert 插到指定下标处
li.insert(3,'test')
# extent 批量添加 在最后面一次性添加多个数据
li.extend(['test2','acrane'])

print(li)

# 列表的删除
# pop()默认删除最后一个元素，加下标删除指定元素

# remove()根据名称删除元素

# del() 批量删除 结合切片使用

# clear() 清空列表里所有的元素

print('-'*20)
while(li.count(10)):
    li.remove(10)

print(li)

# 批量替换
li[0:3] = ['hello']
print(li)

# 复制
li2 = li.copy()
print(li2)

# 通过id 查看地址
print(id(li),id(li2))

# 反向
li2.reverse()
print(li2)

# 排序sort()
'''

li = [10,12,45,10,12,12,16,15,10]
li2 = li.copy()
for item in li2:
    if(li.count(item)>1):
        li.remove(item)

print(li)



































