import random

print("BOOK MY SHOW.COM")
wallet=10000
print("1.BOOKKING TICKET\n 2.CANCEL TICKET\n3.DEPOSIT WALLET\n.EXIT")
ticket=int(input("enter your option"))
if  ticket==1:
    print("1.HYDERABAD \n2.BANGLORE\n3.CHENNAI\n4.VIJAYAWADA\n 5.vijaz ")
    city=int(input("Enter your City"))
    if city==1:
        print("1.HYDERABAD \n2.SECHUENDRABAD")
        distict=int(input("enter your city "))
        if distict==1:
            print("1.BAHADURPUR \n.2.CHARMINAR \n 3.MALAKPET  ")
            region=int(input("enter your native palce"))
            if region==1:
                print("BAHADURPUR")
                
                print("1.POKIRI\n2.DRAGON\n3.DEVARA\n.4.ORANGE\n5.DURANDHAR" )
                cinema=int(input("enter your movie"))
                if cinema==1:
                    print("1.METRO CINEMA HALL\n 2. APSARA CINEMA Dts")
                    cinihall=int(input("enter your cinemahall"))
                    if cinihall==1:
                          tickets=150
                          ammount=200
                          botickets=int(input("enter how many tickets"))
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                          

                                                                     
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("----SCREEN 1------")
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=200
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=150
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                                  
                if cinema==2:
                    if cinema==1:
                        print("1.METRO CINEMA HALL\n 2. APSARA CINEMA Dts \n3.PVR CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=200
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                              

                                                                     
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("-----SCREEN 2------")
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=200
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=150
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                    if cinihall==3:
                        tickets=200
                        print("AVAILABLE TICKETS",tickets)
                        botickets=int(input("enter how many tickets"))
                        Print("-----SCREEN 1-----")
                        print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                        choice=int(input("enter type of seats"))
                        if choice==1:
                            ballcony=200
                            ammount=ballcony
                        else:
                            if choice==2:
                                classic=150
                                ammount=classic
                            cunt=0
                            while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                        
                if cinema==3:
                    if cinema==1:
                        print("1.APSARA CINEMA HALL Dst\n\n2.PVR CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=200
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                              

                                                                     
                        if cinihall==2:
                              tickets=200
                              print("AVAILABLE TICKETS",tickets)
                              botickets=int(input("enter how many tickets"))
                              print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                              choice=int(input("enter type of seats"))
                              if choice==1:
                                  ballcony=200
                                  ammount=ballcony
                              else:
                                  if choice==2:
                                      classic=150
                                      ammount=classic
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                                
                if cinema==4:
                    if cinema==1:
                        print("1.AMEER CINEMA HALL Dst\n\n2.VGNESH CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=100
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break               
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=150
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=100
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                if cinema==5:
                    print("----PVR CINEMAS->SCREEN 3------")
                    tickets=200
                    print("AVAILABLE TICKETS",tickets)
                    botickets=int(input("enter how many tickets"))
                    print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                    choice=int(input("enter type of seats"))
                    if choice==1:
                        ballcony=150
                        ammount=ballcony
                    else:
                        if choice==2:
                            classic=100
                            ammount=classic
                            cunt=0
                            while botickets<=tickets:
                                cunt=cunt+1
                                tickets=tickets-1                              
                                if cunt==botickets:
                                    ammount=ammount*cunt
                                    bill=ammount
                                    wallet=wallet-bill
                                    print(bill)
                                    break
                            
            if region==2:
                print("1.MAHAVATARA NARASIMHA\n2.BEAST\n3.ARAVINDA SAMETHA VEERA RAGHAVA\n.4.JAMES BOND\n5.VIKRAM")
                cinema=int(input("enter your movie"))
                if cinema==1:
                    print("1.METRO CINEMA HALL\n 2. APSARA CINEMA Dts")
                    cinihall=int(input("enter your cinemahall"))
                    if cinihall==1:
                          tickets=150
                          ammount=200
                          botickets=int(input("enter how many tickets"))
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                          

                                                                     
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("----SCREEN 1------")
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=200
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=150
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                                  
                if cinema==2:
                    
                        print("1.METRO CINEMA HALL\n 2. APSARA CINEMA Dts \n3.PVR CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=200
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break                                                                     
                        if cinihall==2:
                              tickets=200
                              print("AVAILABLE TICKETS",tickets)
                              botickets=int(input("enter how many tickets"))
                              print("-----SCREEN 2------")
                              print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                              choice=int(input("enter type of seats"))
                              if choice==1:
                                  ballcony=200
                                  ammount=ballcony
                              else:
                                  if choice==2:
                                      classic=150
                                      ammount=classic
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                                
                        if cinihall==3:
                            tickets=200
                            print("AVAILABLE TICKETS",tickets)
                            botickets=int(input("enter how many tickets"))
                            print("-----SCREEN 1-----")
                            print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                            choice=int(input("enter type of seats"))
                            if choice==1:
                                ballcony=200
                                ammount=ballcony
                        
                            elif choice==2:
                                classic=150
                                ammount=classic
                                cunt=0
                                while botickets<=tickets:
                                    cunt=cunt+1
                                    tickets=tickets-1                              
                                    if cunt==botickets:
                                        ammount=ammount*cunt
                                        bill=ammount
                                        wallet=wallet-bill
                                        print(bill)
                                        break
                                
                if cinema==3:
                    
                        print("1.APSARA CINEMA HALL Dst\n\n2.PVR CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=200
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                              

                                                                     
                        if cinihall==2:
                              tickets=200
                              print("AVAILABLE TICKETS",tickets)
                              botickets=int(input("enter how many tickets"))
                              print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                              choice=int(input("enter type of seats"))
                              if choice==1:
                                  ballcony=200
                                  ammount=ballcony
                              else:
                                  if choice==2:
                                      classic=150
                                      ammount=classic
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                                
                if cinema==4:
                    if cinema==1:
                        print("1.AMEER CINEMA HALL Dst\n\n2.VGNESH CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=100
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break               
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=150
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=100
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                if cinema==5:
                    print("----PVR CINEMAS->SCREEN 3------")
                    tickets=200
                    print("AVAILABLE TICKETS",tickets)
                    botickets=int(input("enter how many tickets"))
                    print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                    choice=int(input("enter type of seats"))
                    if choice==1:
                        ballcony=150
                        ammount=ballcony
                    else:
                        if choice==2:
                            classic=100
                            ammount=classic
                            cunt=0
                            while botickets<=tickets:
                                cunt=cunt+1
                                tickets=tickets-1                              
                                if cunt==botickets:
                                    ammount=ammount*cunt
                                    bill=ammount
                                    wallet=wallet-bill
                                    print(bill)
                                    break
                    
                        
            elif region==2:
                print("1.MAHAVATARA NARASIMHA\n2.BEAST\n3.ARAVINDA SAMETHA VEERA RAGHAVA\n.4.JAMES BOND\n5.VIKRAM")
                cinema=int(input("enter your movie"))
                if cinema==1:
                    print("1.METRO CINEMA HALL\n 2. APSARA CINEMA Dts")
                    cinihall=int(input("enter your cinemahall"))
                    if cinihall==1:
                          tickets=150
                          ammount=200
                          botickets=int(input("enter how many tickets"))
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                          

                                                                     
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("----SCREEN 1------")
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=200
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=150
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                                  
                if cinema==2:
                    if cinema==1:
                        print("1.METRO CINEMA HALL\n 2. APSARA CINEMA Dts \n3.PVR CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=200
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                              

                                                                     
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("-----SCREEN 2------")
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=200
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=150
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                    if cinihall==3:
                        tickets=200
                        print("AVAILABLE TICKETS",tickets)
                        botickets=int(input("enter how many tickets"))
                        Print("-----SCREEN 1-----")
                        print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                        choice=int(input("enter type of seats"))
                        if choice==1:
                            ballcony=200
                            ammount=ballcony
                        else:
                            if choice==2:
                                classic=150
                                ammount=classic
                            cunt=0
                            while botickets<=tickets:
                                cunt=cunt+1
                                tickets=tickets-1                              
                                if cunt==botickets:
                                    ammount=ammount*cunt
                                    bill=ammount
                                    wallet=wallet-bill
                                    print(bill)
                                    break
                            
                if cinema==3:
                    if cinema==1:
                        print("1.APSARA CINEMA HALL Dst\n\n2.PVR CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=200
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                              

                                                                     
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=200
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=150
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                if cinema==4:
                    if cinema==1:
                        print("1.AMEER CINEMA HALL Dst\n\n2.VGNESH CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=100
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break               
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=150
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=100
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                if cinema==5:
                    print("----PVR CINEMAS->SCREEN 3------")
                    tickets=200
                    print("AVAILABLE TICKETS",tickets)
                    botickets=int(input("enter how many tickets"))
                    print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                    choice=int(input("enter type of seats"))
                    if choice==1:
                         ballcony=150
                         ammount=ballcony
                    else:
                        if choice==2:
                            classic=100
                            ammount=classic
                        cunt=0
                        while botickets<=tickets:
                            cunt=cunt+1
                            tickets=tickets-1                              
                            if cunt==botickets:
                                 ammount=ammount*cunt
                                 bill=ammount
                                 wallet=wallet-bill
                                 print(bill)
                                 break
            elif region==3:
                 print("1.MAHAVATARA NARASIMHA\n2.BEAST\n3.ARAVINDA SAMETHA VEERA RAGHAVA\n.4.JAMES BOND\n5.VIKRAM")
                 cinema=int(input("enter your movie"))
                 if cinema==1:
                        print("1.METRO CINEMA HALL\n 2. APSARA CINEMA Dts")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=200
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                              

                                                                     
                        if cinihall==2:
                              tickets=200
                              print("AVAILABLE TICKETS",tickets)
                              botickets=int(input("enter how many tickets"))
                              print("----SCREEN 1------")
                              print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                              choice=int(input("enter type of seats"))
                              if choice==1:
                                  ballcony=200
                                  ammount=ballcony
                              else:
                                  if choice==2:
                                      classic=150
                                      ammount=classic
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                                
                                  
                 if cinema==2:
                        if cinema==1:
                            print("1.METRO CINEMA HALL\n 2. APSARA CINEMA Dts \n3.PVR CINEMAS")
                            cinihall=int(input("enter your cinemahall"))
                            if cinihall==1:
                                  tickets=150
                                  ammount=200
                                  botickets=int(input("enter how many tickets"))
                                  cunt=0
                                  while botickets<=tickets:
                                      cunt=cunt+1
                                      tickets=tickets-1                              
                                      if cunt==botickets:
                                          ammount=ammount*cunt
                                          bill=ammount
                                          wallet=wallet-bill
                                          print(bill)
                                          break
                                  

                                                                     
                        if cinihall==2:
                              tickets=200
                              print("AVAILABLE TICKETS",tickets)
                              botickets=int(input("enter how many tickets"))
                              print("-----SCREEN 2------")
                              print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                              choice=int(input("enter type of seats"))
                              if choice==1:
                                  ballcony=200
                                  ammount=ballcony
                              else:
                                  if choice==2:
                                      classic=150
                                      ammount=classic
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                                
                        if cinihall==3:
                            tickets=200
                            print("AVAILABLE TICKETS",tickets)
                            botickets=int(input("enter how many tickets"))
                            Print("-----SCREEN 1-----")
                            print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                            choice=int(input("enter type of seats"))
                            if choice==1:
                                ballcony=200
                                ammount=ballcony
                            else:
                                if choice==2:
                                    classic=150
                                    ammount=classic
                                cunt=0
                                while botickets<=tickets:
                                    cunt=cunt+1
                                    tickets=tickets-1                              
                                    if cunt==botickets:
                                        ammount=ammount*cunt
                                        bill=ammount
                                        wallet=wallet-bill
                                        print(bill)
                                        break
                                
                 if cinema==3:
                    if cinema==1:
                        print("1.APSARA CINEMA HALL Dst\n\n2.PVR CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=200
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break
                              

                                                                     
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=200
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=150
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                 if cinema==4:
                    if cinema==1:
                        print("1.AMEER CINEMA HALL Dst\n\n2.VGNESH CINEMAS")
                        cinihall=int(input("enter your cinemahall"))
                        if cinihall==1:
                              tickets=150
                              ammount=100
                              botickets=int(input("enter how many tickets"))
                              cunt=0
                              while botickets<=tickets:
                                  cunt=cunt+1
                                  tickets=tickets-1                              
                                  if cunt==botickets:
                                      ammount=ammount*cunt
                                      bill=ammount
                                      wallet=wallet-bill
                                      print(bill)
                                      break               
                    if cinihall==2:
                          tickets=200
                          print("AVAILABLE TICKETS",tickets)
                          botickets=int(input("enter how many tickets"))
                          print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                          choice=int(input("enter type of seats"))
                          if choice==1:
                              ballcony=150
                              ammount=ballcony
                          else:
                              if choice==2:
                                  classic=100
                                  ammount=classic
                          cunt=0
                          while botickets<=tickets:
                              cunt=cunt+1
                              tickets=tickets-1                              
                              if cunt==botickets:
                                  ammount=ammount*cunt
                                  bill=ammount
                                  wallet=wallet-bill
                                  print(bill)
                                  break
                            
                 if cinema==5:
                    print("----PVR CINEMAS->SCREEN 3------")
                    tickets=200
                    print("AVAILABLE TICKETS",tickets)
                    botickets=int(input("enter how many tickets"))
                    print("1.BALLCONY ==PUSH BACK SEATS+A/c=200\n2.CLASSIC==PUSH BACK SEATS NO A/c=150")
                    choice=int(input("enter type of seats"))
                    if choice==1:
                         ballcony=150
                         ammount=ballcony
                    else:
                        if choice==2:
                            classic=100
                            ammount=classic
                        cunt=0
                        while botickets<=tickets:
                            cunt=cunt+1
                            tickets=tickets-1                              
                            if cunt==botickets:
                                 ammount=ammount*cunt
                                 bill=ammount
                                 wallet=wallet-bill
                                 print(bil)

    elif city==2:
        print("1.kukatpalli\n2.jntu\n3.Nizampet")
        region=int(input("enter your Region"))
        if region==1:
            print("1.kukatpalli\n2.KBHP")
            subreg=int(input("enter your region"))
            if subreg==1:
                print("You have select Kukatpalli")

        
    
                                    

                    
                                


         
