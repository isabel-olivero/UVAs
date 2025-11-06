from sys import stdin

def func(n,x,k,s):
    i=0
    ans=0
    while (k>0) and (i<n):
        print("ans",ans,"i",i,"k",k)
        if s[i]=="L":
            x-=1
            i+=1
            k-=1
        elif s[i]=="R":
            x+=1
            i+=1
            k-=1
        if x == 0:
            i=0
            ans+=1

        
    return ans



def main():
    t = int(stdin.readline().strip())
    for i in range(t):
        temp=stdin.readline().strip().split()
        n,x,k= int(temp[0]),int(temp[1]),int(temp[2])
        s=stdin.readline().strip()

    
    print(func(n,x,k,s))
main()