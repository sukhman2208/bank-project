user_name=input("Enter your name:- ")

balance=0
def admin():
    global balance
    global user_name
    print("")
    print("Username:- ",user_name)
    print("user Balance:- ₹",balance)
def user():
    global balance
    while True:
        print("\n=========USER MENU==========\n")
        print("1) ⚖️ Check balance")
        print("2) 📥 Deposit Amount")
        print("3) 📤 Withdraw Amount ")
        print("4) ❌ Quit\n")
        user_menu=input("🤔💭 Your Choice:- ")
        if user_menu=="1":
            print("⚖️ Current Balance:- ₹",balance)

        elif user_menu=="2":
            deposit=float(input("📥 Deposit Amount:- "))
            balance += deposit 
            print("Your 📥 Deposit is successful. 👛 New Balance:- ₹",balance)

        elif user_menu=="3":
            withdraw=float(input("📤 Withdraw Amount:- "))
            print("The Amount to be taken out:- ₹",withdraw)
            if balance>=withdraw:
                balance-=withdraw
                print("Your Withdraw 📤 is successful. 👛 New Balance:- ₹",balance)
            else:
                print("🔔 💰Insufficient Balance mount💰 🔔")

            
        elif user_menu=="4":
            print("Quit ❌ the USER MENU ")
            break
        else:
            print("🚫 invalid choice")

def main():
    while True:
    
        print("-----------------------------\n")
        print("          MAIN MENU          \n")
        print("-----------------------------")

        print("1)  Admin ")
        print("2)  User ")
        print("3)  Exit ")
        user_choice=input("Which 🤔 choice would you prefer? \n ")
        if user_choice=="1":
            admin()

                
        elif user_choice=="2":
            print("       🤝 𝐖𝐄𝐋𝐂𝐎𝐌𝐄")
            user()
        
           
        elif user_choice=="3":
            print("Are you sure Exit the 🏦 program.")
            print("1) yes")
            print("2) No")
            y_n=input("Choice")
            if  y_n=="1":
                print("🏦 Exit the program.\n")
                break

            elif y_n=="2":
                print("Countinue the program")

            else: 
                print("invalid choice")

        else: 
            print("invalid choice")
       
main()

print("THANK YOU FOR USING OUR PROGRAM!  ", user_name)
print("        See you next time! ")
print("==============================\n")


print("THANK YOU FOR USING OUR PROGRAM!")    
