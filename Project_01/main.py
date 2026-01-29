"""
Game ke Rules

Teen cheezein hoti hain:

Snake (S)

Water (W)

Gun (G)

          Jeet–Haar ke Rules 👇

Choice 1	 Choice 2	       Winner
Snake	      Water	      🐍 Snake peeta hai → Snake wins
Water	       Gun	      💧 Water gun kharab karta hai → Water wins
Gun	          Snake	      🔫 Gun snake ko maar deta hai → Gun wins
Same	      Same	      🤝 Draw
"""

# PROJECT 1: SNAKE, WATER, GUN GAME (bina function ka use kiye beginner friendly code )

import random

while True:
    options = ["snake", "water", "gun"]

    user = input(
        "\nSNAKE, WATER, GUN -->> inme se koi ek enter karo game khelne ke liye : "
    ).lower()

    computer = random.choice(options)
    if user not in options:
        print("\nPlease Choose an option from given Options, Thank You!\n")
    elif user == computer:
        print(f"\nYou choose 😎: {user}")
        print(f"Computer choose 🤖: {computer}")
        print("\nResult: Draw! 😄 Same choice by both\n")
        while True:
            gameCont = input(f"Fir se khelna chahta hai re game bol 😜? (y/n): ").lower()
            if gameCont == "y" or gameCont == "n":
                break
            else:
                print("\nAbe y/n me se ek choose kro...😏\n")
                continue
        if gameCont == "y":
            continue
        elif gameCont == "n":
            break
    elif user == "snake" and computer == "water":
        print(
            f"\nYou choose 😎: {user}\nComputer choose 🤖: {computer}\n\nResult: You 😎 Win! 🐍 Snake drinks water\n"
        )
        while True:
            gameCont = input(f"Fir se khelna chahta hai re game bol 😜? (y/n): ").lower()
            if gameCont == "y" or gameCont == "n":
                break
            else:
                print("\nAbe y/n me se ek choose kro...😏\n")
                continue
        if gameCont == "y":
            continue
        elif gameCont == "n":
            break
    elif user == "water" and computer == "snake":
        print("Result: Computer 🤖 Wins! 🐍 Snake drinks water")
        while True:
            gameCont = input(f"Fir se khelna chahta hai re game bol 😜? (y/n): ").lower()
            if gameCont == "y" or gameCont == "n":
                break
            else:
                print("\nAbe y/n me se ek choose kro...😏\n")
                continue
        if gameCont == "y":
            continue
        elif gameCont == "n":
            break
    elif user == "water" and computer == "gun":
        print(
            f"\nYou choose 😎: {user}\nComputer choose 🤖: {computer}\n\nResult: You 😎 Win! 💧 Water damages the gun\n"
        )
        while True:
            gameCont = input(f"Fir se khelna chahta hai re game bol 😜? (y/n): ").lower()
            if gameCont == "y" or gameCont == "n":
                break
            else:
                print("\nAbe y/n me se ek choose kro...😏\n")
                continue
        if gameCont == "y":
            continue
        elif gameCont == "n":
            break
    elif user == "gun" and computer == "water":
        print("Result: Computer 🤖 Wins! 💧 Water damages the gun")
        while True:
            gameCont = input(f"Fir se khelna chahta hai re game bol 😜? (y/n): ").lower()
            if gameCont == "y" or gameCont == "n":
                break
            else:
                print("\nAbe y/n me se ek choose kro...😏\n")
                continue
        if gameCont == "y":
            continue
        elif gameCont == "n":
            break
    elif user == "gun" and computer == "snake":
        print(
            f"\nYou choose 😎: {user}\nComputer choose 🤖: {computer}\n\nResult: You 😎 Win! 🔫 Gun kills the snake\n"
        )
        while True:
            gameCont = input(f"Fir se khelna chahta hai re game bol 😜? (y/n): ").lower()
            if gameCont == "y" or gameCont == "n":
                break
            else:
                print("\nAbe y/n me se ek choose kro...😏\n")
                continue
        if gameCont == "y":
            continue
        elif gameCont == "n":
            break
    elif user == "snake" and computer == "gun":
        print("Result: Computer 🤖 Wins! 🔫 Gun kills the snake")
        while True:
            gameCont = input(f"Fir se khelna chahta hai re game bol 😜? (y/n): ").lower()
            if gameCont == "y" or gameCont == "n":
                break
            else:
                print("\nAbe y/n me se ek choose kro...😏\n")
                continue
        if gameCont == "y":
            continue
        elif gameCont == "n":
            break
