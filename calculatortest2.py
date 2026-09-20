def sum(num1 , num2):
    print(num1+num2)

def sub(num1 , num2):
    print(num1-num2)

def mul(num1 , num2):
    print(num1*num2)

def div(num1 , num2):
    if num2 == 0:
        print('Not defined')
    else:
        print(num1/num2)
print('               ============= SIMPLE CALUCLATOR =======================')
while True:
    print('1 = addition')
    print('2 = substraction')
    print('3 = multiplication')
    print('4 = division')

    solution1 = input('Enter the operation number you requried(1/2/3/4 or q to quit):')
    print(solution1)
    if solution1 == 'q':
        print('Thanks for your responce')
        break
    
    if solution1 not in ('1','2','3','4'):
        print('please type the given numbers only(1/2/3/4 or q to quit)')
        continue
    if solution1 == '1':
        sol1 = float(input('num1 :'))
        sol2 = float(input('num2 :'))
        sum(sol1 , sol2)
        
            
    if solution1 == '2':
        sol1 = float(input('num1 :'))
        sol2 = float(input('num2 :'))
        sub(sol1 , sol2)
    
        
    
    if solution1 == '3':
        sol1 = float(input('num1 :'))
        sol2 = float(input('num2 :'))
        mul(sol1 , sol2)
    
        
    if solution1 == '4':
        sol1 = float(input('num1 :'))
        sol2 = float(input('num2 :'))
        div(sol1 , sol2)
