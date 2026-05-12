import random

def spin_row():
    row = ["😀","😁","😂","🥰","😫"]
    row = [random.choice(row) for x in range(3)]
    return row

def interface_row(balance, row):
    print(f'CURRENT BALANCE IS {balance}')
    print("***********************")
    print(" ".join(row))
    print("***********************")


def payout_row(row,bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "😀":
            return bet * 2
        if row[0] == "😁":
            return bet * 2
        if row[0] == "😂":
            return bet * 2
        if row[0] == "🥰":
            return bet * 2
        if row[0] == "😫":
            return bet * 2
        
    return 0




def base():

    balance = 100

    print("***********************")
    print("WELCOME TO SLOT MACHINE")
    print("***********************")

    while True:

        bet = input("How much do you want to bet: ")

        if not bet.isdigit():
            print("PLS reenter, your digits. Error occured!")
            continue

        bet = int(bet)

        if bet > balance:
            print("betting value is too excessive than balance, ERROR")
            continue

        if bet < 0:
            print("betting value is insufficient, ERROR")
            continue

        balance -= bet

        row = spin_row()

        interface_row(balance, row)

        payout = payout_row(row, bet)

        if payout > 0:
            print(f"you won {payout}")

        else:
            print("you lose the game")

        if balance == 0 or balance == bet:
            print("Insuffiecient funds, must play again")
            break

        
        exit = input("Do you want to spin again(Y/N): ").upper()

        if exit != "Y":
            break

    print("GAME OVER")



    
        





    

if __name__ == "__main__":
    base()
