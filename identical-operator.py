a = [1,2]
b = [1,2]
c=a
c.append(3)
print(a)
print(a ==b)
print(a is b)
print(a is c)
print(a is not b)
print(id(a),id(b),id(c))
v= None
print(v is not None)


p=[1,2,3]
q=p
r=[1,2,3]
print(p==r, p is r)
print(p is q)
q.append(5)
print(q)
print(p)

s1 = "hello"
s2 = "hello"
print(s1 == s2)

x = [1, 2]
y = x.copy()
y.append(9)
print(x, y, x is y)