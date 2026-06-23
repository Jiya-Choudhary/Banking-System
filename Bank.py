# Banking System
class InsufficientBalanceError(Exception):
    pass

acc = {
    1 : {"Name": "Diana", "Acc_No": 222444555, "Balance": 2000000},
    2 : {"Name": "Kethely", "Acc_No": 78787878, "Balance": 3400000},
    3 : {"Name": "Eliza", "Acc_No": 17892342, "Balance": 5900044}
}

acc_num_list = [acc[key]["Acc_No"] for key in acc]

def log_transaction(acc_no, message):
    filename = f"account_{acc_no}_log.txt"
    with open(filename, "a") as file:
        file.write(message + "\n")

def Deposit():
    acc_no = int(input("Enter Your Account No: "))
    if acc_no in acc_num_list:
        n = int(input("Enter amount to deposit: "))
        for key in acc:
            if acc[key]["Acc_No"] == acc_no:
                acc[key]["Balance"] += n
                print(f"Deposited successfully! Updated Balance: {acc[key]['Balance']}")
                log_transaction(acc_no, f"Deposited: {n}")
                break
    else:
        print("Account number not found!")

def Withdraw():
    acc_no = int(input("Enter Your Account No: "))
    if acc_no in acc_num_list:
        n = int(input("Enter amount to withdraw: "))
        
        for key in acc:
            if acc[key]["Acc_No"] == acc_no:
                try:
                    if acc[key]["Balance"] < n:
                        raise InsufficientBalanceError(f"Insufficient balance! Current balance: {acc[key]['Balance']}")
                    
                    acc[key]["Balance"] -= n
                    print(f"Withdrew successfully! Updated Balance: {acc[key]['Balance']}")
                    log_transaction(acc_no, f"Withdrew: {n}")
                    
                except InsufficientBalanceError as error:
                    print(error)
                break
    else:
        print("Account number not found!")

def BalanceInquiry():
    acc_no = int(input("Enter Your Account No: "))
    if acc_no in acc_num_list:
        for key in acc:
            if acc[key]["Acc_No"] == acc_no:
                print(f"Account Holder: {acc[key]['Name']}")
                print(f"Current Balance: {acc[key]['Balance']}")
                break
    else:
        print("Account number not found!")
print("Account Numbers Loaded:", acc_num_list)
while True:
 a = input("Select task-[Deposit , Withdraw , Balance Inquiry , Exit]:")
 if a == "Deposit":
    Deposit()
 elif a == "Withdraw":
    Withdraw()
 elif a == "Balance Inquiry":
    BalanceInquiry()
 elif a == "Exit":
     print("System Closed...")
     break
 else:
    print("Enter Valid Option!")


