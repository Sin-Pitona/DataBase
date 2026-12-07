import tkinter
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import Calendar
import sqlite3

root = Tk()

root.geometry("1400x1050")
root.title("Электронный журнал")

data_base_teen_Surname = sqlite3.connect("TeenSurname.db")
data_base_teen_Surname_assistant = data_base_teen_Surname.cursor()

data_base_teen_Name = sqlite3.connect("TeenName.db")
data_base_teen_Name_assistant = data_base_teen_Name.cursor()

data_base_teen_SureName1 = sqlite3.connect("TeenSureName1.db")
data_base_teen_SureName1_assistant = data_base_teen_SureName1.cursor()

data_base_teen_Date = sqlite3.connect("TeenDate.db")
data_base_teen_Date_assistant = data_base_teen_Date.cursor()

data_base_teen_Register = sqlite3.connect("TeenRegister.db")
data_base_teen_Register_assistant = data_base_teen_Register.cursor()

data_base_teen_School = sqlite3.connect("TeenSchool.db")
data_base_teen_School_assistant = data_base_teen_School.cursor()

data_base_teen_Class = sqlite3.connect("TeenClass.db")
data_base_teen_Class_assistant = data_base_teen_Class.cursor()

data_base_teen_CIRCLE = sqlite3.connect("TeenCircle.db")
data_base_teen_CIRCLE_assistant = data_base_teen_CIRCLE.cursor()

data_base_teen_CIRCLE_Prog = sqlite3.connect("TeenCircle_Prog.db")
data_base_teen_CIRCLE_Prog_assistant = data_base_teen_CIRCLE_Prog.cursor()

data_base_teen_CIRCLE_Rob = sqlite3.connect("TeenCircle_Rob.db")
data_base_teen_CIRCLE_Rob_assistant = data_base_teen_CIRCLE_Rob.cursor()

data_base_teen_CIRCLE_Project = sqlite3.connect("TeenCircle_Project.db")
data_base_teen_CIRCLE_Project_assistant = data_base_teen_CIRCLE_Project.cursor()

data_base_teen_CIRCLE_3D = sqlite3.connect("TeenCircle_3D.db")
data_base_teen_CIRCLE_3D_assistant = data_base_teen_CIRCLE_3D.cursor()

data_base_teen_GROUP_RD1 = sqlite3.connect("TeenGROUP_RD1.db")
data_base_teen_GROUP_RD1_assistant = data_base_teen_GROUP_RD1.cursor()

data_base_teen_GROUP_RD2 = sqlite3.connect("TeenGROUP_RD2.db")
data_base_teen_GROUP_RD2_assistant = data_base_teen_GROUP_RD2.cursor()

data_base_teen_GROUP_RD3 = sqlite3.connect("TeenGROUP_RD3.db")
data_base_teen_GROUP_RD3_assistant = data_base_teen_GROUP_RD3.cursor()

data_base_teen_GROUP_RD4 = sqlite3.connect("TeenGROUP_RD4.db")
data_base_teen_GROUP_RD4_assistant = data_base_teen_GROUP_RD4.cursor()

data_base_teen_SNILS = sqlite3.connect("TeenSNILS.db")
data_base_teen_SNILS_assistant = data_base_teen_SNILS.cursor()

data_base_Parents_Surname = sqlite3.connect("ParentsSurname.db")
data_base_Parents_Surname_assistant = data_base_Parents_Surname.cursor()

data_base_Parents_Name = sqlite3.connect("ParentsName.db")
data_base_Parents_Name_assistant = data_base_Parents_Name.cursor()

data_base_Parents_SureName1 = sqlite3.connect("ParentsSurename1.db")
data_base_Parents_SureName1_assistant = data_base_Parents_SureName1.cursor()

data_base_Parents_Number = sqlite3.connect("ParentsNumber.db")
data_base_Parents_Number_assistant = data_base_Parents_Number.cursor()

data_base_Attandanes = sqlite3.connect("TeenAttandanes.db")
data_base_Attandanes_assistant = data_base_Attandanes.cursor()

data_base_Attandanes_assistant.execute("CREATE TABLE IF NOT EXISTS TeenAttandanes(id INTEGER PRIMARY KEY,Attandanes TEXT NOT NULL)")

data_base_teen_Surname_assistant.execute("CREATE TABLE IF NOT EXISTS TeenSurname(id INTEGER PRIMARY KEY,Surname TEXT NOT NULL)")

data_base_teen_Name_assistant.execute("CREATE TABLE IF NOT EXISTS TeenName(id INTEGER PRIMARY KEY,Name TEXT NOT NULL)")

data_base_teen_SureName1_assistant.execute("CREATE TABLE IF NOT EXISTS TeenSureName1(id INTEGER PRIMARY KEY,SureName1 TEXT NOT NULL)")

data_base_teen_Date_assistant.execute("CREATE TABLE IF NOT EXISTS TeenDate(id INTEGER PRIMARY KEY,Date TEXT NOT NULL)")

data_base_teen_Register_assistant.execute("CREATE TABLE IF NOT EXISTS TeenRegister(id INTEGER PRIMARY KEY,Register TEXT NOT NULL)")

data_base_teen_School_assistant.execute("CREATE TABLE IF NOT EXISTS TeenSchool(id INTEGER PRIMARY KEY,School TEXT NOT NULL)")

data_base_teen_Class_assistant.execute("CREATE TABLE IF NOT EXISTS TeenClass(id INTEGER PRIMARY KEY,Class TEXT NOT NULL)")

data_base_teen_CIRCLE_assistant.execute("CREATE TABLE IF NOT EXISTS TeenCIRCLE(id INTEGER PRIMARY KEY,CIRCLE TEXT NOT NULL)")

data_base_teen_CIRCLE_Prog_assistant.execute("CREATE TABLE IF NOT EXISTS TeenCIRCLE_Prog(id INTEGER PRIMARY KEY,CIRCLE_Prog TEXT NOT NULL)")

data_base_teen_CIRCLE_Rob_assistant.execute("CREATE TABLE IF NOT EXISTS TeenCIRCLE_Rob(id INTEGER PRIMARY KEY,CIRCLE_Rob TEXT NOT NULL)")

data_base_teen_CIRCLE_Project_assistant.execute("CREATE TABLE IF NOT EXISTS TeenCIRCLE_Project(id INTEGER PRIMARY KEY,CIRCLE_Project TEXT NOT NULL)")

data_base_teen_CIRCLE_3D_assistant.execute("CREATE TABLE IF NOT EXISTS TeenCIRCLE_3D(id INTEGER PRIMARY KEY,CIRCLE_3D TEXT NOT NULL)")

data_base_teen_GROUP_RD1_assistant.execute("CREATE TABLE IF NOT EXISTS TeenGROUP_RD1(id INTEGER PRIMARY KEY,GROUP_RD1 TEXT NOT NULL)")

data_base_teen_GROUP_RD2_assistant.execute("CREATE TABLE IF NOT EXISTS TeenGROUP_RD2(id INTEGER PRIMARY KEY,GROUP_RD2 TEXT NOT NULL)")

data_base_teen_GROUP_RD3_assistant.execute("CREATE TABLE IF NOT EXISTS TeenGROUP_RD3(id INTEGER PRIMARY KEY,GROUP_RD3 TEXT NOT NULL)")

data_base_teen_GROUP_RD4_assistant.execute("CREATE TABLE IF NOT EXISTS TeenGROUP_RD4(id INTEGER PRIMARY KEY,GROUP_RD4 TEXT NOT NULL)")

data_base_teen_SNILS_assistant.execute("CREATE TABLE IF NOT EXISTS TeenSNILS(id INTEGER PRIMARY KEY,snils TEXT NOT NULL)")


data_base_Parents_Surname_assistant.execute("CREATE TABLE IF NOT EXISTS ParentsSurname(id INTEGER PRIMARY KEY,Surname TEXT NOT NULL)")

data_base_Parents_Name_assistant.execute("CREATE TABLE IF NOT EXISTS ParentsName(id INTEGER PRIMARY KEY,Name TEXT NOT NULL)")

data_base_Parents_SureName1_assistant.execute("CREATE TABLE IF NOT EXISTS ParentsSureName1(id INTEGER PRIMARY KEY,SureName1 TEXT NOT NULL)")

data_base_Parents_Number_assistant.execute("CREATE TABLE IF NOT EXISTS ParentsNumber(id INTEGER PRIMARY KEY,Date TEXT NOT NULL)")

Tablision_image = PhotoImage(file = "Final Tablition.png")

Attadanes_Input_get = StringVar()

Parents_Reg_SureName_get = StringVar()

Parents_Reg_name_get = StringVar()

Parents_Reg_SureName1_get = StringVar()

Parents_Reg_Number_get = StringVar()

Parents_Reg_root = 0

reg_parents_count = 0

reg_teenager_count = 0

teenagers_SureName_massive = []

teenagers_name_massive = []

teenagers_SureName1_massive = []

teenagers_date_massive = []

teenagers_Register_massive = []

teenagers_School_massive = []

teenagers_Class_massive = []

teenagers_Circle_massive = []

teenagers_SNILS_massive = []


teenagers_GROUP_RD1_massive = []

teenagers_GROUP_RD2_massive = []

teenagers_GROUP_RD3_massive = []

teenagers_GROUP_RD4_massive = []


teenagers_CIRCLE_Prog_massive = []

teenagers_CIRCLE_Rob_massive = []

teenagers_CIRCLE_Project_massive = []

teenagers_CIRCLE_3D_massive = []


Parents_SureName_massive = []

Parents_name_massive = []

Parents_SureName1_massive = []

Parents_Number_massive = []

remove_checker = StringVar()

redact_checker = StringVar()

Circle_massive_reg = ["Программирование","Робототехника","Проектирование","3D дизайн"]

GROUP_massive_reg = ["RD1","RD2","RD3","RD4"]

checker = StringVar()

