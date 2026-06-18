Function

def calc_sum(a,b):
    sum = a+b
    print(sum)

#
#
calc_sum(1,2)
#
#
calc_sum(5,6)


def calc_avg(a,b,c,d):
    sum = a+b+c+d
    avg = sum/4
    print(avg)
    return(avg)

calc_avg(1,2,3,4)
calc_avg(5,6,7,8)
calc_avg(1,2,3,4)
calc_avg(5,6,7,8)
#
def multiply(a = 1,b=3):
    print(a*b)
    return a*b

multiply(1,2)

multiply(3,4)
multiply()# give result of default value(1,3)




list = ['a','b','c','d','e','f']
info= ['ironman','thor','hulk','asd','plr']

def print_item (list):
    for item in list:
        print(item,end=' ')


print_item(info)


def USD_to_INR(USD):
    INR = USD*95.64
    print(INR)
    return INR
USD_to_INR(50)
USD_to_INR(100)
USD_to_INR(200)
USD_to_INR(300)


def facto(n):
    n = int(n)
    fact = 1
    for i in range(1,n+1):
        fact= fact * i

    print(fact)

facto(4)
facto(5)
facto(6)

def identity(x):
    x = int(x)
    if(x%2==0):
        print(x,'is even')

    elif(x%2!=0):
        print(x,'is odd')


identity(5)
identity(7)
identity(4)


Recursion
def num(a):
    if (a == 0):
        return
    print(a, end=' ')
    num(a - 1)

num(5)
num(20)


def num(n):
    if (n==0 ):
        return
    print(n)
    num(n-1)

num(5)

def calc_sum(a):
    sum = a*(a+1)/2
    return sum

print(calc_sum(5))






































