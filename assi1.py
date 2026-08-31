# Ques 1
for i in range(1,11):
    print(i)

# ques 2
for i in range(1,51):
    if i%2==0:
        print(i)

# ques 3
a = int(input("Enter your number"))
for i in range(1,11):
    print(a,"*", i, "=", a*i)


# ques 4
sum = 0
for i in range(1,101):
 sum += i
print(sum)


# ques 5
for i in range(10,0,-1):
    print(i)



# ques 6
i = 1
while i<=10:
    print(i)
    i+=1


# ques 7
n = int(input("Enter your number"))
fact = 1
i=1
while i<=n:
    fact *= i
    i += 1
print(fact)



# ques 8
j = int(input("Guess the number"))
while j!=0:
    j = (int(input("Guess again")))

print("You guessed right")


# ques 9
i = int(input("Enter your  number"))
count=0
while i!=0:
    i//=10
    count+=1

print(count)


# ques 10
n = 10
a, b = 0, 1
count = 0
while count < n:
    print(a, end=" ")
    a, b = b, a + b
    count += 1



# ques 11
def Greet(name):
    print("hello",name)

Greet('Satyam')


# ques 12
def is_even(a):
    if a%2==0:
        return True
    else:
        return False

print(is_even(4))


# ques 13
def add_no(a,b):
      return a+b
print(add_no(4,6))


# ques 14
def max(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c

print(max(10,5,43))


# ques 15
def count_vowels(word):
   count=0
   for v in word:
      if v=='a' or v=='e' or v=='i' or v=='o' or v=='u':
         count+=1
   return count

print(count_vowels("python"))


# ques 16
s = "Python Programming"
print(s[0:7])


# ques 17
nums = [10, 20, 30, 40, 50, 60]
print(nums[3:6])


# ques 18
s = "Hello World"
print(s[::-1])


# ques 19
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(nums[0:11:2])


# ques 20
s = "Data Science"
print(s[5::1])