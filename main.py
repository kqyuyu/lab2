import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.ttk import *
from docx import Document
from PIL import Image, ImageTk

# Таблица металлоёмкости (из PDF, вариант 10)
metal_data = {
    "Плиты перекрытия ребристые 3×6 и 3×12 м": (3.0, 3.5),
    "Стеновые панели промышленных зданий": (0.8, 1.3),
    "Стеновые панели жилых зданий": (1.1, 1.8),
    "Колонны одноэтажных зданий до 6 м": (1.7, 2.5),
    "Колонны одноэтажных зданий более 6 м": (0.8, 1.1),
    "Балки покрытий, фундаментные балки до 6 м": (1.0, 1.2),
    "Ригели, прогоны до 6 м": (1.8, 2.0),
    "Балки покрытий пролетом 12-18 м": (2.2, 2.5),
    "Фермы стропильные пролетом 12 м": (2.2, 2.2),
    "Фермы стропильные пролетом 18-30 м": (2.0, 2.7),
    "Сваи предварительно напряженные": (1.9, 2.1),
    "Колонны многоэтажных зданий до 6 м": (1.4, 1.7),
    "Колонны многоэтажных зданий более 6 м": (0.6, 0.8),
}


def update_metal_range(event=None):
    product = combo.get()
    if product in metal_data:
        min_m, max_m = metal_data[product]
        scale_metal.config(from_=min_m, to=max_m)
        scale_metal.set((min_m + max_m) / 2)


def calculate():
    try:
        V = float(entry_volume.get())
        M = scale_metal.get()
        Q_bet = float(entry_beton.get())
        Q_sh = float(entry_shield.get())

        Q_form = V * M
        total = Q_form + Q_bet + Q_sh

        result_label.config(text=f"Грузоподъёмность = {total:.2f} т")

        global last_result
        last_result = {"V": V, "M": M, "Q_bet": Q_bet, "Q_sh": Q_sh, "Q_form": Q_form, "total": total}
    except ValueError:
        messagebox.showerror("Ошибка", "Введите числа в поля")


def export():
    if last_result is None:
        messagebox.showwarning("Нет данных", "нажмите")
        return
    doc = Document()
    doc.add_heading("Расчёт грузоподъёмности виброплощадки", level=1)
    doc.add_paragraph(f"Объём изделия: {last_result['V']} м³")
    doc.add_paragraph(f"Удельная металлоёмкость: {last_result['M']} т/м³")
    doc.add_paragraph(f"Масса формы: {last_result['Q_form']:.2f} т")
    doc.add_paragraph(f"Масса бетонной смеси (задана): {last_result['Q_bet']} т")
    doc.add_paragraph(f"Масса пригрузочного щита (задана): {last_result['Q_sh']} т")
    doc.add_paragraph(f"ИТОГО грузоподъёмность: {last_result['total']:.2f} т")
    doc.save("result_vibro.docx")
    messagebox.showinfo("Готово", "Сохранено в result_vibro.docx")


root = tk.Tk()
root.configure(bg="")
root.geometry("550x305")

bg_image = ImageTk.PhotoImage(Image.open("bg.jpg"))
bg_label = tk.Label(root, image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

last_result = None

main = tk.LabelFrame(root, text="Исходные данные")
main.pack(padx=15, pady=15)

tk.Label(main, text="1. Выберите изделие:").grid(row=0, column=0, sticky="w", pady=5)
combo = ttk.Combobox(main, values=list(metal_data.keys()), width=40)
combo.grid(row=0, column=1, pady=5)
combo.bind("<<ComboboxSelected>>", update_metal_range)

tk.Label(main, text="2. Объём изделия V_и (м³):").grid(row=1, column=0, sticky="w", pady=5)
entry_volume = tk.Entry(main, width=15)
entry_volume.grid(row=1, column=1, sticky="w")
entry_volume.insert(0, "2.0")

tk.Label(main, text="3. Удельная металлоёмкость M_уд:").grid(row=2, column=0, sticky="w", pady=5)
scale_metal = tk.Scale(main, from_=0.5, to=3.5, resolution=0.01, orient="horizontal", length=250)
scale_metal.grid(row=2, column=1, sticky="w")

tk.Label(main, text="4. Масса бетонной смеси Q_б (т):").grid(row=3, column=0, sticky="w", pady=5)
entry_beton = tk.Entry(main, width=15)
entry_beton.grid(row=3, column=1, sticky="w")
entry_beton.insert(0, "5.0")

tk.Label(main, text="5. Масса пригрузочного щита Q_ш (т):").grid(row=4, column=0, sticky="w", pady=5)
entry_shield = tk.Entry(main, width=15)
entry_shield.grid(row=4, column=1, sticky="w")
entry_shield.insert(0, "1.0")


btn_frame = Frame(root)
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Рассчитать", command=calculate).pack(side="left", padx=10)
tk.Button(btn_frame, text="Сохранить в Word", command=export).pack(side="left", padx=10)

result_label = tk.Label(root, text="Результат:", font=("Arial", 11, "bold"))
result_label.pack(pady=10)

root.mainloop()