from gigathon.game import Game

wantingtoplay = True
while wantingtoplay:
    game = Game()
    game.startGame()
    game.nextTurn()
    wantingtoplay = None
    while wantingtoplay != "tak" and wantingtoplay != "nie":
        wantingtoplay = input("Czy chcesz zagrać ponownie? (Tak czy Nie): ").lower()
    if wantingtoplay == "tak":
        wantingtoplay = True
    elif wantingtoplay == "nie":
        wantingtoplay = False