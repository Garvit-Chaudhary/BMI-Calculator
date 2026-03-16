import customtkinter as ctk

App_color = "#ff7300"
Frame_label_color = "white"
Button_text_color = 'red'
Button_color = "gray"
Button_hcolor = "purple"
UnitSwitcher_color = "black"

class App(ctk.CTk):
    def __init__(self):
        super().__init__(fg_color=App_color)  #'#0ea8b8'
        self.title("BMI APP")
        self.geometry("400x400")
        self.resizable(False, False)
        
        self.columnconfigure(0, weight=1)
        self.rowconfigure((0,1,2,3), weight=1, uniform="a")

        self.Height_int = ctk.IntVar(value=170)
        self.Weight_float = ctk.DoubleVar(value=68)
        self.bmi_string = ctk.StringVar()
        self.Update_bmi()

        self.Height_int.trace('w', self.Update_bmi)
        self.Weight_float.trace('w', self.Update_bmi)

        ResultText(self, self.bmi_string)
        WeightInput(self, self.Weight_float)
        HeightInput(self, self.Height_int)
        UnitSwitcher(self)

        self.mainloop()
    
    def Update_bmi(self, *args):
        Height_meter = self.Height_int.get() /100
        Weight_kg = self.Weight_float.get()
        bmi_result = round(Weight_kg / Height_meter ** 2,2)
        # print(Weight_kg, Height_meter**2)
        # print(bmi_result)
        self.bmi_string.set(bmi_result)
    
class ResultText(ctk.CTkLabel):
    def __init__(self, parent, bmi_string):
        font = ctk.CTkFont(family='calibri', size=150)
        super().__init__(master = parent, text=22.2, font=font, text_color=Frame_label_color, textvariable=bmi_string)
        self.grid(row=0, column=0, rowspan=2, sticky="nsew")

class WeightInput(ctk.CTkFrame):
    def __init__(self, parent, Weight_float):
        super().__init__(master=parent, fg_color=Frame_label_color)
        self.Weight_float = Weight_float
        self.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=2, uniform="b")
        self.columnconfigure(1, weight=1, uniform="b")
        self.columnconfigure(2, weight=3, uniform="b")
        self.columnconfigure(3, weight=1, uniform="b")
        self.columnconfigure(4, weight=2, uniform="b")
        
        self.weight_label = ctk.StringVar()
        self.Update_weight()
        font = ctk.CTkFont(family='calibri', size=30)
        label = ctk.CTkLabel(master=self, textvariable=self.weight_label, text_color="black", font=font)
        label.grid(row=0, column=2, sticky="nsew")

        minus_button = ctk.CTkButton(master=self, command=lambda: self.Update_weight(('minus', 'large')), text="-", text_color=Button_text_color, corner_radius=5, fg_color=Button_color,hover_color=Button_hcolor)
        minus_button.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        plus_button = ctk.CTkButton(master=self, command=lambda: self.Update_weight(('plus', 'large')), text="+", text_color=Button_text_color, corner_radius=5, fg_color=Button_color, hover_color=Button_hcolor)
        plus_button.grid(row=0, column=4, sticky='nsew', padx=10, pady=10)

        small_minus_button = ctk.CTkButton(master=self, command=lambda: self.Update_weight(('minus', 'small')), text="-", text_color=Button_text_color, corner_radius=5, fg_color=Button_color,hover_color=Button_hcolor)
        small_minus_button.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

        small_plus_button = ctk.CTkButton(master=self, command=lambda: self.Update_weight(('plus', 'small')), text="+", text_color=Button_text_color, corner_radius=5, fg_color=Button_color, hover_color=Button_hcolor)
        small_plus_button.grid(row=0, column=3, sticky='ew', padx=5, pady=5)

    def Update_weight(self, info=None):
        if info:
            if info[1] == 'large':
                amount = 1
            else:
                amount = 0.1
            if info[0] == 'minus':
                self.Weight_float.set(self.Weight_float.get() - amount)
            else:
                self.Weight_float.set(self.Weight_float.get() + amount)
        
        self.weight_label.set(f"{round(self.Weight_float.get(),1)}kg")
        # print(amount)
        # print(self.Weight_float.get())

class HeightInput(ctk.CTkFrame):
    def __init__(self, parent, Height_int):
        super().__init__(master=parent, fg_color=Frame_label_color)
        self.grid(row=3, column=0, sticky="nsew", padx=10, pady=10)

        slider = ctk.CTkSlider(master=self, command=self.Update_string, variable=Height_int, from_=100, to=250)
        slider.pack(side="left", expand=True, fill="x", padx=10, pady=10)

        self.output_string = ctk.StringVar()
        self.Update_string(Height_int.get())
        font = ctk.CTkFont(family='calibri', size=26,)
        output_label = ctk.CTkLabel(master=self, textvariable=self.output_string, font=font, text_color="black")
        output_label.pack(side="left", padx=5, pady=10)
    
    def Update_string(self, amount):
        # print(amount)
        amount_string = int(amount)
        meter = amount_string/100
        self.output_string.set(f"{meter}m")

class UnitSwitcher(ctk.CTkLabel):
    def __init__(self, parent):
        super().__init__(master=parent, text="metric", text_color=UnitSwitcher_color, font=ctk.CTkFont(family='calibri', size=22))
        self.place(relx=0.98, rely=0.01, anchor="ne")
if __name__ == '__main__':
    App()