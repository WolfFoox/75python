'''
1、一个列表，里面都是整数，要求删除一个元素，
使得剩余元素的乘积最大(需要考虑是否有负数存在)

（1）没有负数的情况
（2）负数个数为奇数的时候删除最大的负数
（3）负数个数为偶数个的时候删除最小的正数
（4）没有正数，负数个数为奇数，删除最大的负数
（5）没有正数，负数个数为偶数个，删除最小的负数

'''
li = [1,2,3,4,0]
pmin = max(li)
num_ne = 0
nmax = min(li)
for item in li:
    if item<0:
        num_ne +=1
        if abs(item)<abs(nmax):
            nmax = item
    else:
        if item < pmin:
            pmin = item

if num_ne%2:
    li.pop(li.index(nmax))
else:
    li.pop(li.index(pmin))

print(li)

###############################
# 返回要删除的数字
def search_del(li):
    #得到所有的负数
    neg = [i for i in li if i<0]
    # 得到所有的正数
    pos = [i for i in li if i>=0]
    # 对正数，负数列表排序
    neg.sort()
    pos.sort()
    if len(neg)==0: # 没有负数的情况
        return pos[0]
    elif len(pos)==0: # 没有正数的情况
        if len(neg)%2==0: # 当负数个数为偶数个的时候
            return neg[0]
        else:
            return max(neg)
    else:
        if len(neg)%2==0:
            return pos[0]
        else:
            return neg[-1]

li = [-1,-6,6,45,23,66]
res = search_del(li)
print(res)
li.remove(res)
    

'''
2、a_list = [1,2,3,4,5,6,7,8,9]. 请写出你想到最精简的代码
    1、请把每个项元素都+1
    2、将其中的偶数去除掉
    3、再把list中每个元素相乘

'''
a_list = [1,2,3,4,5,6,7,8,9]
a_list = [i+1 for i in a_list]
print('每个项元素都+1后的列表')
print(a_list)
a_list = [i for i in a_list if i%2==1]
print('将其中的偶数去除掉后的列表')
print(a_list)
multi = 1
for i in a_list:
    multi *= i
print(f'list中每个元素相乘得到的值为:{multi}')

###############################



'''
3、给定一个列表和一个值，列表中数字两两相加如果
有等于这个值的，就返回这两个值的索引，
否则返回[-1, -1],比如：
    1. 给定列表[1, 5, 7, 20], 给定值12，返回[1,2]
    2. 给定列表[1, 2, 6, 8 ], 给定值2，返回[-1, -1]

'''
li = [1, 5, 7, 20]
li2 = [1,2,6,8]
def func(li,n):
    l = len(li)
    for i in li:
       li2 = li.copy()
       li2.remove(i)
       for j in li2:
           if i+j == n:
               return [li.index(i),li.index(j)]
    return [-1,-1]

print(f'返回的索引为：{func(li,12)}')

#############################
lil = []
def judge(li,value):
    for i in range(len(li)-1):
        # i 是列表里面的每个元素的下标值
        for j in range(i+1,len(li)):
            if li[i] + li[j] == value:
                lil.append([i,j])
                
    if lil:
        return lil
    else:
        return [-1,-1]
    

value = int(input('请输入指定的数值'))
print(judge(li,value))

'''
4、定义一个类，可以对输入的文章进行统计，要求实现以下几个方法：
    1. 统计出各个单词出现的次数和频率
    2. 查看出现频率最多的前10个单词
    3. 输入单词能够得到单词的出现次数和频率

正则匹配 \b\b \w字母 数字 下划线 汉字
通过空格 符号 当做切割符 把文章切割为具体的每个单词存放到列表里面
计算出列表的长度
次数 count方法统计
频率 次数/总长度
单词为键 次数频率为值
'''
string = """
There are moments in life when you miss someone so much that you just want to pick them from your dreams and hug them for real! Dream what you want to dream;go where you want to go;be what you want to be,because you have only one life and one chance to do all the things you want to do.
May you have enough happiness to make you sweet,enough trials to make you strong,enough sorrow to keep you human,enough hope to make you happy? Always put yourself in others’shoes.If you feel that it hurts you,it probably hurts the other person, too.
The happiest of people don’t necessarily have the best of everything;they just make the most of everything that comes along their way.Happiness lies for those who cry,those who hurt, those who have searched,and those who have tried,for only they can appreciate the importance of people
who have touched their lives.Love begins with a smile,grows with a kiss and ends with a tear.The brightest future will always be based on a forgotten past, you can’t go on well in lifeuntil you let go of your past failures and heartaches.
When you were born,you were crying and everyone around you was smiling.Live your life so that when you die,you're the one who is smiling and everyone around you is crying.
Please send this message to those people who mean something to you,to those who have touched your life in one way or another,to those who make you smile when you really need it,to those that make you see the brighter side of things when you are really down,to those who you want to let them know that you appreciate their friendship.And if you don’t, don’t worry,nothing bad will happen to you,you will just miss out on the opportunity to brighten someone’s day with this message.
"""
import re
class calculate:
    def __init__(self):
##        self.st = ""
        self.count = dict()
        

    def inputStr(self,string):
        self.st = string

    def calculate(self):
        st1 = self.st.lower()
##        print(st1)
        li = re.findall(r"([a-z]*)\b",st1)
        se = set(li)
        for item in se:
            n = 0
            for i in li:
                if item == i:
                    n +=1
            if item.isalpha():
                self.count.setdefault(item,n)
        print('统计完毕')

    def check_10(self):
        k = list(self.count.keys())
        v = list(self.count.values())
##        print(k,v)
        for i in range(10):
            mm = max(v)
            print(f'出现频率第{i+1}的单词是:{k[v.index(mm)]},出现次数为{mm}')
            k.remove(k[v.index(mm)])
            v.remove(mm)

    def check(self):
        word = input('请输入需要查询的单词')
        word = word.lower()
        v = list(self.count.values())
        tot = sum(v)
        n = self.count.get(word,'没有这个单词')
        if n == '没有这个单词':
            n=0
        print(f'{word}出现的次数为{n},频率为{n/tot}')

CA = calculate()
CA.inputStr(string)
CA.calculate()
CA.check_10()
CA.check()

###########################
class Word:
    def __init__(self,string):
        # 转小写
        string = string.lower()
        all_word = re.split('[\n. ,;?!]',string)
        # 去除空字符
        all_word = [i for i in all_word if i!='']
        print(all_word)
        # 得到所有单词总数
        total = len(all_word)
##        print(all_word)
        self.word = {}
        for i in all_word:
            # 得到每个单词的次数
            num = all_word.count(i)
            # 计算出每个单词的频率
            p = num/total
            # 保存次数和频率
            self.word[i] = {'次数':num,'频率':p}
    def word_item(self):
        # 得到字典中的所有元素
        # 转列表
        word_list = list(self.word.items())
        # 通过匿名函数进行排序 排序的方式根据次数排序 从大到小
        word_list.sort(key = lambda x:x[1]['次数'],reverse=True)
        
##        print(self.word.items)
        # 返回次数出现最多的前10个
        return word_list[0:10]
    def get_word(self,key):
        # 根据键获取值 []获取不存在不会报错
        value = self.word.get(key,'该单词不存在')
        return value


W = Word(string)

print(W.word_item())
print(W.get_word('you'))

'''
进阶班：,inux基本使用 数据库基本操作 mysql redis mongdb
一月十日开始上课 主讲：莉莉
一月六日有新班开班
'''
















