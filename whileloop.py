x= 1
while x<= 5:
    print("*"* x)
    x+=1
print('done')


#guess game
special_number = 9
startCount = 0
endCount = 3
while startCount < endCount:
    guessNumber = int(input('guess the number'))
    startCount += 1
    if guessNumber == special_number:
        print("you won!!!")
        break
    else:
        print('sorry you failed!')

#car game
command = ''
#using true in while loop means all the code in while loop is true until break
while True:
    command = input(">").lower()
    started = False
    if command == 'start':
        if started:
            print('car has already started....')
        else:
            started = True
        print('car started... ready to go!!!')

    elif command == 'stop':
        if not started:
            print("car has already stopped")
        else :
            started = False
        print('car stopped!')

    elif command == 'help':
        print('''
        how may i help you
              choose 
            start - to start the car
            stop - to stop the car
            quit - to exit
        ''')
    else:
        print('i dont understand')


