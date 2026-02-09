from tkinter import *

root = Tk()
root.title("Calculadora")
#funções:

def click_igual():
    segundo_numero = visor.get()
    visor.delete(0, END)
    if matematica == "soma":
        visor.insert(0, p_numero + float(segundo_numero))
    if matematica == "subtracao":
        visor.insert(0, p_numero - float(segundo_numero))
    if matematica == "divisao":
        visor.insert(0, p_numero / float(segundo_numero))
    if matematica == "multiplicacao":
        visor.insert(0, p_numero * float(segundo_numero))

def click_soma():
    primeiro_numero = visor.get()
    global p_numero
    global matematica
    matematica = "soma"
    p_numero = float(primeiro_numero)
    visor.delete(0,END)

def click_sub():
    primeiro_numero = visor.get()
    global p_numero
    global matematica
    matematica = "subtracao"
    p_numero = float(primeiro_numero)
    visor.delete(0, END)

def click_divi():
    primeiro_numero = visor.get()
    global p_numero
    global matematica
    matematica = "divisao"
    p_numero = float(primeiro_numero)
    visor.delete(0, END)

def click_mult():
    primeiro_numero = visor.get()
    global p_numero
    global matematica
    matematica = "multiplicacao"
    p_numero = float(primeiro_numero)
    visor.delete(0, END)

def deletar():
    visor.delete(0, END)

def click_ponto():
    visor.insert(END, ".")


def click_button(numero):
    atual = visor.get()
    visor.delete(0,END)
    visor.insert(END, str(atual)+ str(numero))

lbl = Label(root, text="CALCULADORA", font=("verdana", 20, "bold"), pady=10)
lbl.pack()

visor = Entry(root, bg="lightblue")
visor.pack()

#fileira 1:
bt0= Button(root, text='0', bg='lightblue', pady=14, padx=14, bd=4, command= lambda: click_button(0))
bt0.place(x=10, y=350)

btponto=Button(root, text='.', bg='lightblue', pady=14, padx=38, bd=4, command=click_ponto)
btponto.place(x=55, y=350)

btdivisao=Button(root, text='/', bg='lightblue', pady=14, padx=14, bd=4, command=click_divi)
btdivisao.place(x=145, y=350)

bt1 = Button(root, text="1", bg="lightblue", pady=14, padx=14, bd=4, command=lambda: click_button(1))
bt1.place(x=10, y=300)

bt4 = Button(root, text="4", bg="lightblue", pady=14, padx=14, bd=4, command=lambda: click_button(4))
bt4.place(x=10, y=245)

bt7 = Button(root, text='7', bg="lightblue", pady=14, padx=14, bd=4, command=lambda: click_button(7))
bt7.place(x=10, y=190)

#fileira 2:
bt2=Button(root, text='2', bg='lightblue', pady=14, padx=14, bd=4, command=lambda: click_button(2))
bt2.place(x=55, y=300)

bt5= Button(root, text='5', bg='lightblue', pady=14, padx=14, bd=4, command=lambda: click_button(5))
bt5.place(x=55, y=245)

bt8= Button(root, text='8', bg='lightblue', pady=14, padx=14, bd=4, command=lambda: click_button(8))
bt8.place(x=55, y=190)

#fileira 3:
bt3=Button(root, text='3', bg='lightblue', pady=14, padx=14, bd=4, command=lambda: click_button(3))
bt3.place(x=100, y=300)

bt6=Button(root, text='6', bg='lightblue', pady=14, padx=14, bd=4, command=lambda: click_button(6))
bt6.place(x=100, y=245)

bt9=Button(root, text='9', bg='lightblue', pady=14, padx=14, bd=4, command=lambda: click_button(9))
bt9.place(x=100, y=190)

#fileira 4:
btsoma=Button(root, text='+', bg='lightblue', pady=14, padx=14, bd=4, command= click_soma)
btsoma.place(x=143, y=300)

btsubtracao=Button(root, text='-', bg='lightblue', pady=14, padx=14, bd=4, command= click_sub)
btsubtracao.place(x=145, y=245)

btmultiplicacao=Button(root, text='*', bg='lightblue', pady=14, padx=14, bd=4, command= click_mult)
btmultiplicacao.place(x=145, y=190)

#botao igual:
btigual = Button(root, text='=', bg='lightblue', pady=95, padx=30, bd=4, command = click_igual)
btigual.place(x=190, y=190)

#bt CE:
btce = Button(root, text='CE', bg='lightblue', pady=10, padx=115, bd=4, command=deletar)
btce.place(x=10, y=140)



root.resizable(False, False) #não permite a mudança de tamanho
root.geometry("280x410")
root.mainloop()
