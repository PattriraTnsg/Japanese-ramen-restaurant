from tkinter import *
import tkinter as tk
import tkinter.font as tkFont
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
from tkinter import messagebox
from PIL import Image, ImageTk

root = tk.Tk()
root.title("menu")
root.geometry("900x700")
root.resizable(width=False, height=False)
root.iconbitmap('logo1.ico')

windown = ttk.Notebook(root)

tab1 = Frame(windown)  # แท็บ 1
menu_rice = Frame(windown)  # แท็บ 2
menu_ramen = Frame(windown)
menu_sidedish = Frame(windown) 
menu_appetizer = Frame(windown)
menu_dessert = Frame(windown)
menu_drink = Frame(windown)
Quiz = Frame(windown)  # Quiz


windown.add(tab1, text="สั่งอาหาร")
windown.add(menu_rice, text="เมนูข้าว")
windown.add(menu_ramen, text="เมนูราเมน")
windown.add(menu_sidedish, text="เมนูเครื่องเคียง")
windown.add(menu_appetizer, text="เมนูอาหารททานเล่น")
windown.add(menu_dessert, text="เมนูของหวาน")
windown.add(menu_drink, text="เมนูเครื่องดื่ม")
windown.add(Quiz, text="Quiz game")

windown.pack(expand=True, fill="both")

# ตัวหนังสือร้านช่องอักษร
Label_text = tk.Label(tab1, bg="#884A39", font=tkFont.Font(
    family='Times', size=30), fg="white", justify="center", text="ラーメン屋", relief="flat")
Label_text.place(x=0, y=0, relwidth=1, relheight=0.086)

# list menu
menu_lists = {
    "เมนูข้าว": [
        ("ข้าวหน้าปลาไหล", 168),
        ("ข้าวหน้าหมูชาชู", 98),
        ("ข้าวหน้าแกงกะหรี่หมูชาชู", 98),
        ("ข้าวหน้าแกงกะหรี่ไก่", 90),
        ("ข้าวหน้าแกงกะหรี่เนื้อ", 99)
    ],
    "เมนูราเมง": [
        ("ทงคตสึราเมน", 98),
        ("ทันทันราเมน", 98),
        ("มิโซะราเมน", 98),
        ("ต้นยำราเมน", 98),
        ("โชยุราเมน", 98),
        ("เกียวไคเคราเมน", 158),
        ("ซารุราเมน", 68)
    ],
    "เครื่องเคียง": [
        ("หมูชาชู 2 ชิ้น", 38),
        ("ช้าวสวยญี่ปุ่น", 18),
        ("อาจิทามะ (ไข่)", 24),
        ("หมูสับทันทัน", 38),
        ("เมนมะ (หน่อไม้)", 18),
        ("ต้นหอม", 18),
        ("เห็ดหูหนู", 18),
        ("วาซาบิ", 18)
    ],
    "อาหารทานเล่น": [
        ("กุ้งเทมปุระ 3 ชิ้น", 78),
        ("เกี๊ยวซ่าย่าง 4 ชิ้น", 48),
        ("เกี๊ยวซ่าเมนไทโกะชีส", 78),
        ("เฟรนฟราย", 48),
        ("ไก่คาราเกะ", 58),
        ("ทาโกะยากิ 4 ลูก", 78),
        ("ทาโกะวาซาบิ", 58),
        ("ยำแมงกระพรุน", 58),
        ("ยำสาหร่ายญี่ปุ่น", 38)
    ],
    "ของหวาน": [
        ("วาราบิโมจิ ชาเขียวมัทฉะ", 48),
        ("ไดฟูกุ 4 ลูก", 60),
        ("โยคัง", 48),
        ("ดังโงะ", 38),
        ("พุดดิ้งไข่", 38)
    ],
    "เครื่องดื่มรีฟิล": [
        ("รีฟิล", 49),
        ("ชาเขียว", 0),
        ("น้ำแร่", 0),
        ("โค้ก", 0),
        ("เป๊ปซี่", 0),
    ],
    "เครื่องดื่มไม่รีฟิล" : [
        ("น้ำเปล่า(น้ำแข็ง)", 25),
        ("ลิ้นจี่โซดา", 55),
        ("มะนาวโซดา", 59),
        ("เก๊กฮวย", 55),
        ("ชาเขียวนม", 89),
        ("ชานม", 69),
        ("แตงโมปั่น", 79),
        ("สตรอเบอรี่ปั่น",79)
    ]
    
}

