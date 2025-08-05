print("Welcome to the Space Adventure! You have found yourself on a spaceship in the middle of a galaxy, and you have to explore it! You will be faced with 2 options, enter the number based off of which option you like better. Good Luck!")
print()
q1 = int(input("You have woken up for the day, what will you do first? \n 1) Check the ship logs \n 2) Go to the bridge\n"))
print()
if q1 == 1:
    a11 = int(input("While checking the logs, you find that there is an unidentified object listed on it. What will you do next?\n 1) Follow the path towards the unidentified object \n 2) Steer the spaceship away from the unidentifed object\n"))
    if a11 == 1:
        a22 = int(input("Oh no! You have come face to face with an evil alien! What should you do? \n 1) Attack them \n 2) Run away\n"))
        if a22 == 1:
            print("GAME OVER! You have been captured by the alien! Better luck next time!")
        else:
            a33 = print("That was close! You escape unharmed, great job! Report your findings back down to Earth for the rest of the world to hear!")
    else:
        a23 = int(input("You steer away safely, but discover a new planet nearby.\nWhat will you do?\n 1) Land and explore\n 2) Stay in orbit and scan the surface\n"))
        print()
        if a23 == 1:
            print("You land on the planet and discover ancient alien ruins!")
            print("You recover valuable data and make history!")
        else:
            print("Your scans reveal signs of life underground, but without landing, you can't learn more.")
            print("Still, your cautious approach earns praise back on Earth. Well done, explorer!")
else:
    a12 = int(input("You rush to the bridge and see a strange signal on the main display.\nWhat will you do?\n 1) Investigate the signal\n 2) Ignore it and plot a new course\n"))
    print()
    if a12 == 1:
        print("You follow the signal and find a mysterious alien beacon.")
        print("It transmits star maps to a new galaxy full of possibilities!")
        print("Your journey is just beginning... To be continued!")
    else:
        print("You set a new course away from danger and continue charting the stars.")
        print("Sometimes, caution is the best path in deep space. Safe travels, Captain!")