Attandes_massive_SNILS = []
Attandes_massive_dates = []
Attandes_massive_printer = []
def adder():
    def parents_adder():


        def clear1():
            global reg_parents_count

            reg_parents_count = 0

            if Parents_Reg_SureName_get.get() == '' or Parents_Reg_SureName_get.get() == ' ' or Parents_Reg_SureName_get.get() == 'Фамилия':
                reg_parents_count += 1

            elif Parents_Reg_name_get.get() == '' or Parents_Reg_name_get.get() == ' ' or Parents_Reg_name_get.get() == 'Имя':
                reg_parents_count += 1

            elif Parents_Reg_SureName1_get.get() == '' or Parents_Reg_SureName1_get.get() == ' ' or Parents_Reg_SureName1_get.get() == 'Отчество':
                reg_parents_count += 1

            elif Parents_Reg_Number_get.get() == '' or Parents_Reg_Number_get.get() == ' ' or Parents_Reg_Number_get.get() == 'Контактный номер':
                reg_parents_count += 1

            if reg_parents_count > 0:

                messagebox.showinfo("Ошибка","Чтобы продолжить нужно заполнить все поля")

            else:

                #Parents_SureName_massive.insert(0,Parents_Reg_SureName_get.get())
                data_base_Parents_Surname_assistant.execute("INSERT INTO ParentsSurname(Surname) VALUES(?)", [Parents_Reg_SureName_get.get()])
                data_base_Parents_Surname.commit()

                #Parents_name_massive.insert(0,Parents_Reg_name_get.get())
                data_base_Parents_Name_assistant.execute("INSERT INTO ParentsName(Name) VALUES(?)", [Parents_Reg_name_get.get()])
                data_base_Parents_Name.commit()

                #Parents_SureName1_massive.insert(0,Parents_Reg_SureName1_get.get())
                data_base_Parents_SureName1_assistant.execute("INSERT INTO ParentsSureName1(SureName1) VALUES(?)", [Parents_Reg_SureName1_get.get()])
                data_base_Parents_SureName1.commit()

                #Parents_Number_massive.insert(0,Parents_Reg_Number_get.get())
                data_base_Parents_Number_assistant.execute("INSERT INTO ParentsNumber(Date) VALUES(?)", [Parents_Reg_Number_get.get()])
                data_base_Parents_Number.commit()

                Parents_Reg_root.destroy()



        Parents_Reg_root = tkinter.Toplevel()
        Parents_Reg_root.title("Registration")
        Parents_Reg_root.geometry("350x350")

        Parents_Reg_label = ttk.Label(Parents_Reg_root, text="Регистрация", font=("Arial", 25))
        Parents_Reg_label.place(relx=0.5, rely=0.08, anchor=CENTER)

        Parents_Reg_SureName_Input = ttk.Entry(Parents_Reg_root, width=40, textvariable=Parents_Reg_SureName_get)
        Parents_Reg_SureName_Input.place(relx=0.5, rely=0.25, anchor=CENTER)
        Parents_Reg_SureName_Input.delete(0, END)
        Parents_Reg_SureName_Input.insert(0, "Фамилия")

        Parents_Reg_name_Input = ttk.Entry(Parents_Reg_root, width=40, textvariable=Parents_Reg_name_get)
        Parents_Reg_name_Input.place(relx=0.5, rely=0.4, anchor=CENTER)
        Parents_Reg_name_Input.delete(0, END)
        Parents_Reg_name_Input.insert(0, "Имя")

        Parents_Reg_SureName1_Input = ttk.Entry(Parents_Reg_root, width=40, textvariable=Parents_Reg_SureName1_get)
        Parents_Reg_SureName1_Input.place(relx=0.5, rely=0.55, anchor=CENTER)
        Parents_Reg_SureName1_Input.delete(0, END)
        Parents_Reg_SureName1_Input.insert(0, "Отчество")

        Parents_Reg_Number_Input = ttk.Entry(Parents_Reg_root, width=40, textvariable=Parents_Reg_Number_get)
        Parents_Reg_Number_Input.place(relx=0.5, rely=0.7, anchor=CENTER)
        Parents_Reg_Number_Input.delete(0, END)
        Parents_Reg_Number_Input.insert(0, "Контактный номер")

        Parents_Reg_Button = ttk.Button(Parents_Reg_root, width = 40, text = "Подтвердить", command = clear1)
        Parents_Reg_Button.place(relx = .5, rely = .85, anchor = CENTER)


    def clear():

        global reg_teenager_count

        reg_teenager_count = 0

        if Reg_SureName_get.get() == "" or Reg_SureName_get.get() == " " or Reg_SureName_get.get() == "Фамилия":
            reg_teenager_count += 1

        elif Reg_name_get.get() == "" or Reg_name_get.get() == " " or Reg_name_get.get() == "Имя":
            reg_teenager_count += 1

        elif Reg_SureName1_get.get() == "" or Reg_SureName1_get.get() == " " or Reg_SureName1_get.get() == "Отчество":
            reg_teenager_count += 1

        elif Reg_date_get.get() == "" or Reg_date_get.get() == " " or Reg_date_get.get() == "ДД.ММ.ГГ рождения":
            reg_teenager_count += 1

        elif Reg_Register_get.get() == "" or Reg_Register_get.get() == " " or Reg_Register_get.get() == "Регистрация":
            reg_teenager_count += 1

        elif Reg_School_get.get() == "" or Reg_School_get.get() == " " or Reg_School_get.get() == "Школа":
            reg_teenager_count += 1

        elif Reg_Class_get.get() == "" or Reg_Class_get.get() == " " or Reg_Class_get.get() == "Класс":
            reg_teenager_count += 1

        elif Reg_Circle_get.get() == "" or Reg_Circle_get.get() == " " or Reg_Circle_get.get() == "Кружок":
            reg_teenager_count += 1

        elif Reg_SNILS_get.get() == "" or Reg_SNILS_get.get() == " " or Reg_SNILS_get.get() == "СНИЛС":
            reg_teenager_count += 1

        elif Reg_GROUP_get.get() == "" or Reg_GROUP_get.get() == " " or Reg_GROUP_get.get() == "Группа":
            reg_teenager_count += 1

        if reg_teenager_count > 0:
            messagebox.showinfo("Ошибка","Чтобы продолжить нужно заполнить все поля")

        else:

            #teenagers_SureName_massive.insert(0, Reg_SureName_get.get())

            data_base_teen_Surname_assistant.execute("INSERT INTO TeenSurname(Surname) VALUES(?)", [Reg_SureName_get.get()])
            data_base_teen_Surname.commit()

            #teenagers_name_massive.insert(0,Reg_name_get.get()[0])

            data_base_teen_Name_assistant.execute("INSERT INTO TeenName(Name) VALUES(?)", [Reg_name_get.get()])
            data_base_teen_Name.commit()

            #teenagers_SureName1_massive.insert(0,Reg_SureName1_get.get()[0])
            data_base_teen_SureName1_assistant.execute("INSERT INTO TeenSureName1(SureName1) VALUES(?)", [Reg_SureName1_get.get()])
            data_base_teen_SureName1.commit()

            #teenagers_date_massive.insert(0,Reg_date_get.get())
            data_base_teen_Date_assistant.execute("INSERT INTO TeenDate(Date) VALUES(?)", [Reg_date_get.get()])
            data_base_teen_Date.commit()

            #teenagers_Register_massive.insert(0,Reg_Register_get.get())
            data_base_teen_Register_assistant.execute("INSERT INTO TeenRegister(Register) VALUES(?)", [Reg_Register_get.get()])
            data_base_teen_Register.commit()

            #teenagers_School_massive.insert(0,Reg_School_get.get())
            data_base_teen_School_assistant.execute("INSERT INTO TeenSchool(School) VALUES(?)", [Reg_School_get.get()])
            data_base_teen_School.commit()

            #teenagers_Class_massive.insert(0,Reg_Class_get.get())
            data_base_teen_Class_assistant.execute("INSERT INTO TeenClass(Class) VALUES(?)", [Reg_Class_get.get()])
            data_base_teen_Class.commit()

            #teenagers_SNILS_massive.insert(0,Reg_SNILS_get.get())
            data_base_teen_SNILS_assistant.execute("INSERT INTO TeenSNILS(snils) VALUES(?)", [Reg_SNILS_get.get()])
            data_base_teen_SNILS.commit()

            data_base_teen_CIRCLE_assistant.execute("INSERT INTO TeenCIRCLE(CIRCLE) VALUES(?)", [Reg_Circle_get.get()])
            data_base_teen_CIRCLE.commit()

            if Reg_GROUP_get.get() == "RD1":

                #teenagers_GROUP_RD1_massive.insert(0,Reg_SNILS_get.get())
                data_base_teen_GROUP_RD1_assistant.execute("INSERT INTO TeenGROUP_RD1(GROUP_RD1) VALUES(?)", [Reg_SNILS_get.get()])
                data_base_teen_GROUP_RD1.commit()

            elif Reg_GROUP_get.get() == "RD2":
                #teenagers_GROUP_RD2_massive.insert(0,Reg_SNILS_get.get())
                data_base_teen_GROUP_RD2_assistant.execute("INSERT INTO TeenGROUP_RD2(GROUP_RD2) VALUES(?)",[Reg_SNILS_get.get()])
                data_base_teen_GROUP_RD2.commit()

            elif Reg_GROUP_get.get() == "RD3":
                #teenagers_GROUP_RD3_massive.insert(0,Reg_SNILS_get.get())
                data_base_teen_GROUP_RD3_assistant.execute("INSERT INTO TeenGROUP_RD3(GROUP_RD3) VALUES(?)",
                                                           [Reg_SNILS_get.get()])
                data_base_teen_GROUP_RD3.commit()
            elif Reg_GROUP_get.get() == "RD4":
                #teenagers_GROUP_RD4_massive.insert(0,Reg_SNILS_get.get())
                data_base_teen_GROUP_RD4_assistant.execute("INSERT INTO TeenGROUP_RD4(GROUP_RD4) VALUES(?)",
                                                           [Reg_SNILS_get.get()])
                data_base_teen_GROUP_RD4.commit()

            if Reg_Circle_get.get() == "Программирование":
                #teenagers_CIRCLE_Prog_massive.insert(0,Reg_SNILS_get.get())
                data_base_teen_CIRCLE_Prog_assistant.execute("INSERT INTO TeenCIRCLE_Prog(CIRCLE_Prog) VALUES(?)",
                                                           [Reg_SNILS_get.get()])
                data_base_teen_CIRCLE_Prog.commit()

            elif Reg_Circle_get.get() == "Робототехника":
                #teenagers_CIRCLE_Rob_massive.insert(0,Reg_SNILS_get.get())
                data_base_teen_CIRCLE_Rob_assistant.execute("INSERT INTO TeenCIRCLE_Rob(CIRCLE_Rob) VALUES(?)",
                                                           [Reg_SNILS_get.get()])

                data_base_teen_CIRCLE_Rob.commit()

            elif Reg_Circle_get.get() == "Проектирование":
                #teenagers_CIRCLE_Project_massive.insert(0,Reg_SNILS_get.get())
                data_base_teen_CIRCLE_Project_assistant.execute("INSERT INTO TeenCIRCLE_Project(CIRCLE_Project) VALUES(?)",
                                                            [Reg_SNILS_get.get()])
                data_base_teen_CIRCLE_Project.commit()

            elif Reg_Circle_get.get() == "3D дизайн":
                #teenagers_CIRCLE_3D_massive.insert(0,Reg_SNILS_get.get())
                data_base_teen_CIRCLE_3D_assistant.execute("INSERT INTO TeenCIRCLE_3D(CIRCLE_3D) VALUES(?)",
                                                            [Reg_SNILS_get.get()])
                data_base_teen_CIRCLE_3D.commit()

            Reg_root.destroy()
    def calendar():

        def calendar_date_choice():
            cal_date_save = cal.get_date()
            Reg_date_Input.delete(0, END)
            Reg_date_Input.insert(0, f"{cal_date_save}")

            cal_root.destroy()

        cal_root = tkinter.Toplevel()
        cal_root.geometry('250x240')
        cal_root.title("Календарь")
        cal = Calendar(cal_root, selectmode="day", year = 2025, month = 1, day = 1)
        cal.place(relx = .5, rely = .45, anchor = CENTER)

        cal_button = ttk.Button(cal_root, text = 'Выбрать', width = 40, command = calendar_date_choice)
        cal_button.place(relx = .5, rely = .9, anchor = CENTER)


    Reg_SureName_get = StringVar()

    Reg_name_get = StringVar()

    Reg_SureName1_get = StringVar()

    Reg_date_get = StringVar()

    Reg_Register_get = StringVar()

    Reg_School_get = StringVar()

    Reg_Class_get = StringVar()

    Reg_SNILS_get = StringVar()

    Reg_Circle_get = StringVar()

    Reg_GROUP_get = StringVar()

    Reg_root = tkinter.Toplevel()
    Reg_root.title("Registration")
    Reg_root.geometry("350x650")

    Reg_label = ttk.Label(Reg_root, text="Регистрация", font=("Arial", 25))
    Reg_label.place(relx=0.5, rely=0.08, anchor=CENTER)

    Reg_SureName_Input = ttk.Entry(Reg_root, width=40, textvariable= Reg_SureName_get)
    Reg_SureName_Input.place(relx=0.5, rely=0.17, anchor=CENTER)
    Reg_SureName_Input.delete(0, END)
    Reg_SureName_Input.insert(0, "Фамилия")

    Reg_name_Input = ttk.Entry(Reg_root, width=40, textvariable=Reg_name_get)
    Reg_name_Input.place(relx=0.5, rely=0.24, anchor=CENTER)
    Reg_name_Input.delete(0, END)
    Reg_name_Input.insert(0, "Имя")

    Reg_SureName1_Input = ttk.Entry(Reg_root, width=40, textvariable=Reg_SureName1_get)
    Reg_SureName1_Input.place(relx=0.5, rely=0.31, anchor=CENTER)
    Reg_SureName1_Input.delete(0, END)
    Reg_SureName1_Input.insert(0, "Отчество")

    Reg_date_Input = ttk.Entry(Reg_root, width=27, textvariable=Reg_date_get)
    Reg_date_Input.place(relx=0.39, rely=0.38, anchor=CENTER)
    Reg_date_Input.delete(0, END)
    Reg_date_Input.insert(0, "ДД.ММ.ГГ рождения")

    Reg_date_button = ttk.Button(Reg_root, text = "Календарь", command = calendar)
    Reg_date_button.place(relx = .75, rely = .38, anchor = CENTER)

    Reg_Register_Input = ttk.Entry(Reg_root, width=40, textvariable=Reg_Register_get)
    Reg_Register_Input.place(relx=0.5, rely=0.45, anchor=CENTER)
    Reg_Register_Input.delete(0, END)
    Reg_Register_Input.insert(0, "Регистрация")

    Reg_School_Input = ttk.Entry(Reg_root, width=40, textvariable=Reg_School_get)
    Reg_School_Input.place(relx=0.5, rely=0.52, anchor=CENTER)
    Reg_School_Input.delete(0, END)
    Reg_School_Input.insert(0, "Школа")

    Reg_Class_Input = ttk.Entry(Reg_root, width=40, textvariable= Reg_Class_get)
    Reg_Class_Input.place(relx=0.5, rely=0.59, anchor=CENTER)
    Reg_Class_Input.delete(0, END)
    Reg_Class_Input.insert(0, "Класс")

    Reg_Circle_Input = ttk.Combobox(Reg_root, width=38, textvariable=Reg_Circle_get, values = Circle_massive_reg)
    Reg_Circle_Input.place(relx=0.5, rely=0.66, anchor=CENTER)
    Reg_Circle_Input.delete(0, END)
    Reg_Circle_Input.insert(0, "Кружок")

    Reg_SNILS_Input = ttk.Entry(Reg_root, width=40, textvariable=Reg_SNILS_get)
    Reg_SNILS_Input.place(relx=0.5, rely=0.73, anchor=CENTER)
    Reg_SNILS_Input.delete(0, END)
    Reg_SNILS_Input.insert(0, "СНИЛС")

    Reg_GROUP_Input = ttk.Combobox(Reg_root, width=38, textvariable=Reg_GROUP_get, values = GROUP_massive_reg)
    Reg_GROUP_Input.place(relx=0.5, rely=0.8, anchor=CENTER)
    Reg_GROUP_Input.delete(0, END)
    Reg_GROUP_Input.insert(0, "Группа")

    Reg_Parents_Input = ttk.Button(Reg_root, text = "Данные Родителей", width = 40, command = parents_adder)
    Reg_Parents_Input.place(relx = 0.5, rely = 0.87, anchor = CENTER)

    Reg_Button = ttk.Button(Reg_root, text="Подтвердить", width=40, command = clear)
    Reg_Button.place(relx=0.5, rely=0.93, anchor = CENTER)

