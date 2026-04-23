
# result
def check_result(computer ,a) :
    if computer==a:
        print ('its draw😁')

    else :
        if computer == "stone":
            if a == 'paper':
                print('you win👍')
            elif a=='scissor':
                print('you lose😫')
            else :
                print('enter valid choice')  


        if computer =='scissor':
            if a == 'stone':
                print ('you won👍')
            elif a == 'paper':
                print ('you lose😫')
            else :
                print ('enter valid choice')


        if computer =='paper':
            if a == 'scissor':
                print ('you win👍')
            elif a == 'stone':
                print ('you lose😫')
            else :
                print (' enter valid choice')
