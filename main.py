from tkinter import *

window=Tk()
window.title("Mile to KM Converter")
window.minsize(600,400)
window.config(padx=20,pady=20)

#Creating label
km_label = Label(window, text="0",font=("Arial",20,"normal"))
km_label.grid(column=1,row=1)

km2_label=Label(window, text="Km",font=("Arial",20,"normal"))
km2_label.grid(column=2,row=1)

equal_label=Label(window, text="is equal to",font=("Arial",20,"normal"))
equal_label.grid(column=0,row=1)

miles_label=Label(window, text="Miles",font=("Arial",20,"normal"))
miles_label.grid(column=2,row=0)

#button
def button_clicked():
    miles_val=float(input.get())
    km_val=miles_val*1.60934
    km_label.config(text=round(km_val,2))

button=Button(window,text="Calculate", command=button_clicked)
button.grid(column=1,row=2)
#entry
input = Entry(width=10)
input.grid(column=1,row=0)

window.mainloop() # Keep window open