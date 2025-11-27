from tkinter import *
from tkinter import messagebox

# =============== DATA ===============
correct_pin = "4567"
balance = 200000

# =============== MAIN WINDOW ===============
win = Tk()
win.title("HBL BANKING SYSTEM")
win.geometry("700x650")
win.config(bg="#841515")
win.resizable(True, True)

# =============== DISPLAY ===============
display = Text(win, height=8, font=("Courier", 26, "bold"), bg="black", fg="yellow", bd=10, relief="solid")
display.pack(padx=20, pady=20, fill=X)
display.insert(END, "\n   WELCOME TO HBL BANK\n\n     PLEASE ENTER PIN\n\n       PIN=4567")
display.config(state=DISABLED)

# =============== PIN ENTRY ===============
pin = StringVar()

def append_digit(digit):
    pin.set(pin.get() + digit)

def clear_pin():
    pin.set("")

def check_pin():
    if pin.get() == correct_pin:
        main_menu()
    elif pin.get() != "":
        messagebox.showerror("Error", "Wrong PIN!")
        clear_pin()

# =============== SHOW MESSAGE FUNCTION ===============
def show_message(msg):
    display.config(state=NORMAL)
    display.delete(1.0, END)
    display.insert(END, msg)
    display.config(state=NORMAL)

# =============== KEYPAD FRAME ===============
keypad_frame = Frame(win, bg="#b3b5b4", bd=10, relief=RAISED)
keypad_frame.pack(pady=10)

# =============== INITIAL KEYPAD (PIN ENTRY) ===============
def create_pin_keypad():
    for widget in keypad_frame.winfo_children():
        widget.destroy()

    buttons = [
        '1', '2', '3', '4', '5',
        '6', '7', '8', '9', '0',
        'CLEAR', 'CANCEL', 'OK', 'CORRECTION', 'ENTER'
    ]

    row = 0
    col = 0
    for btn_text in buttons:
        if btn_text == "CLEAR":
            cmd = clear_pin
            color = "#ff4444"
        elif btn_text == "ENTER":
            cmd = check_pin
            color = "#006600"
        elif btn_text in ["CANCEL", "CORRECTION"]:
            cmd = lambda: None
            color = "#aa0000"
        elif btn_text == "OK":
            cmd = check_pin
            color = "#00aa00"
        else:
            cmd = lambda x=btn_text: append_digit(x)
            color = "#333366"

        btn = Button(keypad_frame, text=btn_text, font=("Arial", 26, "bold"),
                     width=6, height=1, bg=color, fg="orange",
                     activebackground="#00ff00", activeforeground="black",
                     command=cmd)
        btn.grid(row=row, column=col, padx=5, pady=5)
        col += 1
        if col > 4:
            col = 0
            row += 1

create_pin_keypad()

# =============== MAIN MENU ===============
def main_menu():
    show_message("\n       MAIN MENU\n\n"
                 "  1 → CHECK BALANCE\n"
                 "  2 → CASH WITHDRAW\n"
                 "  3 → CASH DEPOSIT\n"
                 "  4 → EXIT\n\n"
                 "   Enter Choice → ")
    create_menu_keypad()

def create_menu_keypad():
    for widget in keypad_frame.winfo_children():
        widget.destroy()

    nums = ['1','2','3','4','5','6','7','8','9','0','BACK','←']
    r = c = 0
    for txt in nums:
        if txt == "BACK":
            cmd = main_menu
            color = 'pink'
        elif txt == "←":
            cmd = lambda: show_message("   Session Ended\n\n   Take Card")
            color = "orange"
        else:
            cmd = lambda x=txt: process_menu_choice(x)
            color = "#006633"

        Button(keypad_frame, text=txt, font=("Arial", 28, "bold"), width=4, height=1,
               bg=color, fg="white", command=cmd).grid(row=r, column=c, padx=8, pady=8)
        c += 1
        if c > 4:
            c = 0
            r += 1

# =============== MENU PROCESSING ===============
def process_menu_choice(choice):
    if choice == "1":
        show_message(f"\n   YOUR BALANCE\n\n     Rs. {balance:,}\n\n   Thank You!")
    elif choice == "2":
        withdraw_menu()
    elif choice == '3':
        deposit_menu()
    elif choice == "4":
        show_message("\n   THANK YOU FOR USING HBL\n\n   Take Your Card")
        win.after(20000, win.destroy)

# =============== WITHDRAW MENU ===============
def withdraw_menu():
    show_message("\n   WITHDRAW AMOUNT\n\n"
                 "   1 → 5,000\n"
                 "   2 → 10,000\n"
                 "   3 → 20,000\n"
                 "   4 → OTHER\n\n"
                 "   Choose → ")
    create_withdraw_keypad()

def create_withdraw_keypad():
    for widget in keypad_frame.winfo_children():
        widget.destroy()

    for i in range(1, 5):
        Button(keypad_frame, text=str(i), font=("Arial", 30, "bold"), width=8, height=2,
               bg="#006600", fg="white",
               command=lambda x=i: process_withdraw(x)).grid(row=0, column=i-1, padx=10, pady=10)

    Button(keypad_frame, text="BACK", bg="orange", fg="white", font=("Arial", 20),
           command=main_menu).grid(row=1, column=1, columnspan=2, pady=20)

def process_withdraw(opt):
    global balance
    amounts = {1: 5000, 2: 10000, 3: 20000}
    if opt in amounts:
        amt = amounts[opt]
        if balance >= amt:
            balance -= amt
            show_message(f"\n   PLEASE TAKE CASH\n\n"
                         f"   Rs. {amt:,} WITHDRAWN\n\n"
                         f"   Remaining: Rs. {balance:,}")
            win.after(20000, main_menu)
        else:
            show_message("   INSUFFICIENT BALANCE!")


# =============== DEPOSIT MENU ===============
def deposit_menu():
    show_message("\n   DEPOSIT AMOUNT OPTIONS\n\n"
                 "   1 → 5,000\n"
                 "   2 → 10,000\n"
                 "   3 → 20,000\n"
                 "   4 → 50,000\n\n"
                 "   Choose → ")
    create_deposit_keypad()

def create_deposit_keypad():
    for widget in keypad_frame.winfo_children():
        widget.destroy()

    for i in range(1, 5):
        Button(keypad_frame, text=str(i), font=("Arial", 30, "bold"), width=8, height=2,
               bg="#006600", fg="white",
               command=lambda x=i: process_cash_deposit(x)).grid(row=0, column=i-1, padx=10, pady=10)

    Button(keypad_frame, text="BACK", bg="orange", fg="white", font=("Arial", 20),
           command=main_menu).grid(row=1, column=1, columnspan=2, pady=20)

def process_cash_deposit(opt):
    global balance
    amounts = {1: 5000, 2: 10000, 3: 20000, 4: 50000}
    if opt in amounts:
        amt = amounts[opt]
        # if balance >= amt:
        balance += amt
        show_message(f"\n   AMOUNT\n\n"
                         f"   Rs. {amt:,} HAS BEEN DEPOSITED\n\n"
                         f"   NEW BALANCE: Rs. {balance:,}")
    "   Thank You!\n\n"


# =============== START ===============
win.mainloop()