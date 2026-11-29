import math
n=200000;h=math.pi/n
s=sum(math.sin((i+.5)*h)**2 for i in range(n))*h
print("%.6f"%(2/math.pi*s))
