def solve(left,right,cleft,cright,croot,target):
    stack=[(0,croot)]
    while stack:
        node,clone=stack.pop()
        if node==target: return clone
        if left[node]>=0: stack.append((left[node],cleft[clone]))
        if right[node]>=0: stack.append((right[node],cright[clone]))
    return -1

def drawn(seed,n):
    left=[-1]*n; right=[-1]*n
    for i in range(1,n):
        parent=(i-1)//2
        if i%2==1: left[parent]=i
        else: right[parent]=i
    perm=list(range(n)); i=n-1
    while i>0:
        seed=(seed*1103515245+12345)%2147483648; j=(seed//65536)%(i+1)
        perm[i],perm[j]=perm[j],perm[i]; i-=1
    cleft=[-1]*n; cright=[-1]*n
    for node in range(n):
        if left[node]>=0: cleft[perm[node]]=perm[left[node]]
        if right[node]>=0: cright[perm[node]]=perm[right[node]]
    return left,right,cleft,cright,perm[0],seed
seed=1398; check=0
for _ in range(200):
    left,right,cleft,cright,croot,seed=drawn(seed,100000)
    check=(check*131+solve(left,right,cleft,cright,croot,99999))%1000000007
print(f"1398 bench checksum {check}")
