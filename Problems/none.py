s = []
t = []
gcd = 0
n,m = map(int,input("Enter:").split())

for i in range(1,n+1):
  if n%i==0 and i <=n:
    s.append(i)

for i in range(1,m+1):
 if m%i==0 and i <=m:
  t.append(i)

s = set(s)
t = set(t)
b = s.intersection(t)
b = list(b)
max = b[0]
print(f"The Greatest Common Divisor Of {n}:")
for i in b:
  if i>max:
    max = i

print(max)