#เมนูน้ำ
def refill():
    btn_refill = tk.Button(tab1, text="รีฟิล", anchor="center", bg="#E2C799", cursor="watch", font=tkFont.Font(
    family='Times', size=12), fg="#000000", justify="center",command=lambda: show_menu("เครื่องดื่มรีฟิล"))
    btn_refill.place(x=5, y=540, width=80, height=30)
    
    btn_nonrefill = tk.Button(tab1, text="ไม่รีฟิล", anchor="center", bg="#E2C799", cursor="watch", font=tkFont.Font(
    family='Times', size=12), fg="#000000", justify="center")
    btn_nonrefill.config(command=lambda: btn_refill.destroy() or show_menu("เครื่องดื่มไม่รีฟิล"))
    btn_nonrefill.place(x=90, y=540, width=80, height=30)
    

    
# เมนูรายการอาหาร
menu_listbox = tk.Listbox(tab1, borderwidth="1px", font=tkFont.Font(
    family='Calibri', size=16), fg="#333333", justify="center")
# ช่องแสดงเมนูที่เลือก
Order = tk.Listbox(tab1, borderwidth="1px", font=tkFont.Font(
    family='Calibri', size=16), fg="#333333", justify="center")
Order.place(x=200, y=350, width=500, height=250)

# แสดงรายการอาหาร

def show_menu(menu_category):
    menu_listbox.delete(0, tk.END)
    for item in menu_lists.get(menu_category, []):
        menu_listbox.insert(tk.END, f"{item[0]} - {item[1]} บาท")
    menu_listbox.place(x=200, y=90, width=500, height=250)
    
# บันทึกเมนู
def btnFood_clicked_add():
    selected_menu = menu_listbox.curselection()
    if selected_menu:
        selected_food = menu_listbox.get(selected_menu[0])
        Order.insert(tk.END, selected_food)

btnFood = tk.Button(tab1, text="บันทึกรายการ", anchor="center", bg="#FFC95F", cursor="watch", font=tkFont.Font(
    family='Times', size=14), fg="#000000", justify="center", command=btnFood_clicked_add)
btnFood.place(x=740, y=90, width=150, height=90)

# ลบเมนู
def btnFood_clicked_Delete():
    selected_menu = Order.curselection()
    for index in selected_menu:
        Order.delete(index)

btnFood = tk.Button(tab1, text="ลบรายการ", anchor="center", bg="#E25E3E", cursor="watch", font=tkFont.Font(
    family='Times', size=14), fg="#000000", justify="center", command=btnFood_clicked_Delete)
btnFood.place(x=740, y=190, width=150, height=90)

#ปุ่มล้างรายการอาหาร
def clear_order():
    Order.delete(0, tk.END)

btnClearOrder = tk.Button(tab1, text="ล้างเมนูทั้งหมด", anchor="center", bg="#ff3333", cursor="watch", font=tkFont.Font(
    family='Times', size=15), fg="#000000", justify="center", command=clear_order)
btnClearOrder.place(x=740, y=290, width=150, height=90)

#แสดงqr code
def show_qr ():

    payment_qr = tk.Toplevel(tab1)
    payment_qr.title("Payment qr")

    # ตั้งค่าขนาดจอ
    # screen_width = payment_qr.winfo_screenwidth()
    # screen_height = payment_qr.winfo_screenheight()
    payment_qr.geometry("900x700")
    payment_qr.resizable(width=False, height=False)

    image = Image.open("qr payment.jpg")
    photo = ImageTk.PhotoImage(image)

    label_width=500
    label_height=500

    # Resize รูปภาพให้เท่ากับขนาดของ Label
    resized_image = image.resize((label_width, label_height))
    photo = ImageTk.PhotoImage(resized_image)

    tk.Label(payment_qr,image=photo,width=label_width, height=label_height).pack()

    payment_qr_button = tk.Button(payment_qr, text="เสร็จสิ้น", anchor="center", bg="#004225", cursor="watch", font=tkFont.Font(
        family='Times', size=45), fg="white", justify="center")
    payment_qr_button.config(command=lambda: payment_qr.destroy() and show_payment_window.destroy())
    payment_qr_button.place(x=300, y=550, width=250, height=90)

    payment_qr.focus_set()
    payment_qr.grab_set()
    payment_qr.wait_window(payment_qr)

