import ollama
from ollama import chat, ChatResponse
import pathlib
from pathlib import Path
import json

def getUserInput():
    userInput = input("What would you like to know?\n>")
    return userInput


def askDevstral(prompt):
    response: ChatResponse = chat(
        model = "devstral:latest",
        keep_alive = 0,
        format = "json",
        messages = [
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )
    return print(str(response.messages.content))


#def addHistory(conversationItem: convoItem):
# Unsure if I want to define addHistory as a separate function or as a class method for
# convoItem...


def moreQuestions(answer):
    repeat = False
    repeatVal = input("Would you like to ask another question? (y/n) ")
    while repeat == False:
        if repeatVal == "y":
            repeat = True
        elif repeatVal == "n":
            print("Your curiosity is beautiful! Devstral is powering down...")
            quit
        else:
            repeatVal = input("This is an invalid input. Please type 'y' for yes, and 'n' for no: ")
    
    while repeat == True:
        userInput = input("What else would you like to know?\n")
        print(askDevstral(userInput))
        repeatVal = input("Would you like to ask another question? (y/n) ")
        
        if repeatVal == "n":
            repeat = False
        
        while repeatVal != "n" or repeatVal != "y":
            repeatVal = input("This is an invalid input. Please type 'y' for yes, and 'n' for no: ")


def readJson():
    fileName = input("What is the name of the file you would like Llama to observe?: ")
    filePath = Path(f"/{fileName}")      # **** LOOK AT RELATIVE PATHS AGAIN ****
    try:
        with open(filePath, 'r') as f:
            content = json.load(f)
            return content
    except FileNotFoundError:
        return print("Please remember to include the .json filename extension!")


class convoItem:
    def __init__(self, userQ, content):
        self.question = userQ
        self.reply = content

    def asdict(self):
        return {
            "User Question:": self.question,
            "Dev's Response:": self.reply
        }

    def summarize(self):
        return askDevstral(f"Can you summarize the question asked: {self.question}, and the reply you gave: {self.reply}?")

    # def __str__(self):
    #    return asdict()

    #def addHistory(alist):


if __name__ == "__main__":
    convoHist = []
    
    prompt = getUserInput()
    dev = askDevstral(prompt)
    conversationItem = convoItem(prompt, dev)
    convoHist = convoHist.append(conversationItem)

    
    
