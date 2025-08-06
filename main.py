import sqlite3
conn = sqlite3.connect("resultado.db")
cursor = conn.cursor()

from tkinter import*
from tkinter import messagebox 
ventana=Tk()
ventana.title=("ejercicio")
ventana.geometry("400x400")

numero1=StringVar()
numero2=StringVar()
numero3=StringVar()
resultado=StringVar()
numero1.set("")
numero2.set("")
numero3.set("")

def mostrarResultado():
     messagebox.showinfo("resultado",f"el resltado de la operacion es:{resultado.get()}")
     
conn.commit()

def sumar():
        try:
            resultado.set(float(numero1.get())+float(numero2.get())+float(numero3.get()))
            mostrarResultado()
            conn.execute('''INSERT INTO resultado (resultado) VALUES ( '%s' )'''%(resultado.get()))
            conn.commit()
        except:
            messagebox.showerror("Error", "introduce bien los datos")
            numero1.set("")
            numero2.set("")
            numero3.set("")
            import sqlite3
           
conn.commit()

def restar():
        try:
            resultado.set(float(numero1.get())-float(numero2.get())-float(numero3.get()))
            mostrarResultado()
            conn.execute('''INSERT INTO resultado (resultado) VALUES ( '%s' )'''%(resultado.get()))
            conn.commit()
        except:
            messagebox.showerror("Error", "introduce bien los datos")
            numero1.set("")
            numero2.set("")
            numero3.set("")
        
conn.commit()

def multiplicar():
        try:
            resultado.set(float(numero1.get())*float(numero2.get())*float(numero3.get()))
            mostrarResultado()
            conn.execute('''INSERT INTO resultado (resultado) VALUES ( '%s' )'''%(resultado.get()))
            conn.commit()
        except:
            messagebox.showerror("Error", "introduce bien los datos")
            numero1.set("")
            numero2.set("")
            numero3.set("")
        


def dividir():
        try:
            resultado.set(float(numero1.get())/float(numero2.get())/float(numero3.get()))
            mostrarResultado()
            conn.execute('''INSERT INTO resultado (resultado) VALUES ( '%s' )'''%(resultado.get()))
            conn.commit()
        except:
            messagebox.showerror("Error", "introduce bien los datos")
            numero1.set("")
            numero2.set("")
            numero3.set("")
     
       


def mostrar_resultado():
    resultado=""
    cursor.execute("SELECT * FROM resultado")
    filas = cursor.fetchall()
    for fila in filas:
        resultado += str(fila[1])+" "
    messagebox.showinfo(resultado)  
  
marco=Frame(ventana ,width=350,height=200)
marco.config(
    padx=15,
    pady=15,
    bd=5,
    relief=SOLID
)
marco.pack(side=TOP,anchor=CENTER)
marco.pack_propagate(False)
Label(marco,text="Primer numero").pack()
Entry (marco,textvariable=numero1,justify="center").pack()
Label(marco,text="Segundo numero").pack()
Entry (marco,textvariable=numero2,justify="center").pack()
Label(marco,text="Tercer numero").pack()
Entry (marco,textvariable=numero3,justify="center").pack()

#los botones 
Button(marco,text="sumar", command=sumar).pack(side="left", fill=X, expand=YES)
Button(marco,text="restar",command=restar).pack(side="left", fill=X, expand=YES)
Button(marco,text="multiplicacion",command=multiplicar).pack(side="left", fill=X, expand=YES)
Button(marco,text="division",command=dividir).pack(side="left", fill=X, expand=YES)
Button(marco,text="mostrar",command=mostrar_resultado).pack(side="left", fill=X, expand=YES)

ventana.mainloop()

