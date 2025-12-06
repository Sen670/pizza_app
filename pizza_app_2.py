from tkinter import *
from tkinter.ttk import Combobox
root = Tk()
root.geometry("450x450")
root.configure(bg="grey")

pizza = StringVar()
quantity = IntVar()


def calculate_order():
    user_pizza = dropdown1.get()
    user_quantity = int(dropdown2.get())
    
    if user_pizza == "Pepperoni":
        price = 4.5
    
    elif user_pizza == "Margherita":
        price = 3.5

    else:
        price = 4
    
    total_price = price * user_quantity
    label4.configure(text="You ordered " + str(user_quantity) + " " + user_pizza) 
    price_label.configure(text="the total price is... " + str(total_price))


label1 = Label(root,text="Welcome to pizza hut!",width=20)
label1.place(x=150,y=25)
label2 = Label(root,text="Select your favourite pizza")
label2.place(x=25,y=100)
label3 = Label(root,text="Enter quantity")
label3.place(x=25,y=150)

dropdown1 = Combobox(root,textvariable=pizza)
dropdown1["values"]=list(["Pepperoni","Margherita","Veggie"])
dropdown1.place(x=200,y=100)

dropdown2 = Combobox(root,textvariable=quantity)
dropdown2["values"]=list(range(1,8))
dropdown2.place(x=200,y=150)

button1 = Button(root,text="Order",width=15,command=calculate_order)
button1.place(x=150,y=225)

label4 = Label(root)
label4.place(x=150,y=275)

price_label = Label(root)
price_label.place(x=150,y=325)















root.mainloop()