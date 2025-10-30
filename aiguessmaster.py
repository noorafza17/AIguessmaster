low=1
high=100
tries=0

while True:
    guess=(low+high)//2 #f= formated
    tries+=1
    print(f"My guess is: {guess}")

    print("Is my guess correct")
    print("Type 'c' for correct, 'h' if your number is greater and 'l' if your number is lesser")
    feedback= input("Your choice:").lower()

    if feedback=="c":
        print(f"Yay! I guessed your number {guess} in{tries} tries!")
        break
    elif feedback=="h":
        low=guess+1
    elif feedback=="l":
        high=guess-1
    else: 
        print("check you number")