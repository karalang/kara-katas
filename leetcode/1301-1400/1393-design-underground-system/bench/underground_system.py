# LeetCode #1393 bench -- Python: the star arm: open trips in a
# dict by id, completed route totals in a dict by (from, to) pair.
# O(1) per op.
class Sys:
    def __init__(self): self.open={}; self.routes={}
    def check_in(self,id,s,t): self.open[id]=(s,t)
    def check_out(self,id,s,t):
        frm,start=self.open.pop(id); total,count=self.routes.get((frm,s),(0,0)); self.routes[(frm,s)]=(total+t-start,count+1)
    def avg(self,frm,to):
        total,count=self.routes[(frm,to)]; return total/count

seed=1393; check=0
for _ in range(20):
    sys=Sys(); t=0
    for i in range(100000):
        id=i%10000
        seed=(seed*1103515245+12345)%2147483648; frm=(seed//65536)%100+1
        seed=(seed*1103515245+12345)%2147483648; to=(seed//65536)%100+1
        seed=(seed*1103515245+12345)%2147483648; t+=(seed//65536)%5+1
        sys.check_in(id,frm,t)
        seed=(seed*1103515245+12345)%2147483648; t+=(seed//65536)%20+1
        sys.check_out(id,to,t)
        if i%100==99: check=(check*131+int(sys.avg(frm,to)*1000.0+0.5))%1000000007
print(f"1393 bench checksum {check}")