def info_checker():

    def check_for_button():

        def Attandanes_info():

            def Attandanes_info_print():

                data_base_Attandanes_assistant.execute("SELECT * FROM TeenAttandanes")
                massive_Attandanes_check = data_base_Attandanes_assistant.fetchall()

                messagebox.showinfo("Посещаемость",f"Даты пропусков: {massive_Attandanes_check}")

            def Attandanes_info_redact():

                def Attandanes_info_save():
                    data_base_Attandanes_assistant.execute("INSERT INTO TeenAttandanes(Attandanes) VALUES(?)", [Attadanes_Input_get.get()])
                    data_base_Attandanes.commit()
                    Attandanes_root_redact.destroy()

                def Attadanes_Calendar_choice():
                    def Attadanes_Calendar_info_input():
                        Attadanes_Calendar_choice_input = Attadanes_Calendar.get_date()
                        Attadanes_Input.delete(0, END)
                        Attadanes_Input.insert(0, f"{Attadanes_Calendar_choice_input}")

                    Attandanes_root_calendar = tkinter.Toplevel()
                    Attandanes_root_calendar.geometry('250x240')
                    Attandanes_root_calendar.title("Календарь")
                    Attadanes_Calendar = Calendar(Attandanes_root_calendar, selectmode='day', mouth = 1, year = 2025, day = 1)
                    Attadanes_Calendar.place(relx=.5, rely=.45, anchor=CENTER)

                    cal_button = ttk.Button(Attandanes_root_calendar, text='Выбрать', width=40, command=Attadanes_Calendar_info_input)
                    cal_button.place(relx=.5, rely=.9, anchor=CENTER)

                Attandanes_root_redact = tkinter.Toplevel()
                Attandanes_root_redact.geometry("350x300")
                Attandanes_root_redact.title("Изменение посещаемости")

                Attandanes_Label_redact = ttk.Label(Attandanes_root_redact, text = 'Изменение', font = "Arial, 25")
                Attandanes_Label_redact.place(relx = .5, rely = .2, anchor = CENTER)

                Attadanes_Input = ttk.Entry(Attandanes_root_redact, width = 25, textvariable = Attadanes_Input_get)
                Attadanes_Input.place(relx = .37, rely = .45, anchor = CENTER)
                Attadanes_Input.delete(0, END)
                Attadanes_Input.insert(0, "Введите дату пропуска")

                Attadanes_Calendar_button = ttk.Button(Attandanes_root_redact, text = "Календарь", width = 10, command = Attadanes_Calendar_choice)
                Attadanes_Calendar_button.place(relx = .73, rely = .45, anchor = CENTER)

                Attandanes_button1_redact = ttk.Button(Attandanes_root_redact, text="Продолжить", width=40, command =Attandanes_info_save)
                Attandanes_button1_redact.place(relx=.5, rely=.7, anchor=CENTER)

            def Attandanes_clean():
                Attandanes_root.destroy()

            Attandanes_root = tkinter.Toplevel()
            Attandanes_root.geometry("350x350")
            Attandanes_root.title("Посещаемость")

            Attandanes_label = ttk.Label(Attandanes_root, text = "Посещаемость", font = "Arial, 25")
            Attandanes_label.place(relx = .5, rely = .16, anchor = CENTER)

            Attandanes_button1 = ttk.Button(Attandanes_root, text = "Просмотреть посещаемость", width = 40, command = Attandanes_info_print)
            Attandanes_button1.place(relx = .5, rely = .4, anchor = CENTER)

            Attandanes_button2 = ttk.Button(Attandanes_root, text = "Изменить посещаемость", width = 40, command = Attandanes_info_redact)
            Attandanes_button2.place(relx = .5, rely = .6, anchor = CENTER)

            Attandanes_button3 = ttk.Button(Attandanes_root, text = "Продолжить", width = 40, command = Attandanes_clean)
            Attandanes_button3.place(relx = .5, rely = .8, anchor = CENTER)

        def Parents_info_print():

            data_base_Parents_Surname_assistant.execute("SELECT * FROM ParentsSurname")
            data_base_Parents_Name_assistant.execute("SELECT * FROM ParentsName")
            data_base_Parents_SureName1_assistant.execute("SELECT * FROM ParentsSureName1")
            data_base_Parents_Number_assistant.execute("SELECT * FROM ParentsNumber")

            Parents_Surname_massive_checker = data_base_Parents_Surname_assistant.fetchall()
            Parents_Name_massive_checker = data_base_Parents_Name_assistant.fetchall()
            Parents_Surname1_massive_checker = data_base_Parents_SureName1_assistant.fetchall()
            Parents_Number_massive_checker = data_base_Parents_Number_assistant.fetchall()

            messagebox.showinfo("Доп. Информация", f"{Parents_Surname_massive_checker[int(checker.get())-1]} {Parents_Name_massive_checker[int(checker.get())-1]} {Parents_Surname1_massive_checker[int(checker.get())-1]} "
                                                   f"{Parents_Number_massive_checker[int(checker.get())-1]}")

        def Register_info_print():
            data_base_teen_Register_assistant.execute("SELECT * FROM TeenRegister")

            Register_messive_check = data_base_teen_Register_assistant.fetchall()

            messagebox.showinfo("Доп. Информация", f'{Register_messive_check[int(checker.get())-1]}')

        def resume_button():

            check_root1.destroy()

        if 100000000 < len(teenagers_SNILS_massive):
            print("Бред")

        else:
            global Parents_SureName_massive

            global Parents_name_massive

            global Parents_SureName1_massive

            global Parents_Number_massive

            check_root1 = tkinter.Toplevel()
            check_root1.geometry("350x200")
            check_root1.title("Доп. Информация")

            Parents_button_check = ttk.Button(check_root1, text='Данные Родителей', width=40, command=Parents_info_print)
            Parents_button_check .place(relx=.5, rely=.2, anchor=CENTER)

            Register_button_check = ttk.Button(check_root1, text='Регистрация', width=40, command=Register_info_print)
            Register_button_check .place(relx=.5, rely=.4, anchor=CENTER)

            Attendance_button_check = ttk.Button(check_root1, text='Посещаемость', width=40, command = Attandanes_info)
            Attendance_button_check .place(relx=.5, rely=.6, anchor=CENTER)

            Attendance_button_check = ttk.Button(check_root1, text='Продолжить', width=40, command = resume_button)
            Attendance_button_check .place(relx=.5, rely=.8, anchor=CENTER)


    check_root = tkinter.Toplevel()
    check_root.geometry("350x200")
    check_root.title("Доп. Информация")

    remove_title = ttk.Label(check_root, text = "Доп. Информация", font = 'Arial, 20')
    remove_title.place(relx = .5, rely = .2, anchor = CENTER)

    remove_input = ttk.Entry(check_root, textvariable=checker, width = 40)
    remove_input.place(relx = .5, rely = .5, anchor = CENTER)
    remove_input.delete(0,END)
    remove_input.insert(0, "Введите ID ученика")

    remove_button = ttk.Button(check_root, text = 'Подтвердить', width = 40, command = check_for_button)
    remove_button.place(relx = .5, rely = .8, anchor = CENTER)


