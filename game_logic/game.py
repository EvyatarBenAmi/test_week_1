def create_player(name:str) -> dict:
    player = {"name": None, "hand": [], "won_pile":[]}
    if name == False:
        player["name"] = "AI"
    else:
        player["name"] = name

    return {"key":None}


def init_game()->dict:
    p1 = create_player("human")
    p2 = create_player()

    return {"key":None}


def play_round(p1:dict,p2:dict):

    return