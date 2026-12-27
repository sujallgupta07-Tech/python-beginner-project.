import random 
com  = random.randint(1,20)
tries = 0
while True:
    tries = tries + 1
    hum = int(input("play."))
    if com == hum:
        print(f"cangratulation you won in {tries} tries!!")
        break
    elif com > hum:
        print("go higher")
    elif com < hum:
        print("go lower")

if tries == 5:
    print("you lose the game!!")
    break
