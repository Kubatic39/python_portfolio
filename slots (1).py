import random
import time

def bank():
    global credits
    global balance
    balance=0
    while True:
        credit_loan=input("How much credit do you want to deposit? (20, 50, 100): ")
        try:
            if credit_loan=="20" or credit_loan=="50" or credit_loan=="100":
                credits+=int(credit_loan)
                print(f"Deposited {credit_loan}. Current balance: {credits}")
                break
            else:
                print("AMOUNT NOT ACCEPTED. PLEASE INSERT CORRECT AMOUNTS.")
        except:
            print("NOT A VIABLE DEPOSIT. TRY AGAIN.")

def spin():
    global losing_streak
    global credits
    credits-=10
    if losing_streak<1:
        slot_1=random.choice(slot_list)
        slot_2=random.choice(slot_list)
        slot_3=random.choice(slot_list)
    elif losing_streak>=1:
        slot_1=random.choice(slot_list_1)
        slot_2=random.choice(slot_list_1)
        slot_3=random.choice(slot_list_1)
        losing_streak-=0.2
    print("Spinning Slots...")
    time.sleep(1)
    print(f"Current Slots: [{slot_1}] [{slot_2}] [{slot_3}]")
    if slot_1=="7" and slot_2=="7" and slot_3=="7":
        print("JACKPOT!!! YOU WIN! +400 credits")
        credits+=400
        losing_streak=0
    elif slot_1 == slot_2 == slot_3:
        print("You Win! +40 credits")
        credits+=40
    #single ☆ win_con
    elif slot_1=="☆" or slot_2=="☆" or slot_3=="☆":
        print("ACTIVATED STICKY WILD CARD!")
        if slot_1=="☆" and slot_2==slot_3:
            print("Star Win! +30 credits")
            credits+=30
        elif slot_2=="☆" and slot_1==slot_3:
            print("Star Win! +30 credits")
            credits+=30
        elif slot_3=="☆" and slot_1==slot_2:
            print("Star Win! +30 credits")
            credits+=30
                #multiple ☆

        elif slot_1 =="☆" and slot_2 == "☆":
            if slot_3 != "7":
                print("Star Win! +30 credits")
                credits+=30
            else:
                print("JACKPOT!!! YOU WIN! +400 credits")
                credits+=400
                losing_streak=0
        elif slot_2 =="☆" and slot_3 == "☆":
            if slot_1 != "7":
                print("Star Win! +30 credits")
                credits+=30
            else:
                print("JACKPOT!!! YOU WIN! +400 credits")
                credits+=400
                losing_streak=0
        elif slot_1=="☆" and slot_3=="☆":
            if slot_2!="7":
                print("Star Win! +30 credits")
                credits+=30
            else:
                print("JACKPOT!!! YOU WIN! +400 credits")
                credits+=400
                losing_streak=0

        else:
            if slot_1=="☆" and slot_2!=slot_3:
                if losing_streak<1:
                    slot_2=random.choice(slot_list)
                    slot_3=random.choice(slot_list)
                elif losing_streak>=1:
                    slot_2=random.choice(slot_list_1)
                    slot_3=random.choice(slot_list_1)
                print(f"Current Slots: [{slot_1}] [{slot_2}] [{slot_3}]")
                if slot_2==slot_3:
                    print("Star Win! +30 credits")
                    credits+=30
                else:
                    print("You lose! Better luck next time...")
            elif slot_2=="☆" and slot_1!=slot_3:
                if losing_streak<1:
                    slot_1=random.choice(slot_list)
                    slot_3=random.choice(slot_list)
                elif losing_streak>=1:
                    slot_1=random.choice(slot_list_1)
                    slot_3=random.choice(slot_list_1)
                print(f"Current Slots: [{slot_1}] [{slot_2}] [{slot_3}]")
                if slot_1==slot_3:
                    print("Star Win! +30 credits")
                    credits+=30
                else:
                    print("You lose! Better luck next time...")
            elif slot_3=="☆" and slot_1!=slot_2:
                if losing_streak<1:
                    slot_2=random.choice(slot_list)
                    slot_1=random.choice(slot_list)
                elif losing_streak>=1:
                    slot_2=random.choice(slot_list_1)
                    slot_1=random.choice(slot_list_1)
                print(f"Current Slots: [{slot_1}] [{slot_2}] [{slot_3}]")
                if slot_1==slot_2:
                    print("Star Win! +30 credits")
                    credits+=30
                else:
                    print("You lose! Better luck next time...")
    elif slot_1!=slot_2 or slot_1!=slot_3 or slot_2!=slot_3:
            print("You lose! Better luck next time...")
            losing_streak+=0.2

