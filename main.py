from functions import create_a_player, roll_a_dice, position, want_to_buy
from validation import throw
from data import BOARD
def start_game():
    print("=== Monopoly ===")
    players = []
    plater_id_1 = create_a_player()   
    playtr_id_2 = create_a_player()
    players.append(plater_id_1)
    players.append(playtr_id_2)
    for plater in players:
        while not (plater["balance"] < 0):
            print(f"{plater["name"]} turn | Balance: {plater["balance"]} NIS")
            throw()
            roll_1 = roll_a_dice()
            roll_2 = roll_a_dice()
            old_position, new_position, val = position(plater["position"], (roll_1 + roll_2))
            if old_position < new_position :
                plater['balance'] = plater['balance'] + val
                
            print(f"Dice: {roll_1} + {roll_2} = {(roll_1 + roll_2)} | Landed on { BOARD[new_position]['name']}")
            if BOARD[new_position]['type'] == 'tax':
                plater['balance'] = plater['balance'] - BOARD[new_position]['amount'] 
                print(f"{plater["name"]} paid tax {BOARD[new_position]['amount']} NIS in rent")
                
            if BOARD[new_position]['type'] == 'property' and BOARD[new_position]['owner'] == None:
                answer = want_to_buy(f"Buy Tiberias for {BOARD[new_position]['price']} NIS? [y/n]:  ")
                if answer and BOARD[new_position]['price'] <= plater['balance']:    
                    BOARD[new_position]['owner'] == plater
                    plater['balance'] = plater['balance'] - BOARD[new_position]['price']
                    print(f"{plater['name']} bought Tiberias.")
                    continue

            if BOARD[new_position]['type'] == 'property' and not BOARD[new_position]['owner'] != plater["name"] :
                print(f"{plater["name"]} paid to the second player {BOARD[new_position]['price']} NIS in rent")
                continue
        





if __name__ == "__main__":
    start_game()