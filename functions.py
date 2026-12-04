from validation import ask_valid_name
import random
def create_a_player(balance=1500)->dict:
    playtr = {}
    playtr['name'] = ask_valid_name()
    playtr['balance'] = balance
    playtr["position"] = 1
    return playtr

def roll_a_dice() -> tuple:    
    return random.randint(1,6)
     
def position(position: int, roll: int) -> tuple:
    old_position = position
    if old_position + roll <= 24:
        return old_position, (position + roll), 0
    else:
        return old_position, (position + roll - 24), 200

def want_to_buy(msg: str) -> bool:
    while True:
        answer = input(msg).strip().lower()
        if answer == 'y':
            return True
        if answer == 'n':
            return False
