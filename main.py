import numpy as np


if __name__ == '__main__':
    print('Prime Time')

def primetest(x):
    prime=True
    xmax = int(np.sqrt(x))
    for i in range(2, xmax+1,1):
        # print("  ",i)
        if (x/i) == int(x/i):
            prime = False
            break
    return prime




for x in range(2,100):
    primelist = []
    primecount = 0
    start = x ** 2
    end = (x+1) ** 2
    print(f'{x:5d} {x**2:8d}   ',end=' ')
    for num in range(start,end,1):

        if primetest(num):
            primelist.append(num)
            #print(f'{num:5d}',end=' ')
            primecount +=1
    print("(",primecount,")",primelist)


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
