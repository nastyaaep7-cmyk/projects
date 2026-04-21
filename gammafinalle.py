import turtle
from tkinter import *
from tkinter import ttk
from tkinter import colorchooser
from tkinter import filedialog
from math import cos, sin, radians
import matplotlib.pyplot as plt

current_color = "#000000"

def choose_color():
    global current_color
    result = colorchooser.askcolor(title="Выберите цвет")
    if result[1]:
        current_color = result[1]
        color_sample.config(bg=current_color)

def draw_choice():
    global isdrawing
    if isdrawing:
        draw1.config(text="Рисовать")
    else:
        draw1.config(text="Стоп")
    draw()

isdrawing = False
stopdrawing = False

def draw():
    global isdrawing, stopdrawing
    if isdrawing:
        stopdrawing = True
        return
    startdraw()

def startdraw():
    global isdrawing, stopdrawing
    try:
        n = int(iterations.get())
    except ValueError:
        return
    t.up()
    t.setheading(0)
    t.goto(0,0)

    step = 10 * scale_m.get()
    speedo = int(scale_s.get()+1)
    thickness = scale_t.get()

    isdrawing = True
    stopdrawing = False

    t.clear()
    t.pencolor(current_color)
    t.speed(speedo)
    t.pensize(thickness)
    t.hideturtle()
    t.down()
    k = 'X'
    for i in range(n):
        if stopdrawing:
            isdrawing = False
            return
        k = k.replace('X', 'x+y+').replace('Y', '-x-y').upper()

    for i in k:
        if stopdrawing:
            isdrawing = False
            return
        if i == 'X':
            t.forward(step)
        if i == 'Y':
            t.forward(step)
        if i == '-':
            t.rt(90)
        if i == '+':
            t.lt(90)

        root.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))

    isdrawing = False
    draw1.config(text="Рисовать")

def save_png():
    filename = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
    if filename:
        n = int(iterations.get())
        step = 10 * scale_m.get()
        s = "FX"
        for i in range(n):
            new_s = ""
            for c in s:
                if c == "X": new_s += "X+YF+"
                elif c == "Y": new_s += "-FX-Y"
                else: new_s += c
            s = new_s
        xs, ys = [], []
        x, y, angle = -200.0, 0.0, 0.0
        xs.append(x); ys.append(y)
        for c in s:
            if c == "F":
                x += step * cos(radians(angle))
                y += step * sin(radians(angle))
                xs.append(x); ys.append(y)
            elif c == "+": angle += 90
            elif c == "-": angle -= 90
        fig, ax = plt.subplots()
        ax.plot(xs, ys, color='black', linewidth=1)
        ax.set_aspect('equal')
        ax.axis('off')
        fig.savefig(filename, bbox_inches='tight', dpi=300)
        plt.close(fig)

def save_eps():
    filename = filedialog.asksaveasfilename(defaultextension=".eps", filetypes=[("EPS files", "*.eps")])
    if filename:
        ts = t.getscreen()
        ts.getcanvas().postscript(file=filename)

root = Tk()
root.title('Фрактал "Кривая Дракона"')
root.state('zoomed')

main = ttk.Frame(root, padding= "10")
main.pack(fill= "both", expand= True)

main.columnconfigure(1, weight=1)
main.rowconfigure(0, weight=1)

panel = ttk.Frame(main, padding = "20")
panel.grid(row= 0, column= 0, sticky= "nw")

my_font = ("Helvetica", 14)
style = ttk.Style()
style.configure(".", font= my_font)

# 1. Количество итераций
row_it = ttk.Frame(panel)
row_it.grid(row= 0, column= 0, sticky= "w", pady = (20, 0))
ttk.Label(row_it, text="Количество итераций:").pack(side= "left")
iterations = ttk.Entry(row_it, width= 4, font= my_font, justify= "center")
iterations.insert(0, "10")
iterations.pack(side= "left")

