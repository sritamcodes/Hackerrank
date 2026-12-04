if __name__ == '__main__':
    N = int(input())
    l=[]
    parts=input().split()
    command=parts[0]
    if command=="insert":
        l.insert(int(parts[1]),int(parts[2]))
    elif command=="print":
        print(l)
    elif command=="remove":
        l.remove(int(parts[1]))
    elif command=="append":
        l.append(int(parts[1]))
    elif command=="sort":
        l.sort()
    elif command=="pop":
        l.pop()
    elif command=="reverse":
        l.reverse()
    