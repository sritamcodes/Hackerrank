arr=[]
if __name__ == '__main__':
    N = int(input())
    for _ in range(N):
        parts=input().split()
        command=parts[0]        
        if command=="insert":
            arr.insert(int(parts[1]),int(parts[2]))
        elif command=="print":
            print(arr)
        elif command=="remove":
            arr.remove(int(parts[1]))
        elif command=="append":
            arr.append(int(parts[1]))
        elif command=="pop":
            arr.pop()
        elif command=="sort":
            arr.sort()
        elif command=="reverse":
            arr.reverse()
