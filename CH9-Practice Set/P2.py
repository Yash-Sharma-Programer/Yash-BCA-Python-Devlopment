import random

def game():
    print("You are palying a game!")
    score = random.randint(1, 62)
    
    with open("Hi_Score.txt") as f :
        hiscore = f.read()
        if(hiscore != ""):
            hiscore = int(hiscore)
        else :
            hiscore = 0
    print(f"Your Score: {score}")
    if(score > hiscore):
        with open("Hi_Score.txt", "w") as f :
            f.write(str(score))

    return score



game()
