# Import & librairies
import random

# Bornage du jeu
min = -10
max = 10

#Dialogue Mimo
win_sentences = [
    "You're too strong for me ! You win ! #DramaMimo ",
    "Welldone ! Maybe too easy for you...",
    "So easy ! You win ! >.>",
    "I let you win... -_-' "
    ]

false_sentences = [
    "*Bump bump !* Error ! Maybe {hint}... ",
    "OMG ! You're so wrong !  Try {hint} !",
    "Well... Maybe you can do it... Try {hint}",
    "Nice try ! Maybe {hint}"
]

OutOfBounds = [
    "*Humhum* I said between {min} and {max}",
    "You're so dumb... I explained my chosen number are between {min} and {max}... '-' ",
    "Are you stupid ? I said between {min} and {max} >w< ",
    "Don't you understand rules ?.. o.O "
]

# Nombre défini par Mimo :
def Mimo_choice():
    Mimo_number = random.randint(min,max)
    return Mimo_number

# Définition de username
print("Hello ! Welcome to this litlle game : Find the number !")
username = input("Please choose a username. ")
while len(username) < 2 or len(username) > 20 :
    username = input ("Sorry... I don't understand... Please enter a username with more than 2 characters and less than 20 characters ")

print(f"Welldone {username} ! Now, it's time to play ! 'w'")

# Fonction du jeu
def Find_the_number():
    user_try = False
    Num_choosen = Mimo_choice ()
    while user_try != Num_choosen :
        user_try = input("Choose a whole number :) ")
        try :
            user_try = int(user_try)
        except ValueError:
            print("Please choose a whole number only ;) ")
            continue

        if min < user_try < Num_choosen :
            sentence = random.choice(false_sentences)
            hint_if = "more"
            sentence = sentence.format(hint=hint_if)
            print(sentence)
            
        elif max > user_try > Num_choosen :
            sentence = random.choice(false_sentences)
            hint_if = "less"
            sentence = sentence.format(hint=hint_if)
            print(sentence)
        elif user_try != Num_choosen :
            sentence = random.choice(OutOfBounds)
            sentence = sentence.format(min=min, max=max)
            print(sentence)

    print(random.choice(win_sentences))

# Start again
def play_again():
    next_played = input(f"ok, {username}, do you want to play again ? (enter yes or no)")
    next_played = next_played.lower()
    while next_played not in ["yes","no","y","n"] :
        next_played = input("I don't understand. Please use yes or no to answer. ")
    return next_played in ["yes","y"]


#User interaction game

print(f"My choosen number is between {min} and {max}. You have infinite tries to find it. Good luck !")
Find_the_number()
while play_again():
    Find_the_number()
print("Alright ! Have a nice day !")
