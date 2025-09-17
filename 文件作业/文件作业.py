'''
1.批量生成12月份每天的txt文件
2.生成上面的文件之后，再一次在每个文件中写入文件名
3.将上面生成的所有文件名之后加上‘_NEW' 2023-03-1.txt=>2023-03-1_nex.txt
4.假设有一个英文文本文件，编写一个程序读取其内容，并将里面的大写字母变成小写字母，小写字母变成大写字母 ABC abc
提示：字符串swapcase方法
'''
import os
dirname = '12月份'
if dirname not in os.listdir():
    os.mkdir(dirname)

os.chdir(dirname)

for i in range(1,32):
    st = f'2024-12-{i}.txt'
    with open(st,'w') as fp:
        fp.write(st)

print('生成成功')

file_names = os.listdir()
for i in file_names:
##    print(i)
    new_name = '_new.'.join(i.split('.'))
    os.rename(i,new_name)

print('修改成功')


os.chdir(r'..')

with open('test.txt','r+') as fp:
    s = fp.read()
    s = s.swapcase()
    fp.write(s)
    
print(s)
with open('test.txt','w') as fp:
    fp.write(s)
    

