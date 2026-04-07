balance=10000
#pin=801991
#cnt=0
#flag=0
while True:
    print("1.Register\n2.login\n3.exit")
    ch=int(input("enter your option"))
    if ch==1:
        print("1.create accunt\n2.deposit\n3.exit")
        opt=int(input("enter  your option"))
        if opt==1:
            user=[]
            user_pin=[]
            user_acc=[]
            new_user=input("enter your name")
            user.append(new_user)
            pin=int(input("create yur pin"))
            bkp=pin
            cnt=0
            while(bkp>0):
                rem=bkp%10
                cnt=cnt+1
                bkp=bkp//10
            if cnt==4:
                print('your pin is correct')
                user_pin.append(pin)
            else:
                print('invalid pin')

            import random
            accn=''
            for  i in range(12):
                res=random.randint(1,12)
                user_acc.append(acc=accn+str(res))
            print(user)
            print(user_acc)
                
           # print(accn)
        elif opt==2:
            if len(new_user)==0:
                print("create account")
                continue
            
            balance=0
            deposit=int(input("enter your deposite ammount"))
            if  deposit>=500:
                balance=balance+deposit 
                print("your balance after deposit",balance)
            else:
                print("depolsit corectly ")
        elif opt==3:
            print("your accont is created")
            break
            
            
           

    if ch==2:
        while True:
            yourpin=int(input("enter your pin"))

            if pin==yourpin:
                print("login succesfully")
                flag=True
                break
            elif pin!=yourpin:
                print("enter pin correctly")
                cnt=cnt+1
                if cnt==3:
                    print("your chances are over")
                    flag=False
                    break        
        while flag:
            print("1.check balance \n 2.Deposit your  cash \n 3.withdraw your cash  \n 4.Exit")
            ch=int(input("enter your choice"))
            if ch==1:
                print("your balance is ",balance)
            elif ch==2:
                deposit=int(input("enter your deposite ammount"))
                if deposit%100==0 or deposit%500==0:
                    balance=balance+deposit 
                    print("your balance after deposit",balance)
                else:
                    print("enter correct denomination")
            elif ch==3:
                withdraw=int(input("enter your with draw your amount"))
                if withdraw%100==0 or withdraw%500==0:
                    if balance>=withdraw:
                        print("\n your cash is sufficient ")
                        print("take your cash",withdraw)
                        balance=balance-withdraw
                        print("your balance after with draw",balance)
                        if balance==0:
                            print("deposit your cash your balance is",balance)
                    
                    else:
                        print("your cash in sufficent")
                        print("your balance is ",balance)
                else:
                        print("enter correct denomination")

                
            elif ch==4:
                print("1.Excelent \n 2.Good \n 3.Average \n 4.Bad")
                feedback=input(" how our bank services are give your opinion ")    
                if feedback=='1':
                    print("THANKYOU")
                    cnt=input("if you can continue your again yes/no")
                    if cnt=='yes':
                        continue
                    else:
                        break
                    
                elif feedback=='2':
                    print("THANKYOU")
                    cnt=input("if you can continue your again yes/no")
                    if cnt=='yes':
                        continue
                    else:
                        break
                
                elif feedback=='3':
                    review=input("if any improvement can take ")
                    print("THANKYOU")
                    cnt=input("if you can continue your again yes/no")
                    if cnt=='yes':
                        continue
                    else:
                        break
                else:
                    review=input("if any improvement can take")
                    print("THANKYOU")
                    
                print("@VISIT AGAIN@")
                
                break
                    
                           
