from random import randint

answer = randint(1,10)

while True:
    try:
        guess = int(input('Take your guess between 1 to 10 : '))

        if 0 < guess < 11:
            if guess == answer:
                print("you are a genius")
                break
        else:
            print("i said between 1 and 10 you moron")
    except ValueError:
        print("Please enter an integer")
        continue


