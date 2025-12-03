import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText

# ฟังก์ชัน เพิ่มรายการอาหารที่เลือก
def add_beverage():
    selected_beverage = cmb_beverage.get()
    selected_beverages.append((selected_beverage,temperature_var.get()))  # Store both beverage and temperature
    update_display()

# ล้างตัว ScrollText เมื่อกดปุ่ม
def btnClear_clicked():
    selected_beverages.clear()
    text_beverages.delete('1.0', tk.END)

# Function to update the displayed beverages and total price
def update_display():
    text_beverages.delete('1.0', tk.END) # ถ้าไม่มีบรรณทัดนี้ตัว total_price จะแยกกัน

    total_price = 0

    # Display the selected temperature
    selected_temperature = temperature_var.get()
    text_beverages.insert(tk.END, f'Selected Temperature: {selected_temperature}\n\n')

    # Calculate the total price considering the count of each beverage
    for beverage, temperature in selected_beverages:
        price_per_beverage = beverage_prices.get(beverage, 0) # ถ้าไม่เลือกจะกำหนดค่าเป็นศูนย์

        # Check temperature preference
        if temperature == "Hot":
            price_per_beverage += hot_price # 5 บาท
        elif temperature == "Cold":
            price_per_beverage += cold_price # 0 บาท
        elif temperature == "Blend":
            price_per_beverage += blend_price # 10 บาท

        total_price += price_per_beverage
        text_beverages.insert(tk.END, f'{beverage} ({temperature}) - Price: {price_per_beverage} THB\n')

    text_beverages.insert(tk.END, f'\nTotal Price: {total_price} THB\n')

def edit_detail() :
    # ตรวจสอบส่วนรายละเอียด
    strDetail = ""
    if cTube.get() == 1 :
        strDetail += " รับหลอด "
    if cLid.get() == 1 :
        strDetail += " รับฝา "
    txtDetail.delete('1.0',"end")
    strDetail = strDetail +"\n"
    txtDetail.insert('1.0',strDetail)    

# สร้างหน้าต่าง tk พร้อม title ขึ้นมา
root = tk.Tk()
root.title("BlueSky")
root.geometry("500x500")

# สร้าง Dictionary เก็บราคาของ menu ต่างๆ
beverage_prices = {
    'Coffee ราคา 30 บาท': 30,
    'Tea ราคา 20 บาท': 20,
    'Soda ราคา 25 บาท': 25,
    'Water ราคา 10 บาท': 10,
    'Juice ราคา 35 บาท': 35,
    'Coke ราคา 40 บาท' : 40, 
}

# กำหนดราคาของ ชนิดเครื่องดื่ม 
hot_price = 5
cold_price = 0
blend_price = 10

# สร้าง list เพื่อเก็บรายการเครื่องดื่มที่เลือก และ กำหนดตัวแปรให้เป็น string
selected_beverages = []
temperature_var = tk.StringVar()

# สร้างตัว Combobox โดยเอา
cmb_beverage = ttk.Combobox(root, values=list(beverage_prices.keys()))
cmb_beverage.place(y=20, x=5)

# สร้างปุ่มเพื่อเพิ่มรายการเครื่องดื่มในรายการ 
btn_add_beverage = ttk.Button(root, text="Add Beverage",command=add_beverage)
btn_add_beverage.place(y=60, x=5)

# สร้างปุ่มล้างรายการเครื่องดื่มในรายการ 
btnClear = ttk.Button(root,text="ล้างรายการ",command=btnClear_clicked)
btnClear.place(y=60,x=150)

# สร้างปุ่มแบบตัวเลือกเพื่อเลือก ประเภทของเครื่องดื่มที่ต้องการพร้อมกับ กำหนดตำแหน่ง
rb_hot = ttk.Radiobutton(root, text="Hot : 5 บาท", variable=temperature_var, value="Hot")
rb_hot.place(y=100, x=5)
rb_cold = ttk.Radiobutton(root, text="Cold : ฟรี", variable=temperature_var, value="Cold")
rb_cold.place(y=100, x=100)
rb_blend = ttk.Radiobutton(root, text="Blend : 10 บาท", variable=temperature_var, value="Blend")
rb_blend.place(y=100, x=195)

# ScrolledText สำหรับแสดงรายการที่เราทำการกดเลือก
text_beverages = ScrolledText(root, width=30, height=10)
text_beverages.place(y=180, x=5)

# สร้าง Checkbutton สำหรับเลือกว่าจะเอา "หลอด" และ "ฝา"
cTube = tk.IntVar()
chkTube = ttk.Checkbutton(root,text="หลอด",command=edit_detail,variable=cTube)
chkTube.place(y=140,x=5)

cLid = tk.IntVar()
chkLid = ttk.Checkbutton(root,text="ฝา",command=edit_detail,variable=cLid)
chkLid.place(y=140,x=100)

# สร้าง ScrolledText เพื่อแสดงว่าเลือกรับหลอด หรือฝา ไหม
txtDetail = ScrolledText(root,width = 25,height = 3)
txtDetail.place(y=180,x=250)

tk.mainloop()