def thousand_spin():
    losing_streak=0
    credits=0
    credits_gain=0
    for i in range(1000):
        credits+=10
        if losing_streak<1:
            slot_1=random.choice(slot_list)
            slot_2=random.choice(slot_list)
            slot_3=random.choice(slot_list)
        elif losing_streak>=1:
            slot_1=random.choice(slot_list_1)
            slot_2=random.choice(slot_list_1)
            slot_3=random.choice(slot_list_1)
            losing_streak-=0.2
        if slot_1=="7" and slot_2=="7" and slot_3=="7":
            credits_gain+=400
            losing_streak=0
        elif slot_1 == slot_2 == slot_3:
            credits_gain+=40
        #single ☆ win_con
        elif slot_1=="☆" or slot_2=="☆" or slot_3=="☆":
            if slot_1=="☆" and slot_2==slot_3:
                credits_gain+=30
            elif slot_2=="☆" and slot_1==slot_3:
                credits_gain+=30
            elif slot_3=="☆" and slot_1==slot_2:
                credits_gain+=30
            elif slot_1 =="☆" and slot_2 == "☆":
                if slot_3 != "7":
                    credits_gain+=30
                else:
                    credits_gain+=400
                    losing_streak=0
            elif slot_2 =="☆" and slot_3 == "☆":
                if slot_1 != "7":
                    credits_gain+=30
                else:
                    credits_gain+=400
                    losing_streak=0
            elif slot_1=="☆" and slot_3=="☆":
                if slot_2!="7":
                    credits_gain+=30
                else:
                    credits_gain+=400
                    losing_streak=0

            else:
                if slot_1=="☆" and slot_2!=slot_3:
                    if losing_streak<1:
                        slot_2=random.choice(slot_list)
                        slot_3=random.choice(slot_list)
                    elif losing_streak>=1:
                        slot_2=random.choice(slot_list_1)
                        slot_3=random.choice(slot_list_1)
                    if slot_2==slot_3:
                        credits_gain+=30
                elif slot_2=="☆" and slot_1!=slot_3:
                    if losing_streak<1:
                        slot_1=random.choice(slot_list)
                        slot_3=random.choice(slot_list)
                    elif losing_streak>=1:
                        slot_1=random.choice(slot_list_1)
                        slot_3=random.choice(slot_list_1)
                    if slot_1==slot_3:
                        credits_gain+=30
                elif slot_3=="☆" and slot_1!=slot_2:
                    if losing_streak<1:
                        slot_2=random.choice(slot_list)
                        slot_1=random.choice(slot_list)
                    elif losing_streak>=1:
                        slot_2=random.choice(slot_list_1)
                        slot_1=random.choice(slot_list_1)
                    if slot_1==slot_2:
                        credits_gain+=30
        elif slot_1!=slot_2 or slot_1!=slot_3 or slot_2!=slot_3:
                losing_streak+=0.2

    print(f"Total Credits Spent: {credits} Total Credits Won: {credits_gain} Net Profit/Loss for the Casino: {credits-credits_gain}")


#beginning
print("Welcome to the 3-slot Machine!")
credits=0
losing_streak=0
slot_list=["♈", "♈", "♈", "♈", "♈", "♈", "♈", "♈", "♈", "♊", "♊", "♊", "♊", "♊", "♊", "♊", "♋", "♋", "♋", "7", "7", "☆"]
slot_list_1=["♈", "♈", "♈", "♈", "♊", "♊", "♊", "♋", "♋", "7", "7", "7", "☆"]
print(f"Slot Symbols: ♈ ♊ ♋ 7 ☆")
print(f"You have {credits} credits. Each spin costs 10 credits.")
bank()
print("")

while True:
    print(f"Credits: {credits}")
    lets_go_gambling=input("S to spin or Q to quit: ")
    if lets_go_gambling.upper().strip()=="S":
        if credits>=10:
            spin()
        else:
            print("INSUFFICIENT FUNDS. PLEASE INSERT CREDITS.")
            time.sleep(0.5)
            credits_bank=input("Deposit some credits? (Y/N): ")
            if credits_bank.title().strip()=="Y" or credits_bank.title().strip()=="Yes":
                print("Heading to bank...")
                time.sleep(1.5)
                bank()
    elif lets_go_gambling.upper().strip()=="B":
        print("Heading to bank...")
        time.sleep(0.5)
        bank()
    elif lets_go_gambling.upper().strip()=="T":
        thousand_spin()
    elif lets_go_gambling.upper().strip()=="Q":
        print("Thanks for playing!")
        print(f"Final Credits: {credits}!")
        break

