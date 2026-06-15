a = int(input("Enter your age: "))

# if,elif,else,ladder

if(a>=18):
    print("You are above the age consent")
    print("Good for you")

elif(a<0):
    print("This is invalid Negative age")


elif(a==0):
    print("This is invalid 0 age")


else:
    print("You are the below the age consent")

print("End of the programe")