import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText

# Function to add the selected beverage to the list
def add_beverage():
    selected_beverage = cmb_beverage.get()
    selected_beverages.append((selected_beverage, temperature_var.get()))  # Store both beverage and temperature
    update_display()

# Clear ScrollText
def btnClear_clicked():
    selected_beverages.clear()
    text_beverages.delete('1.0', tk.END)

# Function to update the displayed beverages and total price
def update_display():
    text_beverages.delete('1.0', tk.END)

    total_price = 0

    # Display the selected temperature
    selected_temperature = temperature_var.get()
    text_beverages.insert(tk.END, f'Selected Temperature: {selected_temperature}\n\n')

    # Calculate the total price considering the count of each beverage
    for beverage, temperature in selected_beverages:
        price_per_beverage = beverage_prices.get(beverage, 0)

        # Check temperature preference
        if temperature == "Hot":
            price_per_beverage += hot_price
        elif temperature == "Cold":
            price_per_beverage += cold_price
        elif temperature == "Blend":
            price_per_beverage += blend_price

        total_price += price_per_beverage
        text_beverages.insert(tk.END, f'{beverage} ({temperature}) - Price: {price_per_beverage} THB\n')

    text_beverages.insert(tk.END, f'\nTotal Price: {total_price} THB\n')

def edit_detail() :
    price = 0
    # ตรวจสอบส่วนรายละเอียด
    strDetail = ""
    if cTube.get() == 1 :
        strDetail += "รับหลอด,"
    if cLid.get() == 1 :
        strDetail += "รับฝา"
    txtDetail.delete('1.0',"end")
    strDetail = strDetail +"\n"
    txtDetail.insert('1.0',strDetail)    

# Create the main application window
root = tk.Tk()
root.title("BlueSky")
root.geometry("400x400")

# Beverage options and their prices
beverage_prices = {
    'Coffee ราคา 30 บาท': 30,
    'Tea ราคา 20 บาท': 20,
    'Soda ราคา 25 บาท': 25,
    'Water ราคา 10 บาท': 10,
    'Juice ราคา 35 บาท': 35
}

# Prices for temperature preferences
hot_price = 5
cold_price = 0
blend_price = 10

# StringVar to hold the selected beverage and temperature
selected_beverages = []
temperature_var = tk.StringVar()

# Create the Combobox and set its values to the beverage options
cmb_beverage = ttk.Combobox(root, values=list(beverage_prices.keys()))
cmb_beverage.place(y=20, x=5)

# Button to add the selected beverage to the list
btn_add_beverage = ttk.Button(root, text="Add Beverage",command=add_beverage)
btn_add_beverage.place(y=60, x=5)

# สร้างปุ่มล้างรายการอาหาร
btnClear = ttk.Button(root,text="ล้างรายการ",command=btnClear_clicked)
btnClear.place(y=60,x=100)

# Temperature preferences
rb_hot = ttk.Radiobutton(root, text="Hot : 5 บาท", variable=temperature_var, value="Hot")
rb_hot.place(y=100, x=5)
rb_cold = ttk.Radiobutton(root, text="Cold : ฟรี", variable=temperature_var, value="Cold")
rb_cold.place(y=100, x=100)
rb_blend = ttk.Radiobutton(root, text="Blend : 10 บาท", variable=temperature_var, value="Blend")
rb_blend.place(y=100, x=195)

# ScrolledText for displaying the selected beverages and total price
text_beverages = ScrolledText(root, width=30, height=10)
text_beverages.place(y=180, x=5)

cTube = tk.IntVar()
chkTube = ttk.Checkbutton(root,text="หลอด",command=edit_detail,variable=cTube)
chkTube.place(y=140,x=5)

cLid = tk.IntVar()
chkLid = ttk.Checkbutton(root,text="ฝา",command=edit_detail,variable=cLid)
chkLid.place(y=140,x=100)

# ล้าง ScrolledText รายละเอียด
txtDetail = ScrolledText(root,width = 30,height = 5)
txtDetail.place(y=180,x=300)
tk.mainloop()

# Start the main event loop
root.mainloop()

