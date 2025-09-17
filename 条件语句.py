# 条件语句
'''
比较运算符
>, <, <=, >=, ==, !=

'''
# if 语句
'''
money = 0
if money >=10:
    print('我可以吃粉')
elif money >= 5:
    print('我可以吃包子')
elif money >= 1:
    print('我可以吃馒头')
else:
    print('我可以吃空气')

'''
# 逻辑运算符
'''
逻辑与 and 并且
逻辑或 or 或者
逻辑非 not 取反
'''

# 逻辑短路

num1 = float(input('请输入第一个数'))
num2 = float(input('请输入第二个数'))
num3 = float(input('请输入第三个数'))

max = num1
if max<num2:
    max = num2
    if max < num3:
        max = num3
        
elif max < num3:
    max = num3

print(f'最大的数为{max}')




