#รวมราคา
def calculate_total_price():
    total_price = sum(int(item.split(" ")[-2]) for item in Order.get(0, tk.END))
    return total_price

#ปุ่มจ่ายเงิน
def show_payment_window():
    total_price = calculate_total_price()

    payment_window = tk.Toplevel(tab1)
    payment_window.title("Payment")

    # ตั้งค่าขนาดจอ
    # screen_width = payment_window.winfo_screenwidth()
    # screen_height = payment_window.winfo_screenheight()
    payment_window.geometry("900x700")
    payment_window.resizable(width=False, height=False)
    
    tk.Label(payment_window, text=f"Total Price: {total_price} บาท", font=tkFont.Font(
        family='Times', size=48)).pack(padx=20, pady=10)
    #ปุ่มชำระเงิน
    payment_button1 = tk.Button(payment_window, text="ชำระเงิน", anchor="center", bg="#004225", cursor="watch", font=tkFont.Font(
        family='Times', size=48), fg="white", justify="center")
    payment_button1.config(command=lambda: payment_window.destroy())
    payment_button1.pack(padx=20, pady=10)

    #ปุ่มแสกนจ่าย
    payment_button2 = tk.Button(payment_window, text="QR CODE", anchor="center", bg="#004225", cursor="watch", font=tkFont.Font(
        family='Times', size=48), fg="white", justify="center")
    payment_button2.config(command=lambda: payment_window.destroy() or show_qr())
    payment_button2.pack(padx=20, pady=10)

    payment_window.focus_set()
    payment_window.grab_set()
    payment_window.wait_window(payment_window)

#ปุ่มชำระเงินหลัก
btnPayment = tk.Button(tab1, text="ชำระเงิน", anchor="center", bg="#004225", cursor="watch", font=tkFont.Font(
    family='Times', size=18), fg="white", justify="center", command=show_payment_window)
btnPayment.place(x=740, y=390, width=150, height=90)


# ปุ่มเมนูต่างๆ

Button_เมนูข้าว = tk.Button(tab1,  text="เมนูข้าว", anchor="center", bg="#C38154", cursor="watch", font=tkFont.Font(
    family='Times', size=16), fg="white", justify="center", command=lambda: show_menu("เมนูข้าว"))
Button_เมนูข้าว.place(x=5, y=120, width=150, height=60)

Button_เมนูราเมง = tk.Button(tab1, text="เมนูราเมง", anchor="center", bg="#C38154", cursor="watch", font=tkFont.Font(
    family='Times', size=16), fg="white", justify="center", command=lambda: show_menu("เมนูราเมง"))
Button_เมนูราเมง.place(x=5, y=190, width=150, height=60)

Button_เครื่องเคียง = tk.Button(tab1, text="เครื่องเคียง", anchor="center", bg="#C38154", cursor="watch", font=tkFont.Font(
    family='Times', size=16), fg="white", justify="center", command=lambda: show_menu("เครื่องเคียง"))
Button_เครื่องเคียง.place(x=5, y=260, width=150, height=60)

Button_อาหารทานเล่น = tk.Button(tab1, text="อาหารทานเล่น", anchor="center", bg="#C38154", cursor="watch", font=tkFont.Font(
    family='Times', size=16), fg="white", justify="center", command=lambda: show_menu("อาหารทานเล่น"))
Button_อาหารทานเล่น.place(x=5, y=330, width=150, height=60)

Button_ของหวาน = tk.Button(tab1, text="ของหวาน", anchor="center", bg="#C38154", cursor="watch", font=tkFont.Font(
    family='Times', size=16), fg="white", justify="center", command=lambda: show_menu("ของหวาน"))
Button_ของหวาน.place(x=5, y=400, width=150, height=60)

Button_เครื่องดื่ม = tk.Button(tab1, text="เครื่องดื่ม", anchor="center", bg="#C38154", cursor="watch", font=tkFont.Font(
    family='Times', size=16), fg="white", justify="center", command=lambda: refill())
Button_เครื่องดื่ม.place(x=5, y=470, width=150, height=60)

# เมนูรูปภาพ
# Menu rice
ttk.Label(menu_rice,text="เมนูข้าว", font=tkFont.Font(
        family='Times', size= 36), justify="center").pack(padx=20, pady=10)
