def create_card(rank:str,suite:str) -> dict:

    create = {"r": rank, "s": suite, "v": None}
    
    if rank == "2":
        create["v"] = 2
    elif rank == "3":
        create["v"] = 3
    elif rank == "4":
        create["v"] =4
    elif rank == "5":
        create["v"] =5
    elif rank == "6":
        create["v"] =6
    elif rank == "7":
        create["v"] =7
    elif rank == "8":
        create["v"] =8
    elif rank == "9":
        create["v"] =9
    elif rank == "10":
        create["v"] =10
    elif rank == "J":
        create["v"] =11
    elif rank == "Q":
        create["v"] =12
    elif rank == "K":
        create["v"] =13
    elif rank == "A":
        create["v"] =14
    
    return create


def compare_cards(p1_card:dict, p2_card:dict) -> str:

        if p1_card["value"] > p2_card["value"]:

            return "p1 won"
        
        elif p2_card["value"] > p1_card["value"]:

            return "p2 won"
        
        elif p2_card["value"] == p1_card["value"]:

            return "WAR"
        

def create_deck() -> list[dict]:
   
    deck = []
    for i in "H","C","D","S":
        for j in "2","3","4","5","6","7","8","9","10","J","Q","K","J":
            deck.append(create_card(j,i))

    return deck


def shuffle(deck:list[dict]) -> list[dict]:

    return [{"key":None}]