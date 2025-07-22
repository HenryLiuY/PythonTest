# a = { 'key1' : 'value1', 'key2' : 'value2', 'key3' : 'value3' }
# print(a)
# print(a['key1'])
# # print(a['abc'])

# a = str(input())
# print(a)
# del a
# a = list(input())
# print(a)
# del a
# a = dict(input())
# print(a)
# del a.

'''
a = {'a','b','c','d','a'}#创建集合a
print('a' in a, 'e' in a)

a = 'hello'
b = 'world'

print(a + ' ' + b)


a = ['a','b','c',3] #创建两个列表
b = [4,7,'love','to','lwl',',','never','change']
print(a,b)
print(a[0:1:3]) #输出指定列表被切割后的指定数据
print(b[1:7])
print(a[3]) #输出指定索引搜索的数据
print(b[7])
a[0:3]='A','B','C'  #修改列表中指定数据，即可以直接修改
print(a)
b.append(347)   #append()函数用于在制定列表末尾添加新数值
print(b)
a[1]=[] #移除a列表中指定索引数据
print(a)
print('a列表数据个数:',len(a),'b列表数据个数:',len(b))  #len()函数用于统计列表数据个数
c=[0,1]   #生成一个嵌入式列表
d=[2,3]
e=[c,d]
print(e)


b = set('hgdhsdfsghdvhgsfs')
print(b)
b.add('fuck')
b.update('good')
print(b)
'''
import os

# a = input()
# b = input("请输入运算符号")
# c = input()
# if b == '+':
#     print(float(a)+float(c))
# elif b == '-':
#     print(float(a)-float(c))
# elif b == '*':
#     print(float(a)*float(c))
# elif b == '/':
#     print(float(a)/float(c))
# elif b == '%':
#     print(float(a)%float(c))
# elif b == '**':
#     print(float(a)**float(c))
# elif b == '//':
#     print(float(a)//float(c))
# else :
#     print("abcd")

a = 'abcdefg123456'

for i in range(len(a)):
    print(a[i], end="")
print("")
del a

import sys
x = 'abcd'
sys.stdout.write(x + '\n')

for i in sys.argv:
    print(i)
print("Python path: ", sys.path)

currentDir = os.getcwd()
print("Current directory: ", currentDir)
files = os.listdir(currentDir)
print("All files in current directory: \n", files)

import glob
pyFiles = glob.glob("*.py")
print("All *.py in current directory: ", pyFiles)
# print("dir() os: \n")
# dir(sys)

print(sys.argv)

# print("Help() sys: \n")
# help(sys.exception)