img_unagi = tk.PhotoImage(file='picture/rice/unagi.png')
ttk.Label(menu_rice,image=img_unagi).place(x=50,y=100)
img_chashurice = tk.PhotoImage(file='picture/rice/chashurice.png')
ttk.Label(menu_rice,image=img_chashurice).place(x=350,y=100)
img_chashucur = tk.PhotoImage(file='picture/rice/chashucur.png')
ttk.Label(menu_rice,image=img_chashucur).place(x=650,y=100)
img_chickcur = tk.PhotoImage(file='picture/rice/chickcur.png')
ttk.Label(menu_rice,image=img_chickcur).place(x=200,y=350)
img_meatcurry = tk.PhotoImage(file='picture/rice/meatcurry.png')
ttk.Label(menu_rice,image=img_meatcurry).place(x=500,y=350)

# Menu ramen
ttk.Label(menu_ramen,text="เมนูราเมน", font=tkFont.Font(
        family='Times', size= 36), justify="center").pack(padx=20, pady=10)
img_tonkontsu = tk.PhotoImage(file='picture/ramen/tonkontsu.png')
ttk.Label(menu_ramen,image=img_tonkontsu).place(x=60,y=100)
img_choyu = tk.PhotoImage(file='picture/ramen/choyu.png')
ttk.Label(menu_ramen,image=img_choyu).place(x=260,y=100)
img_miso = tk.PhotoImage(file='picture/ramen/miso.png')
ttk.Label(menu_ramen,image=img_miso).place(x=460,y=100)
img_qyokai = tk.PhotoImage(file='picture/ramen/qyokai.png')
ttk.Label(menu_ramen,image=img_qyokai).place(x=660,y=100)
img_tantan = tk.PhotoImage(file='picture/ramen/tantan.png')
ttk.Label(menu_ramen,image=img_tantan).place(x=130,y=350)
img_yumyum = tk.PhotoImage(file='picture/ramen/yumyum.png')
ttk.Label(menu_ramen,image=img_yumyum).place(x=330,y=350)
img_Zaru = tk.PhotoImage(file='picture/ramen/Zaru.png')
ttk.Label(menu_ramen,image=img_Zaru).place(x=530,y=350)

# Menu sidedish
ttk.Label(menu_sidedish,text="เมนูราเมน", font=tkFont.Font(
        family='Times', size= 36), justify="center").pack(padx=20, pady=10)
img_chashu = tk.PhotoImage(file='picture/sidedish/chashu.png')
ttk.Label(menu_sidedish,image=img_chashu).place(x=60,y=100)
img_jprice = tk.PhotoImage(file='picture/sidedish/jprice.png')
ttk.Label(menu_sidedish,image=img_jprice).place(x=260,y=100)
img_ajitama = tk.PhotoImage(file='picture/sidedish/ajitama.png')
ttk.Label(menu_sidedish,image=img_ajitama).place(x=460,y=100)
img_menma = tk.PhotoImage(file='picture/sidedish/menma.png')
ttk.Label(menu_sidedish,image=img_menma).place(x=660,y=100)
img_hurrypork = tk.PhotoImage(file='picture/sidedish/hurrypork.png')
ttk.Label(menu_sidedish,image=img_hurrypork).place(x=60,y=350)
img_tonhom = tk.PhotoImage(file='picture/sidedish/tonhom.png')
ttk.Label(menu_sidedish,image=img_tonhom).place(x=260,y=350)
img_mushroom = tk.PhotoImage(file='picture/sidedish/mushroom.png')
ttk.Label(menu_sidedish,image=img_mushroom).place(x=460,y=350)
img_wasabi = tk.PhotoImage(file='picture/sidedish/wasabi.png')
ttk.Label(menu_sidedish,image=img_wasabi).place(x=660,y=350)

# Menu appetizer
ttk.Label(menu_appetizer,text="เมนูอาหารทานเล่น", font=tkFont.Font(
        family='Times', size= 36), justify="center").pack(padx=20, pady=10)