def redactor():
    def redact_for_button():
        if 10000000 < len(surname_massive):
            print("Бред")

        else:

            def parents_redact():

                def full_Parents_redact():

                    redact_parents_count = 0

                    if Parents_redact_SureName_get.get() == '' or Parents_redact_SureName_get.get() == ' ' or Parents_redact_SureName_get.get() == 'Фамилия':
                        redact_parents_count += 1

                    elif Parents_redact_name_get.get() == '' or Parents_redact_name_get.get() == ' ' or Parents_redact_name_get.get() == 'Имя':
                        redact_parents_count += 1

                    elif Parents_redact_SureName1_get.get() == '' or Parents_redact_SureName1_get.get() == ' ' or Parents_redact_SureName1_get.get() == 'Отчество':
                        redact_parents_count += 1

                    elif Parents_redact_Number_get.get() == '' or Parents_redact_Number_get.get() == ' ' or Parents_redact_Number_get.get() == 'Контактный номер':
                        redact_parents_count += 1

                    if redact_parents_count > 0:
                        messagebox.showinfo("Ошибка", "Чтобы продолжить нужно заполнить все поля")
                    else:

                        data_base_Parents_Surname_assistant.execute("DELETE FROM ParentsSurname WHERE id = ?",
                                                                    [(redact_checker.get())])
                        data_base_Parents_Surname_assistant.execute("INSERT INTO ParentsSurname(Surname) VALUES(?)",
                                                                    [Parents_redact_SureName_get.get()])

                        data_base_Parents_Name_assistant.execute("DELETE FROM ParentsName WHERE id = ?",
                                                                 [(redact_checker.get())])
                        data_base_Parents_Name_assistant.execute("INSERT INTO ParentsName(Name) VALUES(?)",
                                                                 [Parents_redact_name_get.get()])

                        data_base_Parents_SureName1_assistant.execute("DELETE FROM ParentsSurename1 WHERE id = ?",
                                                                      [(redact_checker.get())])
                        data_base_Parents_SureName1_assistant.execute(
                            "INSERT INTO ParentsSureName1(SureName1) VALUES(?)",
                            [Parents_redact_SureName1_get.get()])

                        data_base_Parents_Number_assistant.execute("DELETE FROM ParentsNumber WHERE id = ?",
                                                                   [(redact_checker.get())])
                        data_base_Parents_Number_assistant.execute("INSERT INTO ParentsNumber(Date) VALUES(?)",
                                                                   [Parents_redact_Number_get.get()])
                        data_base_Parents_Surname.commit()
                        data_base_Parents_Name.commit()
                        data_base_Parents_SureName1.commit()
                        data_base_Parents_Number.commit()
                        Parents_redact_root.destroy()

                Parents_redact_SureName_get = StringVar()

                Parents_redact_name_get = StringVar()

                Parents_redact_SureName1_get = StringVar()

                Parents_redact_Number_get = StringVar()

                Parents_redact_root = tkinter.Toplevel()
                Parents_redact_root.title("Изменение")
                Parents_redact_root.geometry("350x350")

                Parents_redact_label = ttk.Label(Parents_redact_root, text="Изменение", font=("Arial", 25))
                Parents_redact_label.place(relx=0.5, rely=0.08, anchor=CENTER)

                Parents_redact_SureName_Input = ttk.Entry(Parents_redact_root, width=40,textvariable=Parents_redact_SureName_get)
                Parents_redact_SureName_Input.place(relx=0.5, rely=0.25, anchor=CENTER)
                Parents_redact_SureName_Input.delete(0, END)
                Parents_redact_SureName_Input.insert(0, "Фамилия")

                Parents_redact_name_Input = ttk.Entry(Parents_redact_root, width=40, textvariable=Parents_redact_name_get)
                Parents_redact_name_Input.place(relx=0.5, rely=0.4, anchor=CENTER)
                Parents_redact_name_Input.delete(0, END)
                Parents_redact_name_Input.insert(0, "Имя")

                Parents_redact_SureName1_Input = ttk.Entry(Parents_redact_root, width=40,textvariable=Parents_redact_SureName1_get)
                Parents_redact_SureName1_Input.place(relx=0.5, rely=0.55, anchor=CENTER)
                Parents_redact_SureName1_Input.delete(0, END)
                Parents_redact_SureName1_Input.insert(0, "Отчество")

                Parents_redact_Number_Input = ttk.Entry(Parents_redact_root, width=40, textvariable=Parents_redact_Number_get)
                Parents_redact_Number_Input.place(relx=0.5, rely=0.7, anchor=CENTER)
                Parents_redact_Number_Input.delete(0, END)
                Parents_redact_Number_Input.insert(0, 'Контактный номер')

                Parents_redact_Button = ttk.Button(Parents_redact_root, width=40, text="Подтвердить", command=full_Parents_redact)
                Parents_redact_Button.place(relx=.5, rely=.85, anchor=CENTER)

            def full_redact():

                data_base_teen_Surname_assistant.execute("SELECT * FROM TeenSurname")

                data_base_teen_Name_assistant.execute("SELECT * FROM TeenName")

                data_base_teen_SureName1_assistant.execute("SELECT * FROM TeenSureName1")

                data_base_teen_Date_assistant.execute("SELECT * FROM TeenDate")

                data_base_teen_School_assistant.execute("SELECT * FROM TeenSchool")

                data_base_teen_Class_assistant.execute("SELECT * FROM TeenClass")

                data_base_teen_Register_assistant.execute("SELECT * FROM TeenRegister")

                data_base_teen_SNILS_assistant.execute("SELECT * FROM TeenSNILS")

                data_base_teen_CIRCLE_assistant.execute("SELECT * FROM TeenCIRCLE")

                data_base_teen_CIRCLE_Prog_assistant.execute("SELECT * FROM TeenCIRCLE_Prog")

                data_base_teen_CIRCLE_Rob_assistant.execute("SELECT * FROM TeenCIRCLE_Rob")

                data_base_teen_CIRCLE_Project_assistant.execute("SELECT * FROM TeenCIRCLE_Project")

                data_base_teen_CIRCLE_3D_assistant.execute("SELECT * FROM TeenCIRCLE_3D")

                data_base_teen_GROUP_RD1_assistant.execute("SELECT * FROM TeenGROUP_RD1")

                data_base_teen_GROUP_RD2_assistant.execute("SELECT * FROM TeenGROUP_RD2")

                data_base_teen_GROUP_RD3_assistant.execute("SELECT * FROM TeenGROUP_RD3")

                data_base_teen_GROUP_RD4_assistant.execute("SELECT * FROM TeenGROUP_RD4")

                teenagers_SureName_massive = data_base_teen_Surname_assistant.fetchall()

                teenagers_name_massive = data_base_teen_Name_assistant.fetchall()

                teenagers_SureName1_massive = data_base_teen_SureName1_assistant.fetchall()

                teenagers_date_massive = data_base_teen_Date_assistant.fetchall()

                teenagers_School_massive = data_base_teen_School_assistant.fetchall()

                teenagers_Class_massive = data_base_teen_Class_assistant.fetchall()

                teenagers_Register_massive = data_base_teen_Register_assistant.fetchall()

                teenagers_Circle_massive = data_base_teen_CIRCLE_assistant.fetchall()

                teenagers_CIRCLE_Prog_massive = data_base_teen_CIRCLE_Prog_assistant.fetchall()

                teenagers_CIRCLE_Rob_massive = data_base_teen_CIRCLE_Rob_assistant.fetchall()

                teenagers_CIRCLE_Project_massive = data_base_teen_CIRCLE_Project_assistant.fetchall()

                teenagers_CIRCLE_3D_massive = data_base_teen_CIRCLE_3D_assistant.fetchall()

                teenagers_SNILS_massive = data_base_teen_SNILS_assistant.fetchall()

                teenagers_GROUP_RD1_massive = data_base_teen_GROUP_RD1_assistant.fetchall()

                teenagers_GROUP_RD2_massive = data_base_teen_GROUP_RD2_assistant.fetchall()

                teenagers_GROUP_RD3_massive = data_base_teen_GROUP_RD3_assistant.fetchall()

                teenagers_GROUP_RD4_massive = data_base_teen_GROUP_RD4_assistant.fetchall()

                redact_count = 0

                if redact_SureName_get.get() == '' or redact_SureName_get.get() == ' ' or redact_SureName_get.get() == 'Фамилия':
                    redact_count += 1

                elif redact_name_get.get() == '' or redact_name_get.get() == ' ' or redact_name_get.get() == 'Имя':
                    redact_count += 1

                elif redact_SureName1_get.get() == '' or redact_SureName1_get.get() == ' ' or redact_SureName1_get.get() == 'Отчество':
                    redact_count += 1

                elif redact_date_get.get() == '' or redact_date_get.get() == ' ' or redact_date_get.get() == 'ДД.ММ.ГГ рождения':
                    redact_count += 1

                elif redact_Register_get.get() == '' or redact_Register_get.get() == ' ' or redact_Register_get.get() == 'Регистрация':
                    redact_count += 1

                elif redact_School_get.get() == '' or redact_School_get.get() == ' ' or redact_School_get.get() == 'Школа':
                    redact_count += 1

                elif redact_Class_get.get() == '' or redact_Class_get.get() == ' ' or redact_Class_get.get() == 'Класс':
                    redact_count += 1


                if redact_count > 0:
                    messagebox.showinfo("Ошибка", "Чтобы продолжить нужно заполнить все поля")

                else:

                    data_base_teen_Surname_assistant.execute("DELETE FROM TeenSurname WHERE id = ?",
                                                             [(redact_checker.get())])
                    data_base_teen_Surname_assistant.execute("INSERT INTO TeenSurname(Surname) VALUES(?)",
                                                             [redact_SureName_get.get()])

                    data_base_teen_Name_assistant.execute("DELETE FROM TeenName WHERE id = ?", [(redact_checker.get())])
                    data_base_teen_Name_assistant.execute("INSERT INTO TeenName(Name) VALUES(?)", [redact_name_get.get()])

                    data_base_teen_SureName1_assistant.execute("DELETE FROM TeenSureName1 WHERE id = ?",
                                                               [(redact_checker.get())])
                    data_base_teen_SureName1_assistant.execute("INSERT INTO TeenSureName1(SureName1) VALUES(?)",
                                                               [redact_SureName1_get.get()])

                    data_base_teen_Date_assistant.execute("DELETE FROM TeenDate WHERE id = ?", [(redact_checker.get())])
                    data_base_teen_Date_assistant.execute("INSERT INTO TeenDate(Date) VALUES(?)", [redact_date_get.get()])

                    data_base_teen_School_assistant.execute("DELETE FROM TeenSchool WHERE id = ?",
                                                            [(redact_checker.get())])
                    data_base_teen_School_assistant.execute("INSERT INTO TeenSchool(School) VALUES(?)",
                                                            [redact_School_get.get()])

                    data_base_teen_Class_assistant.execute("DELETE FROM TeenClass WHERE id = ?",
                                                           [(redact_checker.get())])
                    data_base_teen_Class_assistant.execute("INSERT INTO TeenClass(Class) VALUES(?)",
                                                           [redact_Class_get.get()])

                    data_base_teen_Register_assistant.execute("DELETE FROM TeenRegister WHERE id = ?",
                                                              [(redact_checker.get())])
                    data_base_teen_Register_assistant.execute("INSERT INTO TeenRegister(Register) VALUES(?)",
                                                              [redact_Register_get.get()])

                    data_base_teen_Surname.commit()
                    data_base_teen_Name.commit()
                    data_base_teen_SureName1.commit()
                    data_base_teen_Date.commit()
                    data_base_teen_School.commit()
                    data_base_teen_Class.commit()
                    data_base_teen_Register.commit()
                    data_base_teen_SNILS.commit()
                    data_base_teen_CIRCLE.commit()
                    data_base_teen_GROUP_RD1.commit()
                    data_base_teen_GROUP_RD2.commit()
                    data_base_teen_GROUP_RD3.commit()
                    data_base_teen_GROUP_RD4.commit()
                    data_base_teen_CIRCLE_Prog.commit()
                    data_base_teen_CIRCLE_Rob.commit()
                    data_base_teen_CIRCLE_Project.commit()
                    data_base_teen_CIRCLE_3D.commit()
                    redact_root.destroy()

                    redact_root.destroy()

            def redact_calendar():

                def redact_calendar_date_choice():
                    redact_cal_date_save = redact_cal.get_date()
                    redact_date_Input.delete(0, END)
                    redact_date_Input.insert(0, f"{redact_cal_date_save}")

                    redact_cal_root.destroy()

                redact_cal_root = tkinter.Toplevel()
                redact_cal_root.geometry('250x240')
                redact_cal_root.title("Календарь")
                redact_cal = Calendar(redact_cal_root, selectmode="day", year=2025, month=1, day=1)
                redact_cal.place(relx=.5, rely=.45, anchor=CENTER)

                redact_cal_button = ttk.Button(redact_cal_root, text='Выбрать', width=40, command=redact_calendar_date_choice)
                redact_cal_button.place(relx=.5, rely=.9, anchor=CENTER)

            redact_SureName_get = StringVar()

            redact_name_get = StringVar()

            redact_SureName1_get = StringVar()

            redact_date_get = StringVar()

            redact_Register_get = StringVar()

            redact_School_get = StringVar()

            redact_Class_get = StringVar()

            redact_Circle_get = StringVar()

            redact_root = tkinter.Toplevel()
            redact_root.title("Изменение")
            redact_root.geometry("350x650")

            redact_label = ttk.Label(redact_root, text="Изменение", font=("Arial", 25))
            redact_label.place(relx=0.5, rely=0.08, anchor=CENTER)

            redact_SureName_Input = ttk.Entry(redact_root, width=40, textvariable=redact_SureName_get)
            redact_SureName_Input.place(relx=0.5, rely=0.17, anchor=CENTER)
            redact_SureName_Input.delete(0, END)
            redact_SureName_Input.insert(0, "Фамилия")

            redact_name_Input = ttk.Entry(redact_root, width=40, textvariable=redact_name_get)
            redact_name_Input.place(relx=0.5, rely=0.24, anchor=CENTER)
            redact_name_Input.delete(0, END)
            redact_name_Input.insert(0, "Имя")

            redact_SureName1_Input = ttk.Entry(redact_root, width=40, textvariable=redact_SureName1_get)
            redact_SureName1_Input.place(relx=0.5, rely=0.31, anchor=CENTER)
            redact_SureName1_Input.delete(0, END)
            redact_SureName1_Input.insert(0, "Отчество")

            redact_date_Input = ttk.Entry(redact_root, width=27, textvariable=redact_date_get)
            redact_date_Input.place(relx=0.39, rely=0.38, anchor=CENTER)
            redact_date_Input.delete(0, END)
            redact_date_Input.insert(0, "ДД.ММ.ГГ рождения")

            redact_date_button = ttk.Button(redact_root, text="Календарь", command=redact_calendar)
            redact_date_button.place(relx=.75, rely=.38, anchor=CENTER)

            redact_Register_Input = ttk.Entry(redact_root, width=40, textvariable=redact_Register_get)
            redact_Register_Input.place(relx=0.5, rely=0.45, anchor=CENTER)
            redact_Register_Input.delete(0, END)
            redact_Register_Input.insert(0, "Регистрация")

            redact_School_Input = ttk.Entry(redact_root, width=40, textvariable=redact_School_get)
            redact_School_Input.place(relx=0.5, rely=0.52, anchor=CENTER)
            redact_School_Input.delete(0, END)
            redact_School_Input.insert(0, "Школа")

            redact_Class_Input = ttk.Entry(redact_root, width=40, textvariable=redact_Class_get)
            redact_Class_Input.place(relx=0.5, rely=0.59, anchor=CENTER)
            redact_Class_Input.delete(0, END)
            redact_Class_Input.insert(0, "Класс")

            #redact_Circle_Input = ttk.Combobox(redact_root, width=38, textvariable=redact_Circle_get, values=Circle_massive_reg)
            #redact_Circle_Input.place(relx=0.5, rely=0.66, anchor=CENTER)
            #redact_Circle_Input.delete(0, END)
            #redact_Circle_Input.insert(0, "Кружок")

            redact_Parents_Input = ttk.Button(redact_root, text="Данные Родителей", width=40, command=parents_redact)
            redact_Parents_Input.place(relx=0.5, rely=0.76, anchor=CENTER)

            redact_Button = ttk.Button(redact_root, text="Подтвердить", width=40, command=full_redact)
            redact_Button.place(relx=0.5, rely=0.93, anchor=CENTER)

    redact_root = tkinter.Toplevel()
    redact_root.geometry("350x200")
    redact_root.title("Изменение ученика")

    redact_title = ttk.Label(redact_root, text="Изменение", font='Arial, 20')
    redact_title.place(relx=.5, rely=.2, anchor=CENTER)

    redact_input = ttk.Entry(redact_root, textvariable=redact_checker, width=40)
    redact_input.place(relx=.5, rely=.5, anchor=CENTER)
    redact_input.delete(0, END)
    redact_input.insert(0, "Введите ID ученика")

    redact_button = ttk.Button(redact_root, text='Подтвердить', width=40, command=redact_for_button)
    redact_button.place(relx=.5, rely=.8, anchor=CENTER)

