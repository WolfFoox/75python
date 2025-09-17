# 循环语句
i=1
IsGOOD = True
# break 提前终止循环
'''
while i<=6:
    print(f'我吃了{i}个小笼包')
    i = i+1
    if i==3:
        IsGOOD = True
    if not IsGOOD:
        print('小笼包不好吃了')
        break
else:
    print(f'我吐了{i}个小笼包')


print(20*'-')
i=1
while i<=6:
    if i==2:
        print(f'好盆友吃了第{i}个小笼包')
        i = i + 1
        continue
    print(f'我吃了第{i}个小笼包')
    i = i + 1
else:
    print('小笼包都吃完了')

num = 1
while num<=6:
    if num==3:
        num = num+1
        continue
    print(num)
    num = num+1
'''

'''
for 迭代循环 计数循环
'''
##for i in range(6):
##    print(f'我吐了{i+1}个小笼包')
##for j in range(5):
##    for i in range(15,1,-1):
##        print(i,end=' ')
##    print()

# 打印九九乘法表
i = 1
while i<=9:
    j = 1
    while j<=i:
        print(f'{i}x{j}={i*j:2}',end=' ')
        j = j+1
    i = i +1
    print()

for i in range(1,10):
    for j in range(1,i+1):
        print(f'{i}x{j}={i*j:2}',end=' ')
    print()


# 打印三角图形
n = 9
for i in range(n,0,-1):
    for j in range(1,i+1):
        print('*',end='')
    print()


for i in range(n,0,-1):
    print((n-i)*' ',end='')
    for j in range(1,i+1):
        print(f"{'*':>s}",end='')
    print()

for i in range(1,n+1):
    print("{:^9s}".format(i*'*'))


for i in range(n,0,-1):
    print("{:^9s}".format(i*'*'))
























