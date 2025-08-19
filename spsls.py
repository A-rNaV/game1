import random
user_score=0
computer_score=0
while(user_score<5 and computer_score<5):
    num=random.randint(1,5)
    if num==1:
        cpu="stone"
    elif num==2:
        cpu="paper"
    elif num==3:
        cpu="scissor"
    elif num==4:
        cpu="lizard"
    else:
        cpu="spock"
    user=input("Enter your choice(stone, paper, scissor, lizard, spock): ")
    user=user.lower()
    if user=="stone" and (cpu=="scissor" or cpu=="lizard"):
        print(f"you chose {user} and the cpu chose {cpu}, you win!!")
        user_score+=1
    elif user=="paper" and (cpu=="stone" or cpu=="spock"):
        print(f"you chose {user} and the cpu chose {cpu}, you win!!")
        user_score+=1
    elif user=="scissor" and (cpu=="paper" or cpu=="lizard"):
        print(f"you chose {user} and the cpu chose {cpu}, you win!!")
        user_score+=1
    elif user=="lizard" and (cpu=="paper" or cpu=="spock"):
        print(f"you chose {user} and the cpu chose {cpu}, you win!!")
        user_score+=1
    elif user=="spock" and (cpu=="scissor" or cpu=="stone"):
        print(f"you chose {user} and the cpu chose {cpu}, you win!!")
        user_score+=1
    elif user==cpu:
        print(f"you chose {user} and the cpu chose {cpu}, it's a draw")
    else:
        print(f"you chose {user} and the cpu chose {cpu}, computer wins!!")
        computer_score+=1
if user_score==5:
    print("You won the game!!!")
else:
    print("The CPU won the game!!!")