def remover():

    def remover_for_button():

        data_base_teen_Surname_assistant.execute("SELECT * FROM TeenSurname")

        data_base_teen_Name_assistant.execute("SELECT * FROM TeenName")

        data_base_teen_SureName1_assistant.execute("SELECT * FROM TeenSureName1")

        data_base_teen_Date_assistant.execute("SELECT * FROM TeenDate")

        data_base_teen_School_assistant.execute("SELECT * FROM TeenSchool")

        data_base_teen_Class_assistant.execute("SELECT * FROM TeenClass")

        data_base_teen_Register_assistant.execute("SELECT * FROM TeenRegister")

        data_base_teen_SNILS_assistant.execute("SELECT * FROM TeenSNILS")

        data_base_teen_CIRCLE_assistant.execute("SELECT * FROM TeenCIRCLE")

        data_base_teen_CIRCLE_Prog_assistant.execute("SELECT * FROM TeenCIRCLE_Prog")

        data_base_teen_CIRCLE_Rob_assistant.execute("SELECT * FROM TeenCIRCLE_Rob")

        data_base_teen_CIRCLE_Project_assistant.execute("SELECT * FROM TeenCIRCLE_Project")

        data_base_teen_CIRCLE_3D_assistant.execute("SELECT * FROM TeenCIRCLE_3D")

        data_base_teen_GROUP_RD1_assistant.execute("SELECT * FROM TeenGROUP_RD1")

        data_base_teen_GROUP_RD2_assistant.execute("SELECT * FROM TeenGROUP_RD2")

        data_base_teen_GROUP_RD3_assistant.execute("SELECT * FROM TeenGROUP_RD3")

        data_base_teen_GROUP_RD4_assistant.execute("SELECT * FROM TeenGROUP_RD4")

        teenagers_SureName_massive = data_base_teen_Surname_assistant.fetchall()

        teenagers_name_massive = data_base_teen_Name_assistant.fetchall()

        teenagers_SureName1_massive = data_base_teen_SureName1_assistant.fetchall()

        teenagers_date_massive = data_base_teen_Date_assistant.fetchall()

        teenagers_School_massive = data_base_teen_School_assistant.fetchall()

        teenagers_Class_massive = data_base_teen_Class_assistant.fetchall()

        teenagers_Register_massive = data_base_teen_Register_assistant.fetchall()

        teenagers_Circle_massive = data_base_teen_CIRCLE_assistant.fetchall()

        teenagers_CIRCLE_Prog_massive = data_base_teen_CIRCLE_Prog_assistant.fetchall()

        teenagers_CIRCLE_Rob_massive = data_base_teen_CIRCLE_Rob_assistant.fetchall()

        teenagers_CIRCLE_Project_massive = data_base_teen_CIRCLE_Project_assistant.fetchall()

        teenagers_CIRCLE_3D_massive = data_base_teen_CIRCLE_3D_assistant.fetchall()

        teenagers_SNILS_massive = data_base_teen_SNILS_assistant.fetchall()

        teenagers_GROUP_RD1_massive = data_base_teen_GROUP_RD1_assistant.fetchall()

        teenagers_GROUP_RD2_massive = data_base_teen_GROUP_RD2_assistant.fetchall()

        teenagers_GROUP_RD3_massive = data_base_teen_GROUP_RD3_assistant.fetchall()

        teenagers_GROUP_RD4_massive = data_base_teen_GROUP_RD4_assistant.fetchall()

        if 10000000 == len(teenagers_SNILS_massive):
            print("БРЕД")

        #if remove_checker.get() not in teenagers_SNILS_massive:
            #print(remove_checker.get())
            #print(f"('{remove_checker.get()}',)")
            #print(teenagers_SNILS_massive)
            #messagebox.showinfo("Ошибка","Такого СНИЛСА нету в базе данных")

        else:


            global Parents_SureName_massive

            global Parents_name_massive

            global Parents_SureName1_massive

            global Parents_Number_massive

            if teenagers_SNILS_massive[int(remove_checker.get())-1] in teenagers_GROUP_RD1_massive:
                data_base_teen_GROUP_RD1_assistant.execute("DELETE FROM TeenGROUP_RD1 WHERE id = ?",
                                                           [(remove_checker.get())])

            elif teenagers_SNILS_massive[int(remove_checker.get())-1] in teenagers_GROUP_RD2_massive:
                data_base_teen_GROUP_RD2_assistant.execute("DELETE FROM TeenGROUP_RD2 WHERE id = ?",
                                                           [(remove_checker.get())])

            elif teenagers_SNILS_massive[int(remove_checker.get())-1] in teenagers_GROUP_RD3_massive:
                data_base_teen_GROUP_RD3_assistant.execute("DELETE FROM TeenGROUP_RD3 WHERE id = ?",
                                                           [(remove_checker.get())])

            elif teenagers_SNILS_massive[int(remove_checker.get())-1] in teenagers_GROUP_RD4_massive:
                data_base_teen_GROUP_RD4_assistant.execute("DELETE FROM TeenGROUP_RD4 WHERE id = ?",
                                                           [(remove_checker.get())])

            if teenagers_SNILS_massive[int(remove_checker.get())-1] in teenagers_CIRCLE_Prog_massive:
                data_base_teen_CIRCLE_Prog_assistant.execute("DELETE FROM TeenCIRCLE_Prog WHERE id = ?",
                                                           [(remove_checker.get())])

            elif teenagers_SNILS_massive[int(remove_checker.get())-1] in teenagers_CIRCLE_Rob_massive:

                data_base_teen_CIRCLE_Rob_assistant.execute("DELETE FROM TeenCIRCLE_Rob WHERE id = ?",

                                                             [(remove_checker.get())])


            elif teenagers_SNILS_massive[int(remove_checker.get())-1] in teenagers_CIRCLE_Project_massive:

                data_base_teen_CIRCLE_Project_assistant.execute("DELETE FROM TeenCIRCLE_Project WHERE id = ?",

                                                            [(remove_checker.get())])


            elif teenagers_SNILS_massive[int(remove_checker.get())-1] in teenagers_CIRCLE_3D_massive:

                data_base_teen_CIRCLE_3D_assistant.execute("DELETE FROM TeenCIRCLE_3D WHERE id = ?",

                                                            [(remove_checker.get())])

            data_base_teen_Surname_assistant.execute("DELETE FROM TeenSurname WHERE id = ?", [(remove_checker.get())])
            data_base_teen_Name_assistant.execute("DELETE FROM TeenName WHERE id = ?", [(remove_checker.get())])
            data_base_teen_SureName1_assistant.execute("DELETE FROM TeenSureName1 WHERE id = ?", [(remove_checker.get())])
            data_base_teen_Date_assistant.execute("DELETE FROM TeenDate WHERE id = ?", [(remove_checker.get())])
            data_base_teen_School_assistant.execute("DELETE FROM TeenSchool WHERE id = ?", [(remove_checker.get())])
            data_base_teen_Class_assistant.execute("DELETE FROM TeenClass WHERE id = ?", [(remove_checker.get())])
            data_base_teen_Register_assistant.execute("DELETE FROM TeenRegister WHERE id = ?", [(remove_checker.get())])
            data_base_teen_SNILS_assistant.execute("DELETE FROM TeenSNILS WHERE id = ?", [(remove_checker.get())])
            data_base_teen_CIRCLE_assistant.execute("DELETE FROM TeenCIRCLE WHERE id = ?", [(remove_checker.get())])

            data_base_Parents_Surname_assistant.execute("DELETE FROM ParentsSurname WHERE id = ?", [(remove_checker.get())])
            data_base_Parents_Name_assistant.execute("DELETE FROM ParentsName WHERE id = ?", [(remove_checker.get())])
            data_base_Parents_SureName1_assistant.execute("DELETE FROM ParentsSurename1 WHERE id = ?", [(remove_checker.get())])
            data_base_Parents_Number_assistant.execute("DELETE FROM ParentsNumber WHERE id = ?", [(remove_checker.get())])

        data_base_teen_Surname.commit()
        data_base_teen_Name.commit()
        data_base_teen_SureName1.commit()
        data_base_teen_Date.commit()
        data_base_teen_School.commit()
        data_base_teen_Class.commit()
        data_base_teen_Register.commit()
        data_base_teen_SNILS.commit()
        data_base_teen_CIRCLE.commit()
        data_base_teen_GROUP_RD1.commit()
        data_base_teen_GROUP_RD2.commit()
        data_base_teen_GROUP_RD3.commit()
        data_base_teen_GROUP_RD4.commit()
        data_base_teen_CIRCLE_Prog.commit()
        data_base_teen_CIRCLE_Rob.commit()
        data_base_teen_CIRCLE_Project.commit()
        data_base_teen_CIRCLE_3D.commit()
        remove_root.destroy()

    remove_root = tkinter.Toplevel()
    remove_root.geometry("350x200")
    remove_root.title("Удаление ученика")

    remove_title = ttk.Label(remove_root, text = "Удаление", font = 'Arial, 20')
    remove_title.place(relx = .5, rely = .2, anchor = CENTER)

    remove_input = ttk.Entry(remove_root, textvariable=remove_checker, width = 40)
    remove_input.place(relx = .5, rely = .5, anchor = CENTER)
    remove_input.delete(0,END)
    remove_input.insert(0, "Введите ID ученика")

    remove_button = ttk.Button(remove_root, text = 'Подтвердить', width = 40, command = remover_for_button)
    remove_button.place(relx = .5, rely = .8, anchor = CENTER)

