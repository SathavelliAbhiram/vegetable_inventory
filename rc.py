print("SUPERMARKET MANAGEMENT SYSTEM")

veg = ['Brinjal','Tomato','Carrot','Onion','Radish','Lady Finger','Potato','Drum stick']
quant = [10,20,30,50,25,40,15,35]
price = [30,10,40,30,30,35,50,20]
slp=    [40,25,60,40,65,50,65,35]

sold_items = []
sold_qty = []
sold_profit = []
users = []
cell=[]

while True:
    print("1.CUSTOMER\n2.OWNER\n3.exit")
    login = int(input("Enter your login: "))
 
    if login == 1:        
        cart = []
        cart_kgs = []
        cart_price = []

        while True:

            print("\n1.ADD TO CART  2.REMOVE  3.MODIFY  4.VIEW CART  5.BILLING  6.EXIT")
            ch = int(input("Enter choice: "))

            
            if ch == 1:
                

                while True:

                    print(f"\n{'Index':<6}{'Item':<15}{'Stock':<10}{'Price':<10}")
                    for i in range(len(veg)):
                        print(f"{i:<6}{veg[i]:<15}{quant[i]:<10}{slp[i]:<10}")

                    idx = int(input("Enter item index: "))

                    if 0 <= idx < len(veg):

                        qty = float(input("Enter quantity: "))

                        if qty > 0 and qty <= quant[idx]:

                            
                            if veg[idx] in cart:
                                imp=float(input("enter many Quntity"))  

                                pos = cart.index(veg[idx])
                                cart_kgs[pos] += imp
                                cart_price[pos] = cart_kgs[pos] * slp[idx]
                                quant[idx] -= qty

                                print("Quantity Increased Successfully")

                            
                            else:

                                amount = qty * slp[idx]

                                cart.append(veg[idx])
                                cart_kgs.append(qty)
                                cart_price.append(amount)

                                quant[idx] -= qty

                                print("Item Added Successfully")
                                d=input("add to cart yes/no")
                                if d=='no':
                                    break
                                elif d=='yes':
                                    continue
                                else:
                                    print("invalid option")
                            

                        else:
                            print("Invalid Quantity")

                    else:
                        print("Invalid Index")
        
            elif ch == 2:

                if len(cart) == 0:
                    print("Cart Empty")
                    continue
                else:
                    print(f"\n{'Index':<6}{'Item':<15}{'Qty':<10}")
                    for i in range(len(cart)):
                        print(f"{i:<6}{cart[i]:<15}{cart_kgs[i]:<10}")

                    ridx = int(input("Enter index to remove: "))

                    if 0 <= ridx < len(cart):
                        vindex = veg.index(cart[ridx])
                        quant[vindex] += cart_kgs[ridx]

                        cart.pop(ridx)
                        cart_kgs.pop(ridx)
                        cart_price.pop(ridx)

                        print("Item Removed Successfully")

            
            elif ch == 3:

                if len(cart) == 0:
                    print("Cart Empty")
                else:
                    print(f"\n{'Index':<6}{'Item':<15}{'Qty':<10}")
                    for i in range(len(cart)):
                        print(f"{i:<6}{cart[i]:<15}{cart_kgs[i]:<10}")

                    midx = int(input("Enter index to modify: "))

                    if 0 <= midx < len(cart):

                        vindex = veg.index(cart[midx])

                        print("1.Increase Quantity")
                        print("2.Decrease Quantity")
                        op = int(input("Enter option: "))

                        if op == 1:

                            add_qty = float(input("Enter quantity to add: "))

                            if add_qty <= quant[vindex]:
                                cart_kgs[midx] += add_qty
                                cart_price[midx] = cart_kgs[midx] * price[vindex]
                                quant[vindex] -= add_qty
                                print("Quantity Increased Successfully")

                        elif op == 2:

                            less_qty = float(input("Enter quantity to decrease: "))

                            if less_qty < cart_kgs[midx]:
                                cart_kgs[midx] -= less_qty
                                cart_price[midx] = cart_kgs[midx] * price[vindex]
                                quant[vindex] += less_qty
                                print("Quantity Decreased Successfully")

                            elif less_qty == cart_kgs[midx]:
                                quant[vindex] += cart_kgs[midx]
                                cart.pop(midx)
                                cart_kgs.pop(midx)
                                cart_price.pop(midx)
                                print("Item Removed From Cart")

            
            elif ch == 4:

                if len(cart) == 0:
                    print("Cart Empty")
                    continue

                total = 0

                print(f"\n{'Index':<6}{'Item':<15}{'Qty':<10}{'Price':<10}{'Amount':<12}")
                

                for i in range(len(cart)):
                    vindex = veg.index(cart[i])
                    amount = cart_kgs[i] * price[vindex]

                    print(f"{i:<6}{cart[i]:<15}{cart_kgs[i]:<10.2f}{price[vindex]:<10.2f}")

                    total += amount

                
    

            
            elif ch == 5:

                if len(cart) == 0:
                    print("Cart Empty")
                    continue

                customer_name = input("Enter Customer Name: ")
                while True:
                    phone = input("Enter Phone Number: ")
                    if len(phone) != 10:
                        print("Invalid Phone Number")
                        continue

                    if phone[0] not in ['6','7','8','9']:
                        print("Invalid Phone Number")
                        continue

                    i = 0
                    valid = True
                    while i < 10:
                        if phone[i] < '0' or phone[i] > '9':
                            valid = False
                            break
                        i += 1
                    if valid==True:
                        break


                    if valid == False:
                        print("Invalid Phone Number")
                        print("enter correct phone number")
                        continue

                users.append(customer_name)
                cell.append(phone)

                total = 0

                print(f"\n{'Item':<15}{'Qty':<10}{'Price':<10}{'Amount':<10}")
                

                for i in range(len(cart)):

                    vindex = veg.index(cart[i])
                    amount = cart_kgs[i] * slp[vindex]

                    print(f"{cart[i]:<15}{cart_kgs[i]:<10}{slp[vindex]:<10}{amount:<10.2f}")

                    total += amount

            
                    sold_items.append(cart[i])
                    sold_qty.append(cart_kgs[i])
                    sold_profit.append(amount)

            
                print(f"{'TOTAL BILL':<22} ₹{total:.2f}")

                cart.clear()
                cart_kgs.clear()
                cart_price.clear()
            elif ch == 6:
                break
    elif login == 2:

        owner_id = "Abhiram"
        owner_password = 801991
        uid = input("Enter Owner ID: ")
        pwd = int(input("Enter Password: "))
        if uid == owner_id and pwd == owner_password:
            while True:
                print("\n1.ADD\n2.REMOVE\n3.MODIFY\n4.VIEW INVENTORY\n5.USERS\n6.PROFIT\n7.EXIT")
                ch = int(input("Enter choice: "))                
                if ch == 1:
                    name = input("Enter item name: ")

                    if name in veg:
                        idx = veg.index(name)
                        add_qty = float(input("Enter quantity to add: "))
                        quant[idx] += add_qty
                        print("Quantity Updated")
                    else:
                        qty = float(input("Enter quantity: "))
                        pr = float(input("Enter price: "))
                        veg.append(name)
                        quant.append(qty)
                        price.append(pr)
                        slp.append(pr)
                        print("New Item Added")

        
                elif ch == 2:

                    for i in range(len(veg)):
                        print(i, veg[i])

                    idx = int(input("Enter index: "))

                    if 0 <= idx < len(veg):
                        veg.pop(idx)
                        quant.pop(idx)
                        price.pop(idx)
                        slp.pop(idx)
                        print("Item Removed")

                
                elif ch == 3:

                    for i in range(len(veg)):
                        print(i, veg[i], quant[i])

                    idx = int(input("Enter index: "))

                    if 0 <= idx < len(veg):

                        print("1.Increase Quantity")
                        print("2.Decrease Quantity")
                        op = int(input("Enter option: "))

                        if op == 1:
                            add_qty = float(input("Enter quantity to add: "))
                            quant[idx] += add_qty
                            print("Quantity Increased")

                        elif op == 2:
                            less_qty = float(input("Enter quantity to decrease: "))
                            if less_qty <= quant[idx]:
                                quant[idx] -= less_qty
                                print("Quantity Decreased")
                            else:
                                print("Not Enough Stock")

                
                elif ch == 4:

                    print(f"\n{'Index':<6}{'Item':<15}{'Stock':<10}{'Cost':<10}{'Sell':<10}{'UnitProfit':<12}")
                    

                    for i in range(len(veg)):
                        unit_profit = slp[i] - price[i]

                        print(f"{i:<6}{veg[i]:<15}{quant[i]:<10.2f}{price[i]:<10.2f}{slp[i]:<10.2f}{unit_profit:<12.2f}")                
                elif ch == 5:

                    if len(users) == 0:
                        print("No Customers Yet")
                    else:
                        print(f"\n{'Index':<6}{'Customer Name':<20}{'Phone Number':<15}")
                    

                        for i in range(len(users)):
                            print(f"{i:<6}{users[i]:<20}{cell[i]:<15}")                            
                elif ch == 6:
                    print(f"\n{'Item':<15}{'Qty Sold':<12}{'Revenue':<12}{'Profit':<12}")
                    total_qty_sold = 0
                    total_revenue = 0
                    total_profit = 0
                    for i in range(len(veg)):
                        qty_sold = 0
                        revenue_item = 0
                        for j in range(len(sold_items)):
                            if sold_items[j] == veg[i]:
                                qty_sold += sold_qty[j]
                                revenue_item += sold_profit[j]

                        unit_profit = slp[i] - price[i]
                        item_profit = unit_profit * qty_sold
                        print(f"{veg[i]:<15}{qty_sold:<12.2f}{revenue_item:<12.2f}{item_profit:<12.2f}")
                        total_qty_sold += qty_sold
                        total_revenue += revenue_item
                        total_profit += item_profit                    
                    print(f"{'TOTAL QTY SOLD':<15}{total_qty_sold:.2f}")
                    print(f"{'TOTAL REVENUE':<15}{total_revenue:.2f}")
                    print(f"{'TOTAL PROFIT':<15}{total_profit:.2f}")
                elif ch == 7:
                    break
        else:
            print("Access Denied")
            print("enter correct login cedntials")            
    elif login == 3:
        print("shop will open Tommorrow")
        break
    else:
        print("Invalid Login")
