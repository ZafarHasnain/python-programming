# from datetime import datetime

# # Get current hour
# current_time = datetime.now()
# hour = current_time.hour

# # Greet based on time
# if 5 <= hour < 12:
#     print("Good morning, teacher!")
# elif 12 <= hour < 17:
#     print("Good afternoon, teacher!")
# elif 17 <= hour < 21:
#     print("Good evening, teacher!")
# else:
#     print("Good night, teacher!")

import time
t=time.strftime('%H:%M:%S')
hour = int(time.strftime('%H'))
hour =   int(input("Enter the Hour"))
print(hour)

if(hour>=0 and hour<12):
    print("GOod morning sir")
elif(hour>=12 and hour<=16):
    print("Good After noon")
elif(hour>=17 and hour<0):
    print("Good night")
    
