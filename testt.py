#DAY77777


#first brick

#number=int(input('give me a number :'))
#def game(number):
#	if number>=12:
#		print('You loose')
#print(game(number)) 

#next brick

#import random
#list=[1,2,3,4,5,6]
#print(random.choice(list))

#first package

#import random
#from english_words import english_words_set
#print(random.choice(list(english_words_set)))

#Another brick

#word=str('coucou')
#length=len(word)
#def defword():
#    return(('_'+' ')*length)
#print(defword())


#GAME!!!!!!

#import random
#from collections import Counter
#word=str('hello')
#length=len(word)
#letterGuessed=''
#penalty=0
#while penalty!=12:
#    guess=str(input("guess a letter or word :"))
#    if len(guess)<=1:
#        if guess in word:
#            k=word.count(guess)
#            for i in range(k):
#                letterGuessed+=guess
#            for char in word:
#                 if char in letterGuessed and (Counter(letterGuessed) != Counter(word)):
#                    print(char)
#                elif (Counter(letterGuessed) == Counter(word)):
#                    print('congratulation! the word was ',word)
#                    break
#                else:
#                    penality=penalty+1
#                    print('_', end=' ', 'penalty =',penalty)
#    elif len(guess)>1:
#            if guess==word:
#                print('congratulation, you win')
#            else:
#                penalty=penalty+5
#                print('_', end=' ', 'penalty =',penalty)


#JEU QUI MARCHE CETTE FOIS CI

import random
from english_words import get_english_words_set
web2lowerset=get_english_words_set(['web2'],lower=True)

listword = list(web2lowerset)
word= random.choice(listword)
penalty=0
hidden = " ".join("_" * len(word))
print(hidden)
while penalty <=12:
    guess=str(input('give me a letter or a word :')).lower()
    if len(guess)==1:
        if guess in word:
            hidden_list = hidden.split(" ")
            start=0
            while True:
                try:
                    c=word.index(guess,start)
                    hidden_list[c] = guess
                    start=c+1
                except ValueError:
                    break
            hidden = " ".join(hidden_list)
            print(hidden, 'penalty=',penalty)
        else:
            penalty=penalty+1
            print(hidden,'penalty=',penalty)
    else:
        if guess == word:
            hidden = word
            print('Bravo ! Le mot était', word)
            break
        else:
            penalty += 5
            print(hidden, 'penalty =', penalty)
    if hidden.replace(" ", "") == word:
        print(f'congratulation! the word was {word}')
    if penalty==12:
        print(f'you lost! the word was {word}')
        break




