#Loop
# for i in range(5,51,5):
#    print(i)



# n = int(input("tell your number"))


# for i in range(n,n*10+1,n):
#  print(i)

# a = "students"
# # for i in a:
# #     print(i)


# for i in  range(0,len(a),1):
#     print(f"{i} - {a[i]}")



#break continue else


# for i in range(1,50,1):
#     if i == 49:
#          break
#     print(i)
# else:
#     print("break was not encountered")



# for i in range(1,11,1):
#     if i ==5 or i ==7 or i == 9:
#         continue
#     print(i)

# n = int(input("tell your n"))

# for i in range(n+1):
#  print ("hello world")


# n = int(input("tell your no."))

# for i in range(1,n+1):
#     print(f"{i}")


# n = int (input("tell your no."))
# for i in range(n,0,-1):
#     print(i)


# n = int(input("tell your table"))

# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")


# n = int (input("tell your no:-"))
# s = 0
# for i in range(1,n+1):
#   s = s+i
#   print(s)


# n = int (input("tell your no."))
# p = 1
# for i  in range(1,n+1):
#     p = p*i
#     print(p)


# n = int (input("tell your no."))
# s = 0 
# for i in range(1,n+1):
#     s = s+i
#     print(s)                             



# n = int (input("tell your no."))
# oddsum = 0
# evensum = 0
# for i in range(1,n+1):
#     if i%2==0:
#         evensum = evensum + i
#     else:
#         oddsum = oddsum + i
# print(f"your evensum is {evensum} and oddsum is {oddsum}")




# n = int (input("tell your no."))
# for i in range(1,n+1):
#     if n%i == 0:
#      print(i)


# n = int (input("tell your no."))
# s = 0
# for i in range(1,n):
#     if n % i == 0:
#         s = s + i
# if s == n :
#     print("perfect number")
# else: 
#     print("not a perfect no.")

# n = int (input("tell your no."))
# count = 0
# for i in range(1,n+1):
#     if n%i == 0:
#      count = count+1
# if count == 2:
#     print("prime")
# else:
#     print("composit")



# n = input("tell your reverse name:-")
# reverse = ""
# for i in range(len(n)-1,-1,-1):
#  reverse = reverse + n[i]
# if reverse == n :
#  print("palindrom")
# else:
#  print("not a palindrom")


# a = "p@#yn26at^&i5ve"
# char = 0
# symbol = 0
# digit = 0
# for i in a:
#     if i.isalpha():
#         char = char +1
#     elif i.isdigit():
#         digit = digit + 1
#     else:
#         symbol = symbol + 1
        
# print(f"char = {char}, symbol = {symbol}, digit = {digit}")



a = input("give input:-")
char = 0
spchar = 0
digit = 0 
for i in a:
    if (ord(i)>= 65 and ord(i) <=90) or (ord(i) >= 97 and ord(i) <= 122):
        char +=1
    elif (ord(i)>= 48 and ord(i) <= 90):
        digit +=1
    else :
        spchar += 1
print(f"char = {char} , spchar = {spchar}, digit = {digit}")