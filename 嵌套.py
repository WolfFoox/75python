# 嵌套
'''
name = ''
while name!='Bob':
    name = input('请输入你的名字')
else:
    print('欢迎回来')


for i in range(1,6):
    for x in range(6-i,1,-1):
        print(" ",end='')
    for j in range(1,2*i):
        print("*",end='')
    print()

for i in range(5,0,-1):
    for x in range(6-i,0,-1):
        print(" ",end='')
    for j in range(1,2*i-2):
        print("*",end='')
    print()
'''

# 多行代码同时缩进：选中后按 ctrl+]
# 多行代码同时减少缩进：选中后按 ctrl+[
# 游戏的登陆界面
name = "Bob"
password = '123456'
Is_login = False
while True:
    mune = input('操作菜单 1-登陆 2-注册 3-开始游戏 4-退出')
    if mune == '1':
        login_name = input('请输入您的用户名')
        login_password = input('请输入您的密码')
        if login_name == name and login_password == password:
            print('登陆成功')
            Is_login = True
        else:
            print('用户名或密码错误')
    elif mune == '2':
        name = input('请输入您的用户名')
        password = input('请输入您的密码')
        print(f'{name}注册成功')
    elif mune == '3':
        if not Is_login:
            print('请先登陆')
        else:
            print(f'欢迎{login_name}回到游戏')
    elif mune == '4':
        print('退出成功，下次再见')
        break
    else:
        print('请输入正确操作')
        

        