img_tempura = tk.PhotoImage(file='picture/appetizer/tempura.png')
ttk.Label(menu_appetizer,image=img_tempura).place(x=150,y=80)
img_qyoza = tk.PhotoImage(file='picture/appetizer/qyoza.png')
ttk.Label(menu_appetizer,image=img_qyoza).place(x=350,y=80)
img_mentaiza = tk.PhotoImage(file='picture/appetizer/mentaiza.png')
ttk.Label(menu_appetizer,image=img_mentaiza).place(x=550,y=80)
img_franch = tk.PhotoImage(file='picture/appetizer/franch.png')
ttk.Label(menu_appetizer,image=img_franch).place(x=150,y=260)
img_tako = tk.PhotoImage(file='picture/appetizer/tako.png')
ttk.Label(menu_appetizer,image=img_tako).place(x=350,y=260)
img_takowasa = tk.PhotoImage(file='picture/appetizer/takowasa.png')
ttk.Label(menu_appetizer,image=img_takowasa).place(x=550,y=260)
img_karake = tk.PhotoImage(file='picture/appetizer/karake.png')
ttk.Label(menu_appetizer,image=img_karake).place(x=150,y=440)
img_yumjelly = tk.PhotoImage(file='picture/appetizer/yumjelly.png')
ttk.Label(menu_appetizer,image=img_yumjelly).place(x=350,y=440)
img_yumnori = tk.PhotoImage(file='picture/appetizer/yumnori.png')
ttk.Label(menu_appetizer,image=img_yumnori).place(x=550,y=440)

# Menu dessert
ttk.Label(menu_dessert,text="เมนูของหวาน", font=tkFont.Font(
        family='Times', size= 36), justify="center").pack(padx=20, pady=10)
img_warabi = tk.PhotoImage(file='picture/dessert/warabi.png')
ttk.Label(menu_dessert,image=img_warabi).place(x=50,y=100)
img_pudding = tk.PhotoImage(file='picture/dessert/pudding.png')
ttk.Label(menu_dessert,image=img_pudding).place(x=350,y=100)
img_dango = tk.PhotoImage(file='picture/dessert/dango.png')
ttk.Label(menu_dessert,image=img_dango).place(x=650,y=100)
img_difuku = tk.PhotoImage(file='picture/dessert/difuku.png')
ttk.Label(menu_dessert,image=img_difuku).place(x=200,y=350)
img_yokang = tk.PhotoImage(file='picture/dessert/yokang.png')
ttk.Label(menu_dessert,image=img_yokang).place(x=500,y=350)

# Menu Drink
ttk.Label(menu_drink,text="เมนูเครื่องดื่ม", font=tkFont.Font(
        family='Times', size= 36), justify="center").pack(padx=20, pady=5)
ttk.Label(menu_drink,text="เมนูเครื่องดื่มรีฟิล", font=tkFont.Font(
        family='Times', size= 18), justify="center").place(x=10,y=60)
img_minere = tk.PhotoImage(file='picture/drink/minere.png')
ttk.Label(menu_drink,image=img_minere).place(x=50,y=90)
img_greentea = tk.PhotoImage(file='picture/drink/greentea.png')
ttk.Label(menu_drink,image=img_greentea).place(x=250,y=90)
img_coke = tk.PhotoImage(file='picture/drink/coke.png')
ttk.Label(menu_drink,image=img_coke).place(x=450,y=90)
img_pepsi = tk.PhotoImage(file='picture/drink/pepsi.png')
ttk.Label(menu_drink,image=img_pepsi).place(x=650,y=90)

ttk.Label(menu_drink,text="เมนูเครื่องดื่มอื่นๆ", font=tkFont.Font(
        family='Times', size= 18), justify="center").place(x=10,y=290)
img_chanom = tk.PhotoImage(file='picture/drink/chanom.png')
ttk.Label(menu_drink,image=img_chanom).place(x=50,y=320)
img_greenmilk = tk.PhotoImage(file='picture/drink/greenmilk.png')
ttk.Label(menu_drink,image=img_greenmilk).place(x=250,y=320)
img_lime = tk.PhotoImage(file='picture/drink/lime.png')
ttk.Label(menu_drink,image=img_lime).place(x=450,y=320)
img_linji = tk.PhotoImage(file='picture/drink/linji.png')
ttk.Label(menu_drink,image=img_linji).place(x=650,y=320)
img_sweetkek = tk.PhotoImage(file='picture/drink/sweetkek.png')
ttk.Label(menu_drink,image=img_sweetkek).place(x=150,y=490)
img_strawberry = tk.PhotoImage(file='picture/drink/strawberry.png')
ttk.Label(menu_drink,image=img_strawberry).place(x=350,y=490)
img_tangmo = tk.PhotoImage(file='picture/drink/tangmo.png')
ttk.Label(menu_drink,image=img_tangmo).place(x=550,y=490)

