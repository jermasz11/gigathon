import random
import turtle

negative = ["river","fallen tree","accident","broken road"]
randomevents = ["stranger","highway","gift","tuning station"]
positive = ["fuel tank", "fuel station", "nice road", "town"]
class Game:
    def __init__(self):
        self.playinggame = False
        self.turn = 0
        self.visited = {}
        self.traveledkm = 0
        self.traveledkmthisturn = 0
        self.equipment = []
        self.type = ""
        self.lastevent = None
        self.position = [0,0]
        self.speed = None
        self.rotation = ""
        self.direction = 0
        self.fuel = None
        self.fuelmax = 200
        self.fuel_efficiency = None
        self.mapsize = {
            "maxx": 0,
            "maxy": 0,
            "minx": 0,
            "miny": 0,
        }
        self.thingsonroad = ["negative", "positive"]
        self.gamemode = ""
        self.name = input("Wpisz swoją nazwę: ")
        print(f"Witaj {self.name}! Wybierasz się na wyprawę swoim samochodem.")
        while self.type != "pickup" and self.type != "race car" and self.type != "sedan":
            self.type = input("Wybierz typ swojego samochodu! Pickup - umiarkowana prędkość, umiarkowane zużycie paliwa. Race Car - bardzo szybki, ale szybko zużywa paliwo. Sedan - powolny, ale za to używa mało paliwa: ").lower()
        if (self.type == "pickup"):
            self.speed = 25
            self.fuel_efficiency = 10
        elif (self.type == "race car"):
            self.speed = 45
            self.fuel_efficiency = 25
        elif (self.type == "sedan"):
            self.speed = 15
            self.fuel_efficiency = 5
        extrafueltank = ""
        while self.gamemode != "easy" and self.gamemode != "normal" and self.gamemode != "hard":
            self.gamemode = input("Wybierz poziom trudności: EASY, NORMAL, HARD. Wraz z zwiększaniem poziomu trudności zmieniają się takie wartości jak: ilość paliwa, zużycie paliwa, czy wielkość mapy: ").lower()
        while extrafueltank != "tak" and extrafueltank != "nie":
            extrafueltank = input("Czy chcesz wziąć ze sobą dodatkowy baniak z paliwem? Spowoduje to obnizenie twojej prędkości ale zwiekszy ilość paliwa jaką możesz przewozić. (Tak lub Nie): ").lower()
        if(extrafueltank.lower() == "tak"):
            self.speed *= 0.9
            self.fuelmax = 300
        if(self.gamemode.lower() == "easy"):
            self.fuel_efficiency *= 0.75
            self.mapsize["maxx"] = 250
            self.mapsize["maxy"] = 250
            self.mapsize["minx"] = -250
            self.mapsize["miny"] = -250
            self.fuel = self.fuelmax*0.8
        elif(self.gamemode.lower() == "normal"):
            self.mapsize["maxx"] = 500
            self.mapsize["maxy"] = 500
            self.mapsize["minx"] = -500
            self.mapsize["miny"] = -500
            self.fuel = self.fuelmax*0.6
        elif(self.gamemode.lower() == "hard"):
            self.mapsize["maxx"] = 900
            self.mapsize["maxy"] = 900
            self.mapsize["minx"] = -900
            self.mapsize["miny"] = -900
            self.fuel = self.fuelmax*0.4
            self.fuel_efficiency *= 1.25
        start = ""
        while start != "północ" and start != "południe":
            start = input("Skąd chcesz starować? (północ czy południe) ").lower()
        if start == "północ":
            self.position = [0, 20]
        elif start == "południe":
            self.position = [0, -20]
        while self.rotation not in ["n","s","w","e"]:
            self.rotation = input("W którą stronę jedziemy? (N, S, W, E): ").lower()
        self.changeDirection()
        self.startposition = self.position
        self.startdirection = self.direction
        self.startfuel = self.fuel
    def changeDirection(self):
        match self.rotation:
            case "n":
                self.direction = 0
            case "s":
                self.direction = 180
            case "w":
                self.direction = 270
            case "e":
                self.direction = 90
    def checkFuel(self):
        if(self.fuel <= 0):
            self.fuel = 0
            self.endGame("lose")
            return
    def checkPosition(self):
        if((self.position[0] <= self.mapsize['minx'] or self.position[0] >= self.mapsize['maxx']) or (self.position[1] <= self.mapsize['miny'] or self.position[1] >= self.mapsize['maxy'])):
            self.endGame("won")
            return
    def endGame(self, result):
        self.playinggame = False
        if(result == "lose"):
            print(f"Niestety {self.name}, przegrałeś."
                  f"\nGrałeś jako: {self.type.upper()}."
                  f"\nPoczątkowa pozycja: {self.startposition[0]} {self.startposition[1]}."
                  f"\nPoczątkowy kąt: {self.startdirection}."
                  f"\nPoczątkowe paliwo: {self.startfuel}l."
                  f"\nTryb trudności: {self.gamemode.upper()}."
                  f"\nTwoja pozycja: {self.position[0]} na {self.position[1]}"
                  f"\nTura gry: {self.turn}"
                  f"\nMasz {self.fuel} l paliwa."
                  f"\nSpotkane przez ciebie obiekty na twojej drodze:")
            places = self.visited.keys()
            for place in places:
                print(f"{place}: {self.visited[place]}")
            print("Wyprawa zakończona z powodu braku paliwa.")
            points = self.traveledkm
            match self.gamemode:
                case "easy":
                    points*=0.5
                case "normal":
                    points*=1
                case "hard":
                    points*=2
            print(f"Twój wynik: {points}")
        elif(result == "won"):
            print(f"Brawo {self.name}, wygrałeś."
                  f"\nGrałeś jako: {self.type.upper()}."
                  f"\nTryb trudności: {self.gamemode.upper()}."
                  f"\nPoczątkowa pozycja: {self.startposition[0]} {self.startposition[1]}."
                  f"\nPoczątkowy kąt: {self.startdirection}."
                  f"\nPoczątkowe paliwo: {self.startfuel}l."
                  f"\nTwoja pozycja: {self.position[0]} na {self.position[1]}"
                  f"\nTura gry: {self.turn}"
                  f"\nMasz {self.fuel} l paliwa."
                  f"\nSpotkane przez ciebie obiekty na twojej drodze:")
            places = self.visited.keys()
            for place in places:
                print(f"{place}: {self.visited[place]}")
            print("Wyprawa zakończona sukcesem z powodu dotarcia do granicy mapy.")
            points = self.traveledkm
            match self.gamemode:
                case "easy":
                    points *= 0.5
                case "normal":
                    points *= 1
                case "hard":
                    points *= 2
            print(f"Twój wynik: {points}")
        print("\n[Okno graficzne zostało przygotowane do kolejnej rundy]")
        self.turtle.clear()
    def startGame(self):
        self.turtle = turtle.Turtle()
        self.screen = turtle.Screen()
        self.screen.title("Wizualizator trasy")
        self.screen.setup(width=1000, height=1000)
        self.turtle.speed(0)
        self.turtle.penup()
        self.turtle.hideturtle()
        self.turtle.penup()
        self.turtle.goto(self.mapsize["minx"], self.mapsize["miny"])
        self.turtle.pendown()
        self.turtle.color("red")
        for x in range(2):
            self.turtle.forward(self.mapsize["maxx"] - self.mapsize["minx"])
            self.turtle.left(90)
            self.turtle.forward(self.mapsize["maxy"] - self.mapsize["miny"])
            self.turtle.left(90)
        self.turtle.penup()
        self.turtle.goto(self.position[0], self.position[1])
        self.turtle.showturtle()
        self.turtle.pendown()
        self.turtle.color("green")
        self.turtle.pensize(3)
        self.playinggame = True
        print(f"Zaczynamy wyprawe!"
              f"\nTwoja nazwa: {self.name}"
              f"\nTwoja pozycja: {self.position[0]} na {self.position[1]}"
              f"\nKierunek ruchu: {self.rotation}"
              f"\nMasz {self.fuel}l paliwa"
              f"\nGranice świata: {self.mapsize['maxx']}  {self.mapsize['minx']}"
              f"\nWarunek zakończenia: wyjście poza mape lub brak paliwa")
    def travel(self, km):
        self.traveledkm += km
        self.traveledkmthisturn += km
        match self.rotation:
            case "n":
                self.position[1] += km
            case "s":
                self.position[1] -= km
            case "w":
                self.position[0] -= km
            case "e":
                self.position[0] += km
        self.turtle.goto(self.position[0], self.position[1])
    def getRandomEvent(self):
        event = randomevents[random.randint(0,len(randomevents)-1)]
        if event in self.visited:
            self.visited[event] += 1
        else:
            self.visited[event] = 1
        if event == "stranger":
            print(f"Spotkałeś obcą ci osobę. Opowiada ci ona że potrzebuje troche paliwa. Masz obecnie {self.fuel} litrów paliwa. Dasz jej?(-10 fuel)(Tak lub Nie)")
            answer = input()
            if answer.lower() == "tak":
                self.fuel -= 10
                self.checkFuel()
                print("Obcy w zamian za oddanie troche paliwa zamontował ci nowe koła przez co będziesz mniej spalał.")
                self.fuel_efficiency *= 0.9
        elif event == "highway":
            print(f"Napotkałeś autostrade! Przenosisz się o 70 kilometrów w wybranym kierunku.")
            self.travel(70)
        elif event == "gift":
            print("Znalazłeś prezent na boku ulicy! W środku były przeróżne narzedzia. Pomogą ci one z nie którymi przeszkodami na drodzę.")
            self.equipment.append("tools")
        elif event == "tuning station":
            print("Podczas trasy napotkałeś na stacje tuningu. Wjeżdżasz do niej, a pracownicy ulepszaja ci silnik przez co jesteś szybszy.")
            self.speed += 10
        self.lastevent = event
    def getNormalEvent(self):
        eventtype = self.thingsonroad[random.randint(0,len(self.thingsonroad)-1)]
        if (eventtype == "negative"):
            eventn = negative[random.randint(0,len(negative)-1)]
            match eventn:
                case "river":
                    print("O nie! Na twojej drodze jest rzeka! Musisz wybrać inny kierunek, aby jej uniknąć.")
                    diractionnow = self.rotation
                    while self.rotation not in ["n", "s", "w", "e"] or self.rotation == diractionnow:
                        self.rotation = input("Proszę wybrac inny kierunek: (N,E,S,W)").lower()
                    self.changeDirection()
                case "fallen tree":
                    print("Przed sobą masz zawalone drzewo.")
                    if "tools" in self.equipment:
                        print("Na szczęście masz przy sobie narzędzia. Usuwasz grzewo ze swojej drogi.")
                    else:
                        print("Objeżdżając je tracisz 5l paliwa")
                        self.fuel -= 5
                case "accident":
                    print("Rozwalił ci sie silnik.")
                    if "tools" in self.equipment:
                        print("Na szczęście masz przy sobie narzędzia. Naprawiasz go.")
                    else:
                        print("Zwieksza się zużycie paliwa")
                        self.fuel_efficiency += 5
                    negative.remove(eventn)
                case "broken road":
                    print("Droga przed toba jest uszkodzona. Tracisz predkość.")
                    self.speed -= 5
        elif (eventtype == "positive"):
            eventn = positive[random.randint(0,len(positive)-1)]
            match eventn:
                case "fuel tank":
                    print("Znalazłeś na poboczu baniak z paliwem! Wlewasz sobie dodatkowe paliwo.")
                    if self.fuel + 100 >= self.fuelmax:
                        self.fuel = self.fuelmax
                    else:
                        self.fuel += 100
                case "fuel station":
                    print("Znalazłeś stacje benzynową! Pracownicy zalali ci samochód do pełna.")
                    self.fuel = self.fuelmax
                case "nice road":
                    print("Spotkałeś dobrze wykonaną drogę. Nabrałeś prędkości.")
                    self.speed+=5
                case "town":
                    print("Spotkałeś na swojej drodze miasto. Mieszkańcy dają ci troche paliwa, a twój samochód nabiera prędkości.")
                    self.speed += 5
                    if self.fuel + 50 >= self.fuelmax:
                        self.fuel = self.fuelmax
                    else:
                        self.fuel += 50
        if eventn in self.visited:
            self.visited[eventn] += 1
        else:
            self.visited[eventn] = 1
        self.lastevent = eventn
    def nextTurn(self):
        while (self.playinggame):
            self.checkFuel()
            if not self.playinggame: break
            self.checkPosition()
            if not self.playinggame: break
            self.traveledkmthisturn=0
            self.turn += 1
            print(f"Tura {self.turn}:")
            if(self.turn>1 and self.lastevent != "river"):
                answer = ""
                while answer not in ["n", "s", "w", "e"]:
                    answer = input("Podaj kierunek jazdy: (N,E,S,W) ").lower()
                self.rotation = answer
                self.changeDirection()
            print(f"Pozycja przed ruchem: {self.position[0]} na {self.position[1]}"
                  f"\nStan paliwa przed ruchem: {self.fuel}l")
            action = random.randint(0,10)
            if action == 6 or action == 7 or action == 3 or action == 2:
                self.getNormalEvent()
            elif action == 4:
                self.getRandomEvent()
            self.travel(self.speed)
            print(f"Przejechałeś {self.traveledkmthisturn}km przez co twoja pozycja zmieniła się na: {self.position[0]} na {self.position[1]}")
            self.fuel -= self.fuel_efficiency
            print(f"Stan paliwa po ruchu: {self.fuel}l")