# 
x = "Python is Fun"

x =(x[::-1])
print(x)

y = "Python is Fun"
y =str(y.split() [::-1])
print(y)

z = "Python is Fun"
z = (z.upper())
print(z)

a = "Python is Fun"
a = (a.replace(" ",""))
print(a)

b = "aeiouAEIOU"
b = (b.replace("aeiou","#").replace("AEIOU","#"))
print(b)

c = "lexicographically"
c = (max(c))
print(c)

d = input("Enter a string: ")
d = str(sorted(d))
print(d)

e = "Python is Fun"
e = str(e.rfind(e[-1])+1)
print(e)

# y = " ".join(y)
# d = "".join(d)

g = [a,b,c,d,e,x,y,z]
print("|".join(g))
var1 = "Ali"
var2 = var1[::-1]

print(var1 == var2)


# #TASKs
# text = "Data Analyst"
# text = text[::-1]
# a= print(text)

# text1 = "Python makes coding easy"
# text1 = text1[-1::-1]
# b = print(text1)

# text2 = "WELCOME TO PYTHON"
# c = print(text2.lower())

# text3 = "Machine learing basics"
# d = print(text3.replace(" ",""))

# text4 = "Pakistan Zindabad"
# e = print(text4.replace("a","@"))

# text5 = "I love python because pyhton is easy"
# f = print(text5.find("python"))

# text6 = "Computer"
# g = print(max(text6))

# text7 = "Programming"
# text7 = "".join(sorted(text7))
# h = print(text7)

# text8 = "Python Programming"
# i = print(text8.count(""))

# text9 = "     Artificial Intelligence      "
# j = print(text9.strip())

# text10 = "Ali@Ahmed@Khan"
# text10 = text10.split("@")
# k = print(text10)

# words = ["Python", "SQL", "Power BI", "Excel"]
# words =" ".join(words)
# l = print(words)

# m = a,b,c,d,e,f,g,h,i,j,k,l
# print(m)
