print("1.CUSTOMER\n2.OWNER")
login = int(input("Enter your login: "))

veg = ['Brinjal','Tomato','Carrot','Onion','Radish','Lady Finger','Potato','Drum stick']
quant = [10,20,30,50,25,40,15,35]
price = [30,10,50,40,30,35,50,20]

# Track sales
sold_items = []
sold_qty = []
sold_profit = []
users = []

if login == 1:

    customer_name = input("Enter Customer Name: ")
    

    users.append(customer_name)

    cart = []
    cart_kgs = []
    cart_price = []

    while True:
        print("\n1.ADD TO CART\n2.delete item\n3view items\n4.billing\n5exit")
        ch = int(input("Enter choice: "))
        
        if ch == 1:
            print("\nAvailable Items:")
            for i in veg:
                print(i)
            while True:
                idx = input("Enter item index  : ")
                if idx in veg:
                    kgs = float(input("Enter quantity: "))

                    if kgs <= quant[idx]:
                        amount = kgs * price

                        cart.append(veg)
                        cart_kgs.append(kgs)
                        cart_price.append(amount)

                        quant[idx] -= kgs

                        print("Item Added Successfully ")
                        ch=input("enter can u add to cart y/n")
                        if ch=='y':
                            continue
                        elif ch=='n':
                            break
                        
                                    
                    
                    else:
                        print("Out of Stock ")
                else:
                    print("Invalid input  ")
                    break
                    
        # REMOVE ITEM 
        elif ch == 2:
            if len(cart) == 0:
                print("Cart is Empty ")
            else:
                print("\nYour Cart:")
                for i in range(len(cart)):
                    print(i, cart[i], cart_kgs[i])

                ridx = int(input("Enter index to remove: "))

                if ridx < len(cart):
                    veg_idx = veg.index(cart[ridx])

                    # restore stock
                    quant[veg_idx] += cart_kgs[ridx]

                    cart.pop(ridx)
                    cart_kgs.pop(ridx)
                    cart_price.pop(ridx)

                    print("Item Removed Successfully ")
                else:
                    print("Invalid Index ")

        # -------- VIEW CART --------
        elif ch == 3:
            if len(cart) == 0:
                print("Cart is Empty ")
            else:
                print("\nItem\tQty\tAmount")
                for i in range(len(cart)):
                    print(cart[i], "\t", cart_kgs[i], "\t", cart_price[i])

        # -------- BILLING --------
        elif ch == 4:
            if len(cart) == 0:
                print("Cart is Empty ")
            else:
                total = 0
                print("\n------ FINAL BILL ------")
                for i,j,k in zip(cart, cart_kgs, cart_price):
                    print(i,j,k)
                    total = total+cart_price[i]

                    # Track sales
                    if cart[i] in sold_items:
                        sidx = sold_items.index(cart[i])
                        sold_qty[sidx] += cart_kgs[i]
                        sold_profit[sidx] += cart_price[i]
                    else:
                        sold_items.append(cart[i])
                        sold_qty.append(cart_kgs[i])
                        sold_profit.append(cart_price[i])
                    #for i,j,k in zip(cart,cart_kgs,cart_price):
                        #print(i,j,k)

                print("Total Bill =", total)
                print("Thank You ")

        elif ch == 5:
            break

        else:
            print("Invalid Choice ")
            # ================= OWNER =================
elif login == 2:
    user_id=s.Abhiram
    pasword=801991
    flag=0
    cnt=0
    while True:
        newuser=input("user id")
        newpasword=int(input("enter pasword"))
        if newuser==user_id and pasword==newpasword:
            flag=True
        else:
            cnt=cnt+1
            print("pasword or user id is wrong enter correctly")            
            if cnt==3:
                flag=False
                break
    while flag:
        print("\n----- OWNER PANEL -----")
        print("1.ADD ITEM")
        print("2.REMOVE ITEM")
        print("3.UPDATE PRICE")
        print("4.VIEW INVENTORY")
        print("5.VIEW USERS")
        print("6.ITEMIZED PROFIT")
        print("7.EXIT")

        ch = int(input("Enter choice: "))

       
       
           
        if ch == 1:
            while True:
                new_item = input("Enter new item name: ")
                new_qty = float(input("Enter quantity: "))
                new_price = float(input("Enter price per unit: "))

                veg.append(new_item)
                quant.append(new_qty)
                price.append(new_price)

                print("Item Added Successfully ")

                choice = input("Do you want to add another item? (yes/no): ").lower()

                if choice == 'yes' or choice == 'y':
                    continue
                elif choice == 'no' or choice == 'n':
                    break
                else:
                    print("Invalid choice. Exiting...")
                    break

        
        elif ch == 2:
            for i in range(len(veg)):
                print(i, veg[i])

            idx = int(input("Enter index to remove: "))

            if idx < len(veg):
                veg.pop(idx)
                quant.pop(idx)
                price.pop(idx)
                print("Item Removed ")
            else:
                print("Invalid Index ")

        
        elif ch == 3:
            for i in range(len(veg)):
                print(i, veg[i], "- Current Price:", price[i])

            idx = int(input("Enter index to update price: "))

            if idx < len(price):
                new_price = float(input("Enter new price: "))
                price[idx] = new_price
                print("Price Updated ")
            else:
                print("Invalid Index ")

        
        elif ch == 4:
            print("\nItem\tStock\tPrice")
            for i in range(len(veg)):
                print(veg[i], "\t", quant[i], "\t", price[i])

       
        elif ch == 5:
            print("\nRegistered Customers:")
            for u in users:
                print(u)

        
        elif ch == 6:
            print("\nItem\tSold Qty\tProfit")
            total_profit = 0

            for i in range(len(sold_items)):
                print(sold_items[i], "\t", sold_qty[i], "\t", sold_profit[i])
                total_profit += sold_profit[i]

            print("Total Profit =", total_profit)

        elif ch == 7:
            break

        else:
            print("Invalid Choice ")

else:
    print("Invalid Login ")
