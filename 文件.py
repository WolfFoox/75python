# 文件
'''
保存变量

字符编码
ASCII
UNICODE  字符集
UTF-8 UTF-16 编码规则
编码 解码
中国有GBK
'''

str1 = '你好世界'
str2 = str1.encode(encoding = 'utf-8')
print(str1,str2)

# 文件打开
'''
语法格式：open('文件地址','打开文件的模式')
打开模式：
'r' 可读
w write 写
a append 追加
第三个参数为文件编码格式，默认使用cp936
open('','',encoding = 'utf8')

flush()保存文件
close()关闭并保存文件

一次性写入多个数据writlines([])
读取指定长度的内容read(n)

移动光标的位置 file.seek(0)
读取一行的内容
file.readline()
读取多行的内容
file.readlines()
'''
# 可读可写模式
# r+:在写入的时候 文件打开的光标在最后一位
# w+:在写入的时候，文件打开的光标在第一位清空文件的内容，重新写入新内容
# a+:在写入的时候，文件打开的光标在最后一位 写入的数据之间添加到已有内容的后面
'''
file = open('test.txt','r+')
file.write('hello world')
print(file.read())
file.close()
'''

# 字节文件 视频 音频 图片 二进制
##file = open('wolf.ico','rb')
##print(file.read())
# 文件打开后都需要做关闭的操作 不然后面程序的运行该文件都会一直占用电脑内存
##file.close()

# 文件自动关闭 with open
# as 重命名
'''
with open('test.txt','r') as fp:
    print(fp.read())
'''
    
'''
1.批量生成12月份每天的txt文件
2.生成上面的文件之后，再一次在每个文件中写入文件名
3.将上面生成的所有文件名之后加上‘_NEW' 2023-03-1.txt=>2023-03-1_nex.txt
4.假设有一个英文文本文件，编写一个程序读取其内容，并将里面的大写字母变成小写字母，小写字母变成大写字母 ABC abc
提示：字符串swapcase方法
'''
'''
for i in range(1,32):
    st = f'2024-12-{i}.txt'
    file = open(st,'w')
    file.write(st)
    file.close()

with open('test.txt','r+') as fp:
    s = fp.read()
    s = s.swapcase()
    fp.write(s)
    

import os
for i in range(1,32):
    st = f'2024-12-{i}.txt'
    os.remove(st)
'''

'''
文件流
字符流
字节流
'''
import io
# 生成字符流对象
# 生成字符临时假文件
str_io = io.StringIO()
str_io.write("my name is Li")
str_io.seek(0)
print(str_io.read())

# get_value() 不需要重新定义光标的位置
print(str_io.getvalue())

str_io.close() # 关闭文件

# 生成字节临时假文件
by_io = io.BytesIO()
by_io.write(b'my name is byte')
print(by_io.getvalue())
by_io.close()

# 文件目录操作 文件夹的操作
import os
# 获取当前文件的路径
print(os.getcwd())
# 切换工作目录 该路径必须要存在
os.chdir(r'F:\document\personal\codepractice\python\workpackage\75基础')
print(os.getcwd())

# 查看当前文件夹工作目录下面的所有文件和文件夹
# 有参数查看指定目录下
print(os.listdir(r'F:\document\personal\codepractice\python\workpackage\75基础'))

# 创建文件 文件夹已经存在则不能创建
filename = '12月份'
if filename not in os.listdir():
    os.mkdir('12月份')

# 删除文件夹
##os.rmdir(filename)

# 创建多层目录
##os.makedirs(r'aaa\bbb\ccc')
##
##os.removedirs(r'aaa\bbb\ccc')

import shutil
# 可以删除带文件的文件夹
shutil.rmtree('12月份')

# 删除文件
##os.remove(r'./lili.txt')
# 重命名
##os.rename()

# 调用系统命令
##os.system('python')

# 遍历文件夹
res = os.walk(r'F:\document\personal\codepractice\python\workpackage\75基础')
print(res)
os.path.join(r'F:\document\personal\codepractice\python\workpackage\75基础','css')

'''
循环-函数-类-模块-包-项目
模块：就是python文件
包：就是存放了python文件的文件夹
'''
import lila
lila.add(56,6)

# 局部导入
from lila import minus
minus(9,6)

# 导入模块路径会有限制
import sys
# 添加其他有python文件的文件夹地址 可以导入该地址的模块使用
print(sys.path)
sys.path.append(r'F:\document\personal\codepractice\python\workpackage\75基础')

# 当前文件执行 __name__的值为__main__
# 导入模块执行 __name__的值为模块名

# 自己测试的代码写在判断里面
if __name__=='__main__':
    print('test')


'''
考试：
装饰器异常 正则

考试卷
选择题
填空题
判断题
编程题
总分100分 及格60分

需要的知识点 自己罗列出来完成
28号讲解试卷 需要在8点上课之前发考卷
编程题需要用python文件 前面的发word文件
文件命名格式 日期_姓名

不及格 
'''












