# 2. Выбор цвета
row_c = ttk.Frame(panel)
row_c.grid(row= 1, column= 0, sticky= "w", pady= (20,0))
ttk.Label(row_c, text= "Цвет:").pack(side= "left")
color_sample = Label(row_c, width= 2, bg= current_color, relief= "ridge", font= my_font)
color_sample.pack(side= "left", padx= (4, 8))
ttk.Button(row_c, text= "Выбрать", command= choose_color).pack(side= "left")

# 3. Масштаб
row_m = ttk.Frame(panel)
row_m.grid(row=2, column=0, sticky="w", pady = (20,0))
ttk.Label(row_m, text="Масштаб:", width=9).pack(side="left", pady = (16,0))
scale_m = Scale(row_m, from_=0.5, to=5, resolution=0.1, orient="horizontal", width=20, length=150,
                font= ("Helvetica", 10), relief = "ridge")
scale_m.set(1)
scale_m.pack(side="left")

# 4. Скорость
row_s = ttk.Frame(panel)
row_s.grid(row=3, column=0, sticky="w", pady = (15, 0))
ttk.Label(row_s, text="Скорость: ",width=9).pack(side="left", pady=(17, 0))
scale_s = Scale(row_s, from_=0.1, to=10, resolution=0.1, orient="horizontal", width=20, length=150,
                font= ("Helvetica", 10), relief= "ridge")
scale_s.set(1)
scale_s.pack(side="left")

# 5. Толщина
row_t = ttk.Frame(panel)
row_t.grid(row=4, column=0, sticky="w", pady = (15, 0))
ttk.Label(row_t, text="Толщина: ",width=9).pack(side="left", pady=(17, 0))
scale_t = Scale(row_t, from_=1, to=5, resolution=0.1, orient="horizontal", width=20, length=150,
                font= ("Helvetica", 10), relief= "ridge")
scale_t.set(1)
scale_t.pack(side="left")

# 6. Размеры рабочей области
row_size = ttk.Frame(panel)
row_size.grid(row=5, column=0, sticky="w", pady = (20, 0))
ttk.Label(row_size, text="Размеры рабочей области:").pack(side="left")

# 7. Длина, ширина
row_lw = ttk.Frame(panel)
row_lw.grid(row=6, column=0, sticky="w")
ttk.Label(row_lw, text="Длина:").pack(side="left", pady=(7, 0))
scale_l = ttk.Entry(row_lw, width=4, font= my_font, justify= "center")
scale_l.insert(0, "10")
scale_l.pack(side="left", pady=(7, 0))
ttk.Label(row_lw, text="Ширина:").pack(side="left", padx=(30, 0), pady=(7, 0))
scale_w = ttk.Entry(row_lw, width=4, font= my_font, justify= "center")
scale_w.insert(0, "10")
scale_w.pack(side="left", pady=(7, 0))

# Кнопки
draw1 = ttk.Button(panel, text="Рисовать", command=draw_choice)
draw1.grid(row=7, column=0, pady=(20, 5), sticky="we", ipady=10)
ttk.Button(panel, text="Сохранить EPS", command=save_eps).grid(row=8, column=0, pady=5, sticky="we", ipady=10)
ttk.Button(panel, text="Сохранить PNG", command=save_png).grid(row=9, column=0, pady=5, sticky="we", ipady=10)

# Фрейм для холста
canvas_frame = Frame(main)
canvas_frame.grid(row=0, column=1, padx=(20, 0), pady= (20,0), sticky="nsew")
canvas_frame.grid_rowconfigure(0, weight=1)
canvas_frame.grid_columnconfigure(0, weight=1)

canvas = Canvas(canvas_frame, width=1525, height=900)
canvas.grid(row=0, column=0, sticky="nsew")

h_scrollbar = ttk.Scrollbar(canvas_frame, orient="horizontal", command=canvas.xview)
v_scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)

h_scrollbar.grid(row=1, column=0, sticky="ew")
v_scrollbar.grid(row=0, column=1, sticky="ns")

canvas.configure(xscrollcommand=h_scrollbar.set, yscrollcommand=v_scrollbar.set)

t = turtle.RawTurtle(canvas)
t.hideturtle()

root.mainloop()