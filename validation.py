def ask_valid_name() -> tuple:
    while True:
        name = input("Enter yure name  :").strip().lower()
        if isinstance(name, str):
            return name
            
def throw() -> tuple:
       return input("Press Enter to roll the die  :").strip()
        
