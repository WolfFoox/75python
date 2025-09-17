# 数据类型

##多行注释 alt+3
##取消注释 alt+4

# 字符串格式化
'''
print('%6d' %123)   # 空六格
print('%16d' %1)
print('%.2f' %5)
print('%5f' %5) # 如果长度超过规定则不会做任何操作，只有小于规定才会补
print('%8f' %5)
print('%10f' %5)

print('%d年%02d月%02d日' %(2024,11,9))

print('%5.2f' % 5.5)

print('{:s}'.format('halo'))

print('{:d}'.format(12))

print('{:0<5d}'.format(12)) #左对齐


print('{:0>5d}'.format(12)) #右对齐

print('{:0^5d}'.format(12)) #居中


print('{:%}'.format(0.24))

'''
print('我在{:d}年{:d}月{:02d}日开始{:s}的学习，我-{:s},一定能学好'.format(2024,11,9,'python','李新睿'))







































