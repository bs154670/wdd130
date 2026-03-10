# Please enter a number: 3
# In ComIng daYs, it wiLl Not be poSsiBle to suRviVe SpiRitUalLy WitHouT tHe GuiDinG, DirEctIng, cOmfOrtIng, aNd ConStaNt InfLueNce of thE hOly ghOst.
# Would you like to enter another number? yes
# Please enter a number: 4
# In cOminG daYs, It wIll Not Be pOssiBle To sUrviVe sPiriTualLy wIthoUt tHe gUidiNg, DireCtinG, cOmfoRtinG, aNd cOnstAnt InflUencE of the holY ghOst.
# Would you like to enter another number? yes
# Please enter a number: 5
# In coMing Days, it wIll nOt be possIble To suRvive spirItualLy wiThout the GuidiNg, dIrectIng, ComfoRting, and consTant InfluEnce Of thE holY ghoSt.
# Would you like to enter another number? yes
# Please enter a number: 10
# In coming Days, it wIll not be possible To survive spiritualLy without the guidiNg, directIng, comfoRting, and constant Influence Of the holY ghost.
# Would you like to enter another number? no
# Goodbye

def main():
    while True:
        try:
            number = int(input("Please enter a number: "))
            if number < 1 or number > 10:
                print("Please enter a number between 1 and 10.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    
    message = "In coming Days, it wIll not be possible To survive spiritualLy without the guidiNg, directIng, comfoRting, and constant Influence Of the holY ghost."
    modified_message = ""
    
    for i in range(len(message)):
        if (i + 1) % number == 0:
            modified_message += message[i].upper()
        else:
            modified_message += message[i].lower()
    
    print(modified_message)
    
    while True:
        another = input("Would you like to enter another number? ").strip().lower()
        if another == "yes":
            main()
            break
        elif another == "no":
            print("Goodbye")
            break
        else:
            print("Please answer with 'yes' or 'no'.")
if __name__ == "__main__":    main()

