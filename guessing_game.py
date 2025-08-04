import random
computer = random.randint(1,10)
count = 0
user = None
while user!= computer:
    user = int(input("Enter the number between 1-10: "))
    count +=1
    if user > computer:
        print("Your guess is too high: ")
    elif user < computer:
        print("Your guess is too low: ")
    else:
        print("You Win") 
        break

if count == 1:
    print(" excellent, You took single attempt")
else:
    print(f"You took {count} attempts")
    