def filter_choice():

    if filter_chooser_get.get() == "По кружку":
        group_chooser.place(relx=1, rely=1, anchor=CENTER)
        Circle_chooser.place(relx = .89, rely = .15, anchor = CENTER)

    elif filter_chooser_get.get() == "По группе":
        Circle_chooser.place(relx = 1, rely = 1, anchor = CENTER)
        group_chooser.place(relx = .89, rely = .15, anchor = CENTER)



group_chooser_get = StringVar()

filter_chooser_get = StringVar()

Circle_chooser_get = StringVar()

for_filter_chooser = ["По группе","По кружку"]

x = 1000
y = 660

x1= 800
y1 = 400

y_cords = 0

root_canvas = Canvas(root,width = 2000, height = 1100)
root_canvas.place(relx = .5, rely = .5, anchor = CENTER)
root_canvas.create_image(x,y, image = Tablision_image)

root_label_1 = ttk.Label(root, text = "Внесение изменений", font = "Arial, 20")
root_label_1.place(relx = .117, rely = .05, anchor = CENTER)

root_button_1 = ttk.Button(root, text = "Регистрация ученика", width = 20, command=adder)
root_button_1.place(relx = .11, rely = .1, anchor = CENTER)

root_button_2 = ttk.Button(root, text = "Удаление ученика", width = 20, command=remover)
root_button_2.place(relx = .11, rely = .15, anchor = CENTER)

root_button_4 = ttk.Button(root, text = "Изменение учеников", width = 20, command=redactor)
root_button_4.place(relx = .11, rely = .2, anchor = CENTER)

root_button_3 = ttk.Button(root, text = "Подробная информация", width = 30, command = info_checker)
root_button_3.place(relx = .8, rely = .21, anchor = CENTER)

group_chooser = ttk.Combobox(root, textvariable=group_chooser_get, values = GROUP_massive_reg, width = 18)
group_chooser.delete(0, END)
group_chooser.insert(0, "Выбор группы")

Circle_chooser = ttk.Combobox(root, textvariable=Circle_chooser_get, values = Circle_massive_reg, width = 18)
Circle_chooser.delete(0, END)
Circle_chooser.insert(0, "Выбор кружка")


root_label_2 = ttk.Label(root, text = "Фильтры", font = "Arial, 20")
root_label_2.place(relx = .89, rely = .05, anchor = CENTER)

filter_chooser = ttk.Combobox(root, textvariable=filter_chooser_get, values = for_filter_chooser, width = 18)
filter_chooser.place(relx = .84, rely = .1, anchor = CENTER)
filter_chooser.delete(0, END)
filter_chooser.insert(0, "Выбор фильтров")

filter_button = ttk.Button(root, text = "Подтвердить",width = 18, command = filter_choice)
filter_button.place(relx = .94, rely = .1, anchor = CENTER)




