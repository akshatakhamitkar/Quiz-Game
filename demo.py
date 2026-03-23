import random

questions=[
    { "question":"Which is the smallest country in the world?", "answer":"vatican city"},
    { "question":"How many bones are there in adult human?", "answer":"206"},
    { "question":"Which planet is known as Red Planet?", "answer":"mars"},
    { "question":"Which is the longest river in the world?", "answer":"the nile"},
    { "question":"How many colors are there in rainbow?", "answer":"seven"},
    { "question":"What is the capital of canada?", "answer":"ottawa"},
    { "question":"How many elements are in modern periodic table?", "answer":"118"},
    { "question":"What is the chemical formula of water?", "answer":"h2o"},
    { "question":"Name the process by which plants make their own food", "answer":"photosynthesis"},
    { "question":"Which planet is closest to the sun?", "answer":"mercury"},
    { "question":"Name the chemical formula of Iron", "answer":"fe"},
    { "question":"How many bones are there in human ear", "answer":"3"},
    { "question":"What is the ph of human body", "answer":"7"},
    { "question":"What is the normal human temperature in degree", "answer":"37"},
    { "question":"Which animal is known as the best friend of human", "answer":"dog"},
    { "question":"How many moons do earth have?", "answer":"1"},
    { "question":"How many planets are there in solar system", "answer":"8"},
    { "question":"Which country went on mars in first attempt", "answer":"india"},
    { "question":"What is the capital of germany", "answer":"berlin"},
    { "question":"What is the capital of russia", "answer":"moscow"},
    { "question":"Which country was known as the golden bird", "answer":"india"},
    { "question":"Which month have 28 days", "answer":"all"},
    { "question":"Rare blood group in world", "answer":"rh null"},
    { "question":"Which animal is the most intelligent", "answer":"elephant"},
]
while True:
    score =0
    random.shuffle(questions)

    for q in questions:
        print(q["question"])
        user_answer = input("Enter answer: ").lower()

        if user_answer == q["answer"]:
            print("That's correct!!\n")
            score += 1
        else:
            print("Wrong!!!")
            print("Correct answer is:", q["answer"], "\n")

    print("Your final score is:", score)

    total = len(questions)
    percentage = (score  / total)* 100
    if percentage >=95:
        print("Excellent")

    elif  percentage >=80:
        print("Very Good")

    elif percentage >=65:
        print("Good")

    elif percentage >=40:
        print("Can do better")

    else :
        print("Need Improvement") 

    print("Percentage: {:.2f}%".format(percentage))

    try:
        with open("highscore.txt", "r") as file:
             high_score = float(file.read())

    except:
            high_score = 0

    if percentage > high_score:
            with open("highscore.txt", "w") as file:
                file.write(str(percentage))
                print(" New High Score!")

    else:
      print("High Score remains:", high_score)


    play_again = input("Do you want to play again? (yes/no): ")
    if play_again.lower() != "yes":
      print("Thanks for playing!")
      break