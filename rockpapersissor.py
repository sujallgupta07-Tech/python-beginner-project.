import random 
com_score = 0
hum_score = 0
while True:
    com = random.choice(["rock", "paper", "scissor"])
    computer = com

    hum = input("Enter rock, paper, scissor :-").strip().lower()
    if hum not in ["rock", "paper", "scissor"]:
            print("invalid input! please enter rock, paper, scissor:-")
            continue
    print("computer chose :",computer)
    if hum == "rock" and com == "scissor":
         hum_score = hum_score + 1
         print(f"cangratulations you won!!your score = {hum_score} and computer score = {com_score}.")

    elif hum == "paper" and com == "rock":
         hum_score = hum_score + 1
         print(f"cangratulations you won!!your score = {hum_score} and computer score = {com_score}.")

    elif hum == "scissor" and com == "paper":
         hum_score = hum_score + 1
         print(f"cangratulations you won!! your score = {hum_score} and computer score = {com_score}. ")
        
    elif hum == com:
        print("draw")

    else :
        print("you lose!!")
        com_score = com_score  + 1
        print(f"your score = {hum_score} and computer score = {com_score}")
    if  hum_score == 3:
        print("you wonn!!.")
        break
    elif com_score == 3:
        print(" sorryy you lose the game!!.")
        break