def info_upload():
        count_RD1 = -1
        count_RD2 = -1
        count_RD3 = -1
        count_RD4 = -1

        count_cl1 = -1
        count_cl2 = -1
        count_cl3 = -1
        count_cl4 = -1
        y_cords = 0
        i = 0

        data_base_teen_Surname_assistant.execute("SELECT * FROM TeenSurname")

        data_base_teen_Name_assistant.execute("SELECT * FROM TeenName")

        data_base_teen_SureName1_assistant.execute("SELECT * FROM TeenSureName1")

        data_base_teen_Date_assistant.execute("SELECT * FROM TeenDate")

        data_base_teen_School_assistant.execute("SELECT * FROM TeenSchool")

        data_base_teen_Class_assistant.execute("SELECT * FROM TeenClass")

        data_base_teen_SNILS_assistant.execute("SELECT * FROM TeenSNILS")

        data_base_teen_CIRCLE_assistant.execute("SELECT * FROM TeenCIRCLE")

        data_base_teen_CIRCLE_Prog_assistant.execute("SELECT * FROM TeenCIRCLE_Prog")

        data_base_teen_CIRCLE_Rob_assistant.execute("SELECT * FROM TeenCIRCLE_Rob")

        data_base_teen_CIRCLE_Project_assistant.execute("SELECT * FROM TeenCIRCLE_Project")

        data_base_teen_CIRCLE_3D_assistant.execute("SELECT * FROM TeenCIRCLE_3D")

        data_base_teen_GROUP_RD1_assistant.execute("SELECT * FROM TeenGROUP_RD1")

        data_base_teen_GROUP_RD2_assistant.execute("SELECT * FROM TeenGROUP_RD2")

        data_base_teen_GROUP_RD3_assistant.execute("SELECT * FROM TeenGROUP_RD3")

        data_base_teen_GROUP_RD4_assistant.execute("SELECT * FROM TeenGROUP_RD4")

        teenagers_SureName_massive = data_base_teen_Surname_assistant.fetchall()

        teenagers_name_massive = data_base_teen_Name_assistant.fetchall()

        teenagers_SureName1_massive = data_base_teen_SureName1_assistant.fetchall()

        teenagers_date_massive = data_base_teen_Date_assistant.fetchall()

        teenagers_School_massive = data_base_teen_School_assistant.fetchall()

        teenagers_Class_massive = data_base_teen_Class_assistant.fetchall()

        teenagers_Circle_massive = data_base_teen_CIRCLE_assistant.fetchall()

        teenagers_CIRCLE_Prog_massive = data_base_teen_CIRCLE_Prog_assistant.fetchall()

        teenagers_CIRCLE_Rob_massive =  data_base_teen_CIRCLE_Rob_assistant.fetchall()

        teenagers_CIRCLE_Project_massive = data_base_teen_CIRCLE_Project_assistant.fetchall()

        teenagers_CIRCLE_3D_massive = data_base_teen_CIRCLE_3D_assistant.fetchall()

        teenagers_SNILS_massive = data_base_teen_SNILS_assistant.fetchall()

        teenagers_GROUP_RD1_massive = data_base_teen_GROUP_RD1_assistant.fetchall()

        teenagers_GROUP_RD2_massive = data_base_teen_GROUP_RD2_assistant.fetchall()

        teenagers_GROUP_RD3_massive = data_base_teen_GROUP_RD3_assistant.fetchall()

        teenagers_GROUP_RD4_massive = data_base_teen_GROUP_RD4_assistant.fetchall()

        #макака конченая у тебя сортировка по кружкам работает отдельными масивами для каждого кружка, а не 1 массивом с снилсами


        if len(teenagers_SNILS_massive) < 21:
            for z in range(21-len(teenagers_SNILS_massive)):
                teenagers_SureName_massive.append(" ")
                teenagers_name_massive.append(" ")
                teenagers_SureName1_massive.append(" ")
                teenagers_date_massive.append(" ")
                teenagers_School_massive.append(" ")
                teenagers_Class_massive.append(" ")
                teenagers_Circle_massive.append(" ")
                teenagers_CIRCLE_Prog_massive.append(" ")
                teenagers_CIRCLE_Rob_massive.append(" ")
                teenagers_CIRCLE_Project_massive.append(" ")
                teenagers_CIRCLE_3D_massive.append(" ")
                teenagers_SNILS_massive.append(" ")
                teenagers_GROUP_RD1_massive.append(" ")
                teenagers_GROUP_RD2_massive.append(" ")
                teenagers_GROUP_RD3_massive.append(" ")
                teenagers_GROUP_RD4_massive.append(" ")

        for i in range(21):
            if filter_chooser_get.get() == "По группе":
                if group_chooser_get.get() == "RD1":
                    if teenagers_SNILS_massive[i] in teenagers_GROUP_RD1_massive:

                        count_RD1 += 1
                        surname_massive[count_RD1].config(text=f"")
                        surname_massive[count_RD1].config(text=f"{teenagers_SureName_massive[i]}")

                        Name_massive[count_RD1].config(text=f"")
                        Name_massive[count_RD1].config(text=f"{teenagers_name_massive[i]}")

                        Otchestvo_massive[count_RD1].config(text=f"")
                        Otchestvo_massive[count_RD1].config(text=f"{teenagers_SureName1_massive[i]}")

                        date_massive[count_RD1].config(text=f"")
                        date_massive[count_RD1].config(text=f"{teenagers_date_massive[i]}")

                        School_massive[count_RD1].config(text=f"")
                        School_massive[count_RD1].config(text=f"{teenagers_School_massive[i]}")

                        Class_massive[count_RD1].config(text=f"")
                        Class_massive[count_RD1].config(text=f"{teenagers_Class_massive[i]}")

                        Circle_massive[count_RD1].config(text=f"")
                        Circle_massive[count_RD1].config(text=f"{teenagers_Circle_massive[i]}")

                        SNILS_massive[count_RD1].config(text=f"")
                        SNILS_massive[count_RD1].config(text=f"{teenagers_SNILS_massive[i]}")

                elif group_chooser_get.get() == "RD2":
                    if teenagers_SNILS_massive[i] in teenagers_GROUP_RD2_massive:
                        count_RD2 += 1
                        surname_massive[count_RD2].config(text=f"")
                        surname_massive[count_RD2].config(text=f"{teenagers_SureName_massive[i]}")

                        Name_massive[count_RD2].config(text=f"")
                        Name_massive[count_RD2].config(text=f"{teenagers_name_massive[i]}")

                        Otchestvo_massive[count_RD2].config(text=f"")
                        Otchestvo_massive[count_RD2].config(text=f"{teenagers_SureName1_massive[i]}")

                        date_massive[count_RD2].config(text=f"")
                        date_massive[count_RD2].config(text=f"{teenagers_date_massive[i]}")

                        School_massive[count_RD2].config(text=f"")
                        School_massive[count_RD2].config(text=f"{teenagers_School_massive[i]}")

                        Class_massive[count_RD2].config(text=f"")
                        Class_massive[count_RD2].config(text=f"{teenagers_Class_massive[i]}")

                        Circle_massive[count_RD2].config(text=f"")
                        Circle_massive[count_RD2].config(text=f"{teenagers_Circle_massive[i]}")

                        SNILS_massive[count_RD2].config(text=f"")
                        SNILS_massive[count_RD2].config(text=f"{teenagers_SNILS_massive[i]}")

                elif group_chooser_get.get() == "RD3":
                    if teenagers_SNILS_massive[i] in teenagers_GROUP_RD3_massive:
                        count_RD3 += 1
                        surname_massive[count_RD3].config(text=f"")
                        surname_massive[count_RD3].config(text=f"{teenagers_SureName_massive[i]}")

                        Name_massive[count_RD3].config(text=f"")
                        Name_massive[count_RD3].config(text=f"{teenagers_name_massive[i]}")

                        Otchestvo_massive[count_RD3].config(text=f"")
                        Otchestvo_massive[count_RD3].config(text=f"{teenagers_SureName1_massive[i]}")

                        date_massive[count_RD3].config(text=f"")
                        date_massive[count_RD3].config(text=f"{teenagers_date_massive[i]}")

                        School_massive[count_RD3].config(text=f"")
                        School_massive[count_RD3].config(text=f"{teenagers_School_massive[i]}")

                        Class_massive[count_RD3].config(text=f"")
                        Class_massive[count_RD3].config(text=f"{teenagers_Class_massive[i]}")

                        Circle_massive[count_RD3].config(text=f"")
                        Circle_massive[count_RD3].config(text=f"{teenagers_Circle_massive[i]}")

                        SNILS_massive[count_RD3].config(text=f"")
                        SNILS_massive[count_RD3].config(text=f"{teenagers_SNILS_massive[i]}")


                elif group_chooser_get.get() == "RD4":
                    if teenagers_SNILS_massive[i] in teenagers_GROUP_RD4_massive:
                        count_RD4 += 1
                        surname_massive[count_RD4].config(text=f"")
                        surname_massive[count_RD4].config(text=f"{teenagers_SureName_massive[i]}")

                        Name_massive[count_RD4].config(text=f"")
                        Name_massive[count_RD4].config(text=f"{teenagers_name_massive[i]}")

                        Otchestvo_massive[count_RD4].config(text=f"")
                        Otchestvo_massive[count_RD4].config(text=f"{teenagers_SureName1_massive[i]}")

                        date_massive[count_RD4].config(text=f"")
                        date_massive[count_RD4].config(text=f"{teenagers_date_massive[i]}")

                        School_massive[count_RD4].config(text=f"")
                        School_massive[count_RD4].config(text=f"{teenagers_School_massive[i]}")

                        Class_massive[count_RD4].config(text=f"")
                        Class_massive[count_RD4].config(text=f"{teenagers_Class_massive[i]}")

                        Circle_massive[count_RD4].config(text=f"")
                        Circle_massive[count_RD4].config(text=f"{teenagers_Circle_massive[i]}")

                        SNILS_massive[count_RD4].config(text=f"")
                        SNILS_massive[count_RD4].config(text=f"{teenagers_SNILS_massive[i]}")

            elif filter_chooser_get.get() == "По кружку":
                if Circle_chooser_get.get() == "Программирование":
                    if teenagers_SNILS_massive[i] in teenagers_CIRCLE_Prog_massive:
                        count_cl1 += 1
                        surname_massive[count_cl1].config(text=f"")
                        surname_massive[count_cl1].config(text=f"{teenagers_SureName_massive[i]}")

                        Name_massive[count_cl1].config(text=f"")
                        Name_massive[count_cl1].config(text=f"{teenagers_name_massive[i]}")

                        Otchestvo_massive[count_cl1].config(text=f"")
                        Otchestvo_massive[count_cl1].config(text=f"{teenagers_SureName1_massive[i]}")

                        date_massive[count_cl1].config(text=f"")
                        date_massive[count_cl1].config(text=f"{teenagers_date_massive[i]}")

                        School_massive[count_cl1].config(text=f"")
                        School_massive[count_cl1].config(text=f"{teenagers_School_massive[i]}")

                        Class_massive[count_cl1].config(text=f"")
                        Class_massive[count_cl1].config(text=f"{teenagers_Class_massive[i]}")

                        Circle_massive[count_cl1].config(text=f"")
                        Circle_massive[count_cl1].config(text=f"{teenagers_Circle_massive[i]}")

                        SNILS_massive[count_cl1].config(text=f"")
                        SNILS_massive[count_cl1].config(text=f"{teenagers_SNILS_massive[i]}")

                elif Circle_chooser_get.get() == "Робототехника":
                    if teenagers_SNILS_massive[i] in teenagers_CIRCLE_Rob_massive:
                        count_cl2 += 1
                        surname_massive[count_cl2].config(text=f"")
                        surname_massive[count_cl2].config(text=f"{teenagers_SureName_massive[i]}")

                        Name_massive[count_cl2].config(text=f"")
                        Name_massive[count_cl2].config(text=f"{teenagers_name_massive[i]}")

                        Otchestvo_massive[count_cl2].config(text=f"")
                        Otchestvo_massive[count_cl2].config(text=f"{teenagers_SureName1_massive[i]}")

                        date_massive[count_cl2].config(text=f"")
                        date_massive[count_cl2].config(text=f"{teenagers_date_massive[i]}")

                        School_massive[count_cl2].config(text=f"")
                        School_massive[count_cl2].config(text=f"{teenagers_School_massive[i]}")

                        Class_massive[count_cl2].config(text=f"")
                        Class_massive[count_cl2].config(text=f"{teenagers_Class_massive[i]}")

                        Circle_massive[count_cl2].config(text=f"")
                        Circle_massive[count_cl2].config(text=f"{teenagers_Circle_massive[i]}")

                        SNILS_massive[count_cl2].config(text=f"")
                        SNILS_massive[count_cl2].config(text=f"{teenagers_SNILS_massive[i]}")

                elif Circle_chooser_get.get() == "Проектирование":
                    if teenagers_SNILS_massive[i] in teenagers_CIRCLE_Project_massive:
                        count_cl3 += 1
                        surname_massive[count_cl3].config(text=f"")
                        surname_massive[count_cl3].config(text=f"{teenagers_SureName_massive[i]}")

                        Name_massive[count_cl3].config(text=f"")
                        Name_massive[count_cl3].config(text=f"{teenagers_name_massive[i]}")

                        Otchestvo_massive[count_cl3].config(text=f"")
                        Otchestvo_massive[count_cl3].config(text=f"{teenagers_SureName1_massive[i]}")

                        date_massive[count_cl3].config(text=f"")
                        date_massive[count_cl3].config(text=f"{teenagers_date_massive[i]}")

                        School_massive[count_cl3].config(text=f"")
                        School_massive[count_cl3].config(text=f"{teenagers_School_massive[i]}")

                        Class_massive[count_cl3].config(text=f"")
                        Class_massive[count_cl3].config(text=f"{teenagers_Class_massive[i]}")

                        Circle_massive[count_cl3].config(text=f"")
                        Circle_massive[count_cl3].config(text=f"{teenagers_Circle_massive[i]}")

                        SNILS_massive[count_cl3].config(text=f"")
                        SNILS_massive[count_cl3].config(text=f"{teenagers_SNILS_massive[i]}")


                elif Circle_chooser_get.get() == "3D дизайн":
                    if teenagers_SNILS_massive[i] in teenagers_CIRCLE_3D_massive:
                        count_cl4 += 1
                        surname_massive[count_cl4].config(text=f"")
                        surname_massive[count_cl4].config(text=f"{teenagers_SureName_massive[i]}")

                        Name_massive[count_cl4].config(text=f"")
                        Name_massive[count_cl4].config(text=f"{teenagers_name_massive[i]}")

                        Otchestvo_massive[count_cl4].config(text=f"")
                        Otchestvo_massive[count_cl4].config(text=f"{teenagers_SureName1_massive[i]}")

                        date_massive[count_cl4].config(text=f"")
                        date_massive[count_cl4].config(text=f"{teenagers_date_massive[i]}")

                        School_massive[count_cl4].config(text=f"")
                        School_massive[count_cl4].config(text=f"{teenagers_School_massive[i]}")

                        Class_massive[count_cl4].config(text=f"")
                        Class_massive[count_cl4].config(text=f"{teenagers_Class_massive[i]}")

                        Circle_massive[count_cl4].config(text=f"")
                        Circle_massive[count_cl4].config(text=f"{teenagers_Circle_massive[i]}")

                        SNILS_massive[count_cl4].config(text=f"")
                        SNILS_massive[count_cl4].config(text=f"{teenagers_SNILS_massive[i]}")

            y_cords += .0318

        y_cords = 0

