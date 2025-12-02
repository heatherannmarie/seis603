x = (1,2,3,4)

a,b,*c = x

print(a)
print(b)
print(c)

a,*b,c=x

print(a)
print(b)
print(c)

*a,b,c=x
print(a)
print(b)
print(c)

a,b,c,d,*e=x

print(a)
print(b)
print(c)
print(d)
print(e)