import sys
if len(sys.argv) == 2:
    num = int(sys.argv[1])
else:
    num = 4   # default value
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not prime")
            break
    else:
        print("Prime")
else:
    print("Not prime")
