from tkinter import*

def check_strength():
    p = entry.get()
    if len(p) < 6:
        result.config(text="Weak", fg="red")
    elif len(p) <= 10:
        result.config(text="Medium", fg="orange")
    else:
        result.config(text="Strong", fg="green")
        
root= Tk()
root.geometry("300x150")
root.title("Password Checker")

Label(root, text="Enter Password").pack()
entry= Entry(root, show="*")
entry.pack()

Button(root, text="Check", command=check_strength).pack()
result=Label(root, text="")
result.pack()

root.mainloop()