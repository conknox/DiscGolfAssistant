import random


#The max distance for each type of shot
PUTT = 60
PUTTER_THROW = 200
MIDRANGE_THROW = 250
FAIRWAY_THROW = 300 


#lists 
CATAGORIES = ["putting putter","overstable putter","straight putter","understable putter","overstable midrange","straight midrange","understable midrange","overstable fairway driver","straight fairway driver","understable fairway driver","overstable distance driver","straight distance driver","understable distance driver"]
FUNFACTS = ["Gannon Buhr holds the record for most earnings from PDGA events in a year with $224453, he also holds 2nd and 3rd place.","Paul McBeth has won 6 World titles.","The first official disc golf course was established in 1975 at Oak Grove Park in Pasadena, California.","Ken Climo has won 12 PDGA World Championships, including nine consecutive titles from 1990 to 1998.","Ken Climo has 221 wins in the Pro Division, the most all-time"]
TIPS = ["The first of the 4 flight numbers stands for speed, speed is not how fast the disc goes, but how hard it should be thrown to achieve the desired flight. Discs with higher flight numbers usually go further","The second of four flight numbers stands for glide, and describes a disc's ability to maintain loft during flight","The third of the four flight numbers stands for high-speed turn. It descirbes how likely a disc is to turn at the start of its flight, turn describes when a disc moves to the direction opposite of the side of the body it was released on.","The fourth of the four flight numbers stands for low-speed fade. Fade is the natural tendency of a disc to hook at the end of its flight. Discs will fade in the direction of the side of the body the disc was released on."]

def funfacts():
    fact = random.choice(FUNFACTS)
    return fact

def tipsandtricks():
    tip = random.choice(TIPS)
    return tip

def getdiscs(catagories):
    
    discs = []
    for catagory in catagories:
        user_disc = input(f"Enter your {catagory}: ")
        discs.append(user_disc)
    return discs

   
def whatdisc(dist,dir,bag):
    if dist <= PUTT:
        disc = bag[0]
    elif dist <= PUTTER_THROW:
        if dir == "L":
            disc = bag[1]
        elif dir == "S":
            disc = bag[2]
        elif dir == "R":
            disc = bag[3]
    elif dist <= MIDRANGE_THROW:
        if dir == "L":
            disc = bag[4]
        elif dir == "S":
            disc = bag[5]
        elif dir == "R":
            disc = bag[6]
    elif dist <= FAIRWAY_THROW:
        if dir == "L":
            disc = bag[7]
        elif dir == "S":
            disc = bag[8]
        elif dir == "R":
            disc = bag[9]
    else:
        if dir == "L":
            disc = bag[10]
        elif dir == "S":
            disc = bag[11]
        elif dir == "R":
            disc = bag[12]

    return disc         
        


def main():
    while True:
        print("***Please select [option 5. Edit my bag] to begin***")
        print("1. What disc sould I throw?")
        print("2. Fun Fact")
        print("3. Tips and Tricks")    
        print("4. Show my bag")
        print("5. Edit my bag")
        print("Q. Quit")

        choice = input("Choose an option: ")
        if choice == "1":
            Length = int(input("How far away is the Basket? Enter a distance in feet: "))
            Direction = input("What direction should the shot go? Enter L for Left, R for Right and S for Straight: " )
            ThrowType = input("How will you throw the shot? Enter F for Forehand and B for Backhand: ")  
            if (ThrowType == "F") and (Direction == "L"):
                Direction = "R"

            if (ThrowType == "F") and (Direction == "R"):
                Direction = "L"

            if ThrowType == "F":
                ThrowTypeText = "Forehand"
            if ThrowType == "B":
                ThrowTypeText = "Backhand"
                
            selection = whatdisc(Length,Direction,bag)
            print(f" Throw your {selection} with a {ThrowTypeText      }")
            
        if choice == "2":
            fact = funfacts()
            print (fact)
        if choice == "3":
            tip = tipsandtricks()
            print(tip)                   
        if choice == "4":
            for disc in bag:
                print(disc)
        if choice == "5":
            bag = getdiscs(CATAGORIES)

        if choice == "Q":
            break
          
        else:
            print("Please enter a valid choice")

if __name__ == "__main__":
    main()