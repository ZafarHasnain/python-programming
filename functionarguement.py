# def average(a=4,b=5):
#   print("the avg is:",(a+b)/2)

# # average(3,5)
# # average(6)
# average(b=6)

def average(*numbers):
    print(type(numbers))
    sum=0
    for i in numbers:
        sum = sum+i
        print("average is:", sum/len(numbers))

average(4,6,3)    

