
if __name__ == '__main__':
    n = int(input())
    integer_list = map(int, input().split())
    for i in range(n):
        t=tuple(integer_list)  
    print(hash(t))#Pypy 3 it is not working because of the updated hash algorithms 
    