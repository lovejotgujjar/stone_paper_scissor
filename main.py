import random
from check_result import check_result
while True :
    computer = random.choice(['paper','stone','scissor'])
    print ('\n 1.  stone')
    print (' 2.  paper')
    print (' 3.  scissor')
    print (' 4.  to stop the game')
    choice = int(input('play your chance :  '))
    a = 0
    # choice conversion
    if choice == 1:
        a = 'stone' 
    if choice == 2 :
        a = 'paper'
    if choice == 3 :
        a = 'scissor'
    if choice == 4:
        break

    print ('commputer choice = ',computer)
    check_result(computer , a)