upload_Button = ttk.Button(root, text = "Обновить", width = 20, command = info_upload)
upload_Button.place(relx = .925, rely = .21, anchor = CENTER)

Surname1 = 0
Surname2 = 0
Surname3 = 0
Surname4 = 0
Surname5 = 0
Surname6 = 0
Surname7 = 0
Surname8 = 0
Surname9 = 0
Surname10 = 0
Surname11 = 0
Surname12 = 0
Surname13 = 0
Surname14 = 0
Surname15 = 0
Surname16 = 0
Surname17 = 0
Surname18 = 0
Surname19 = 0
Surname20 = 0
Surname21 = 0

surname_massive = [Surname1,Surname2,Surname3,Surname4,Surname5,Surname6,Surname7,Surname8,Surname9,Surname10,
            Surname11,Surname12,Surname13,Surname14,Surname15,Surname16,Surname17,Surname18,Surname19,Surname20,Surname21]


Name1 = 0
Name2 = 0
Name3 = 0
Name4 = 0
Name5 = 0
Name6 = 0
Name7 = 0
Name8 = 0
Name9 = 0
Name10 = 0
Name11 = 0
Name12 = 0
Name13 = 0
Name14 = 0
Name15 = 0
Name16 = 0
Name17 = 0
Name18 = 0
Name19 = 0
Name20 = 0
Name21 = 0

Name_massive = [Name1,Name2,Name3,Name4,Name5,Name6,Name7,Name8,Name9,Name10,
            Name11,Name12,Name13,Name14,Name15,Name16,Name17,Name18,Name19,Name20,Name21]


Otchestvo1 = 0
Otchestvo2 = 0
Otchestvo3 = 0
Otchestvo4 = 0
Otchestvo5 = 0
Otchestvo6 = 0
Otchestvo7 = 0
Otchestvo8 = 0
Otchestvo9 = 0
Otchestvo10 = 0
Otchestvo11 = 0
Otchestvo12 = 0
Otchestvo13 = 0
Otchestvo14 = 0
Otchestvo15 = 0
Otchestvo16 = 0
Otchestvo17 = 0
Otchestvo18 = 0
Otchestvo19 = 0
Otchestvo20 = 0
Otchestvo21 = 0

Otchestvo_massive = [Otchestvo1,Otchestvo2,Otchestvo3,Otchestvo4,Otchestvo5,Otchestvo6,Otchestvo7,Otchestvo8,Otchestvo9,Otchestvo10,
    Otchestvo11,Otchestvo12,Otchestvo13,Otchestvo14,Otchestvo15,Otchestvo16,Otchestvo17,Otchestvo18,Otchestvo19,Otchestvo20,Otchestvo21]

date1 = 0
date2 = 0
date3 = 0
date4 = 0
date5 = 0
date6 = 0
date7 = 0
date8 = 0
date9 = 0
date10 = 0
date11 = 0
date12 = 0
date13 = 0
date14 = 0
date15 = 0
date16 = 0
date17 = 0
date18 = 0
date19 = 0
date20 = 0
date21 = 0

date_massive = [date1,date2,date3,date4,date5,date6,date7,date8,date9,date10,
    date11,date12,date13,date14,date15,date16,date17,date18,date19,date20,date21]


Register1 = 0
Register2 = 0
Register3 = 0
Register4 = 0
Register5 = 0
Register6 = 0
Register7 = 0
Register8 = 0
Register9 = 0
Register10 = 0
Register11 = 0
Register12 = 0
Register13 = 0
Register14 = 0
Register15 = 0
Register16 = 0
Register17 = 0
Register18 = 0
Register19 = 0
Register20 = 0
Register21 = 0

Register_massive = [Register1,Register2,Register3,Register4,Register5,Register6,Register7,Register8,Register9,Register10,
    Register11,Register12,Register13,Register14,Register15,Register16,Register17,Register18,Register19,Register20,Register21]


School1 = 0
School2 = 0
School3 = 0
School4 = 0
School5 = 0
School6 = 0
School7 = 0
School8 = 0
School9 = 0
School10 = 0
School11 = 0
School12 = 0
School13 = 0
School14 = 0
School15 = 0
School16 = 0
School17 = 0
School18 = 0
School19 = 0
School20 = 0
School21 = 0

School_massive = [School1,School2,School3,School4,School5,School6,School7,School8,School9,School10,
    School11,School12,School13,School14,School15,School16,School17,School18,School9,School20,School21]


Class1 = 0
Class2 = 0
Class3 = 0
Class4 = 0
Class5 = 0
Class6 = 0
Class7 = 0
Class8 = 0
Class9 = 0
Class10 = 0
Class11 = 0
Class12 = 0
Class13 = 0
Class14 = 0
Class15 = 0
Class16 = 0
Class17 = 0
Class18 = 0
Class19 = 0
Class20 = 0
Class21 = 0

Class_massive = [Class1,Class2,Class3,Class4,Class5,Class6,Class7,Class8,Class9,Class10,
    Class11,Class12,Class13,Class14,Class15,Class16,Class17,Class18,Class19,Class20,Class21]


Circle1 = 0
Circle2 = 0
Circle3 = 0
Circle4 = 0
Circle5 = 0
Circle6 = 0
Circle7 = 0
Circle8 = 0
Circle9 = 0
Circle10 = 0
Circle11 = 0
Circle12 = 0
Circle13 = 0
Circle14 = 0
Circle15 = 0
Circle16 = 0
Circle17 = 0
Circle18 = 0
Circle19 = 0
Circle20 = 0
Circle21 = 0

Circle_massive = [Circle1,Circle2,Circle3,Circle4,Circle5,Circle6,Circle7,Circle8,Circle9,Circle10,
    Circle11,Circle12,Circle13,Circle14,Circle15,Circle16,Circle17,Circle18,Circle19,Circle20,Circle21]


Parents1 = 0
Parents2 = 0
Parents3 = 0
Parents4 = 0
Parents5 = 0
Parents6 = 0
Parents7 = 0
Parents8 = 0
Parents9 = 0
Parents10 = 0
Parents11 = 0
Parents12 = 0
Parents13 = 0
Parents14 = 0
Parents15 = 0
Parents16 = 0
Parents17 = 0
Parents18 = 0
Parents19 = 0
Parents20 = 0
Parents21 = 0

Parents_massive = [Parents1,Parents2,Parents3,Parents4,Parents5,Parents6,Parents7,Parents8,Parents9,Parents10,
    Parents11,Parents12,Parents13,Parents14,Parents15,Parents16,Parents17,Parents8,Parents19,Parents20,Parents21]


SNILS1 = 0
SNILS2 = 0
SNILS3 = 0
SNILS4 = 0
SNILS5 = 0
SNILS6 = 0
SNILS7 = 0
SNILS8 = 0
SNILS9 = 0
SNILS10 = 0
SNILS11 = 0
SNILS12 = 0
SNILS13 = 0
SNILS14 = 0
SNILS15 = 0
SNILS16 = 0
SNILS17 = 0
SNILS18 = 0
SNILS19 = 0
SNILS20 = 0
SNILS21 = 0

SNILS_massive = [SNILS1,SNILS2,SNILS3,SNILS4,SNILS5,SNILS6,SNILS7,SNILS8,SNILS9,SNILS10,
    SNILS11,SNILS12,SNILS13,SNILS14,SNILS15,SNILS16,SNILS17,SNILS18,SNILS19,SNILS20,SNILS21]


Attendance1 = 0
Attendance2 = 0
Attendance3 = 0
Attendance4 = 0
Attendance5 = 0
Attendance6 = 0
Attendance7 = 0
Attendance8 = 0
Attendance9 = 0
Attendance10 = 0
Attendance11 = 0
Attendance12 = 0
Attendance13 = 0
Attendance14 = 0
Attendance15 = 0
Attendance16 = 0
Attendance17 = 0
Attendance18 = 0
Attendance19 = 0
Attendance20 = 0
Attendance21 = 0

Attendance_massive = [Attendance1,Attendance2,Attendance3,Attendance4,Attendance5,Attendance6,Attendance7,Attendance8,Attendance9,
    Attendance10,Attendance11,Attendance12,Attendance13,Attendance14,Attendance15,Attendance16,Attendance17,Attendance18,
    Attendance19,Attendance20,Attendance21]

for y in range(21):
    surname_massive[y] = ttk.Label(root, text = "", font = "Arial, 13")
    surname_massive[y].place(relx = .06, rely = .292+y_cords, anchor = CENTER)

    Name_massive[y] = ttk.Label(root, text = "", font = "Arial, 13")
    Name_massive[y].place(relx = .172, rely = .292+y_cords, anchor = CENTER)

    Otchestvo_massive[y] = ttk.Label(root, text = "", font = "Arial, 13")
    Otchestvo_massive[y].place(relx = .3, rely = .292+y_cords, anchor = CENTER)

    date_massive[y] = ttk.Label(root, text = "", font = "Arial, 13")
    date_massive[y].place(relx = .443, rely = .292+y_cords, anchor = CENTER)

    School_massive[y] = ttk.Label(root, text = '', font = "Arial, 13")
    School_massive[y].place(relx = .575, rely = .292+y_cords, anchor = CENTER)

    Class_massive[y] = ttk.Label(root, text = "", font = "Arial, 13")
    Class_massive[y].place(relx = .69, rely = .292+y_cords, anchor = CENTER)

    Circle_massive[y] = ttk.Label(root, text = "", font = "Arial, 13")
    Circle_massive[y].place(relx = .805, rely = .292+y_cords, anchor = CENTER)

    SNILS_massive[y] = ttk.Label(root, text="", font="Arial, 13")
    SNILS_massive[y].place(relx=.9345, rely=.292 + y_cords, anchor=CENTER)
    y_cords += .03345

#start_root = Tk()
#start_root.geometry("420x420")
#start_root.title("Меню")

#start_text = ttk.Label(start_root, text = "Электронный", font = "Arial, 34")
#start_text.place(relx = .5, rely = .15, anchor = CENTER)

#start_text2 = ttk.Label(start_root, text = "журнал", font = "Arial, 30")
#start_text2.place(relx = .5, rely = .27, anchor = CENTER)

#start_button = ttk.Button(start_root, text = "Начать", width = 47)
#start_button.place(relx = .5, rely = .47, anchor = CENTER)

#exite_button = ttk.Button(start_root, text = "Выход", width = 47)
#exite_button.place(relx = .5, rely = .63, anchor = CENTER)\

#start_title = ttk.Label(start_root, text = "Программу выполнил", font = 'Arial, 16')
#start_title.place(relx = .5, rely = .83, anchor = CENTER)

#start_title2 = ttk.Label(start_root, text = "Ковригин Данил", font = 'Arial, 16')
#start_title2.place(relx = .5, rely = .9, anchor = CENTER)


root.mainloop()