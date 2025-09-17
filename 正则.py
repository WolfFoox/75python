# 正则
# 正则匹配 本质是一个字符串 定义规则筛选符合要求的字符
# 把符合规则的字符放到列表里面
import re
res = re.findall('^1\d{10}$','12345678901') # ^限制开头 $限制结尾 {}匹配次数
##print(res)

# 元字符
# 1、通配符.
# * 匹配0次或多次   ? 匹配0次或1次    +匹配1次或多次
str1 = 'hello world 12345 蟒蛇'
res = re.findall('.l',str1)




# 正则模式默认为贪婪模式
# 贪婪模式会尽可能多拿 缺点：会有一个回溯的过程
# 非贪婪模式会尽可能少拿 在次数后面加?表示
st1 = '<html><p><span>文本内容</span></p></html>asdfsdgf hello world hello python'
res = re.findall('<.*>',st1)
##print(res)
res = re.findall('<.*?>',st1)
##print(res)

# 集合 []匹配集合里面的任意字符
res = re.findall('[abc123]',st1)
# 所有的数字[0-9] 所有的字母[a-z]
# 匹配除了字母和数字 在集合里面的前面加脱字符取反^
res = re.findall('[^0-9a-zA-Z]',st1)
##print(res)

# 分组匹配 匹配()里面的任意字符外面的字符不保留
res = re.findall('h(.*?)d',st1)
##print(res)
# 保留?:
res = re.findall('h(?:.*)d',st1)
##print(res)

# re模块的其他方法
# compile()把正则表达式提前编译好 用在正则表达式很长的时候
r = re.compile('\d+')
res = r.findall(str1)

# 替换 默认替换所有的字符 替换个数在后面添加
res = re.sub('l','j',st1,2) #  生成字符串
##print(res)

# 切割  多个字符 限制切割次数
res = re.split('[lo]',st1,3)
# |或运算 l或者o字符
res = re.split('l|o',st1)


# match 自带脱字符 只拿开头
res = re.match('hello',st1)
# search 与match类似 但是只匹配一次
res = re.search('hello',st1)
##print(res)
'''
检查用户名是否是由字母数字下划线组成（长度5-8）
[a-zA-Z0-9]{5,8}

检查邮箱是否符合格式（--@--.-）
检查用户的身份证号码是否符合规范
'''
'''
username = input('请输入用户名')
res = re.findall('^[a-zA-Z0-9]{5,8}$',username)

if res:
    print('格式正确')
else:
    print('格式错误')



email = input('请输入你的邮箱:')
res2 = re.findall('^[a-zA-Z0-9]{2,15}@[a-zA-Z0-9]{2,15}.[a-zA-Z]{2,5}$',email)

if res2:
    print('邮箱格式正确')
else:
    print('邮箱格式错误')


ID = input('请输入您的身份证号码：')
res3 = re.findall('^\d{17}[0-9X]$|^\d{14}[0-9X]$',ID)

if res3:
    print('身份证号码格式正确')
else:
    print('身份证号码格式错误')
'''


st = "100,100"
res = re.findall(r'\d+',st)
print(res)
res = [int(i) for i in res]











































