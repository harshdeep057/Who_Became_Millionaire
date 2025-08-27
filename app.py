import random
import json


with open("que.json" , "r") as file:
    questions=json.load(file)


random.shuffle(questions)

levels=[1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 640000, 1250000, 2500000, 5000000, 10000000]
money=0

def display_question(question, levels):
    print(f"\n\nQuestion for ₹{levels[i]}")
    print(question[0])
    print(f"a-{question[1]}            b-{question[2]}")
    print(f"c-{question[3]}            d-{question[4]}")


def input_convert(alpha_option):
    option=alpha_option.strip().lower()
    answer_index = {'a': 1, 'b': 2, 'c': 3, 'd': 4,'0' : 0}.get(option,"enter vadid option")
    return answer_index


for i in range(0, len(levels)):
    question=questions[i]
    display_question(question, levels)
    reply_by_user=input("Enter your answer (a,b,c,d) or  0 to quit:\n>>>" )
    reply=int(input_convert(reply_by_user))
    if(reply<0 or reply>4):
        print("Enter valid option")
        break
    else:
        if (reply==0):
            if(i==0):
                money=0
            else:
                money = levels[i-1]
            print("Game Terminated")
            break
        elif(reply==question[-1]):
            print(f"Correct Answer You won ₹{levels[i]}")
            money=levels[i]
        elif(reply!=question[-1]):
            print("Wrong Answer")
            if (i<4):
                money=0
            if (i==4):
                money=10000
            if (i==9):
                money=320000
            if (i==14):
                money=10000000
        # print(f"Total Amount Won is ₹{levels[i-1]}")
            break
print(f"Total money won is {money}")
print("Thank You for Playing")