from tkinter import*
expenses=[]
def add_expense():
    item=item_entry.get()
    amount=amount_entry.get()
    if item!="" and amount!="":
        expenses.append((item,float(amount)))#stores both the values in the form of a tuple in expenses list.
        expense_list.insert(END,f"{item} - Rs {amount}")#Displays expense in the listbox.
        total=sum(exp[1] for exp in expenses)#exp[1]=amount as name,amount are stored in a tuple,(item,amt),exp[1]=amount.
        total_label.configure(text=f'Total Expenses:Rs {total}')#Updates the label with total expense.
        item_entry.delete(0,END)#Removes the text after adding the expense.
        amount_entry.delete(0,END)#Removes the amount after adding.
root=Tk()
root.title('Expense Tracker')
root.geometry('400x400')
Label(root,text='Expense Tracker',font=('Arial',16,'bold')).pack(pady=10)
Label(root,text='Item Name').pack()
item_entry=Entry(root,width=30)
item_entry.pack()
Label(root,text='Amount').pack()
amount_entry=Entry(root,width=30)
amount_entry.pack()
Button(root,text='Add Expense',command=add_expense).pack(pady=10)
expense_list=Listbox(root,width=40,height=10)
expense_list.pack()
total_label=Label(root,text='Total Expense:Rs 0',font=('Arial',12,'bold'))
total_label.pack(pady=10)
root.mainloop()