# Quiz game

quiz = [  
    {  
        "question":"ข้าวหน้าปลาไหลในภาษาญี่ปุ่นมีชื่อว่า? ",
        "choices": ["unagi don(うな丼)","chashu don(チャーシュー丼)","ebi tempura(海老天ぷら)","Tonkotsu Ramen(豚骨ラーメン)"],
        "answer" : "unagi don(うな丼)"
    },
    {   "question":"Hoshi(星) มีความหมายว่าอย่างไร?",
        "choices":["หิมะ","พระจันทร์","ดวงดาว","สายลม"],
        "answer" : "ดวงดาว"
    }, 
    {   "question":"ที่ร้านของเรามีเมนูขนมหวานให้เลือกทานทั้งหมดกี่เมนู?",
        "choices":["3 เมนู","4 เมนู","5 เมนู","6 เมนู"],
        "answer" : "5 เมนู"
    },
    {   "question":"ข้อใดคือสมญานามของประเทศญี่ปุ่น?",
        "choices":["ดินแดนแห่งเมืองยิ้ม","ดินแดนแห่งพระอาทิตย์อุทัย","ดินแดนแห่งโคนม","ดินแดนแห่งดอกทิวลิป"],
        "answer" : "ดินแดนแห่งพระอาทิตย์อุทัย"
    },      
     {  "question":"ข้อใดคือชื่อของประธานาธิบดีคนปัจจุบันของประเทศญี่ปุ่น?",
        "choices":["ชินโซ อาเบะ","ฟูมิโอะ คิชิดะ","อิโต ฮิโรบูมิ","ฟุคุซาวะ ยูคิจิ"],
        "answer" : "ฟูมิโอะ คิชิดะ"
    },      
]

# แสดง คำถามและตัวเลือก

current_question = 0

def show_question():
    # รับคำถาม
    question = quiz[current_question]
    qs_label.config(text=question["question"])
    
    # สร้างปุ่มตัวเลือก
    choices= question["choices"]
    for i in range(4):
        choice_btn[i].config(text=choices[i],state="normal")
        
    # ล็อคปุ่ม next ถ้ายังไม่ได้เลือกคำตอบ
    feedback_label.config(text="")
    next_btn.config(state="disabled")
 

# เลือกตัวเลือกใดอยู่
def check_ans(choice):
    question = quiz[current_question]
    select_choice = choice_btn[choice].cget("text")
    
    # ถ้าคำตอบถูก
    if  select_choice == question["answer"]:
        # นับคะแนน
        global score
        score += 1
        score_label.config(text="Score: {}/{}".format(score, len(quiz)))
        feedback_label.config(text="Correct!", foreground="chartreuse")
    else:
        feedback_label.config(text="Incorrect!", foreground="firebrick")
    
    # ล็อคปุ่มตัวเลือก เปิดปุ่ม next
    for btn in choice_btn:
        btn.config(state="disabled")
    next_btn.config(state="normal")
         
# คำถามถัดไป
def next_question():
    
    global current_question
    current_question += 1
    
    if current_question < len(quiz):
        show_question()
    else:
        messagebox.showinfo("Quiz Complete","Quiz Complete! Final score : {}/{}".format(score,len(quiz)))
        if score == 5 :
            messagebox.showinfo("Reward","ยินดีด้วย คุณได้รับรางวัล\n"+"Gift Vocher 300 บาท 1 ใบ ")    
        elif score != 5 :
            messagebox.showinfo("failed","เสียใจด้วย คุณไม่ได้รับรางวัล")
        else :
            print()
        root.destroy()
        
# question label
qs_label = ttk.Label(Quiz,anchor="center",wraplength=500,padding=10)
qs_label.pack(pady=10)

# choice buttons
choice_btn = []
for i in range(4):
    btn = ttk.Button(Quiz,command=lambda i=i: check_ans(i))
    btn.pack(pady=5)
    choice_btn.append(btn)
    
# feedback label
feedback_label = ttk.Label(Quiz,anchor="center",padding=10)
feedback_label.pack(pady=10)

# score label
score = 0
score_label = ttk.Label(Quiz,text="Score : 0/{}".format(len(quiz)),anchor="center",padding=10)
score_label.pack(pady=10)

# next button
next_btn = ttk.Button(Quiz,text="Next",command=next_question,state="disabled")
next_btn.pack(pady=10)





show_question()



root.mainloop()