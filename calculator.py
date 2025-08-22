import tkinter
import math

class Calculator(tkinter.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(0,0)
        self.geometry("450x300")
        self.iconbitmap("ico/calculator.ico")
        
        self.op = None
        self.first_number = 0
        self.error = False  
        self.last_operation = ""
        
        self.create()
        self.locate()
        self.bind_keyboard()
        
    def bind_keyboard(self):
        self.focus_set()
        
        for i in range(10):
            self.bind(str(i), lambda event, num=str(i): self.show_number(num))
        
        self.bind('+', lambda event: self.show_op("+"))
        self.bind('-', lambda event: self.show_op("-"))
        self.bind('*', lambda event: self.show_op("*"))
        self.bind('/', lambda event: self.show_op("÷"))
        self.bind('^', lambda event: self.show_op("^"))
        
        self.bind('.', lambda event: self.show_dot())
        self.bind('<Return>', lambda event: self.equal())
        self.bind('<KP_Enter>', lambda event: self.equal())
        self.bind('=', lambda event: self.equal())
        self.bind('<BackSpace>', lambda event: self.clear_one())
        self.bind('<Delete>', lambda event: self.clear_all())
        self.bind('c', lambda event: self.clear_one())
        self.bind('C', lambda event: self.clear_one())
    
    def format_number(self, num):
        if isinstance(num, (int, float)):
            if num == int(num):
                return str(int(num))
            else:
                return str(num)
        return str(num)
        
    def update_last_operation(self, text):
        self.history_monitor.config(state="normal")
        self.history_monitor.delete(0, tkinter.END)
        self.history_monitor.insert(0, text)
        self.history_monitor.config(state="disabled")
        
    def btn_list(self):
        return [self.btn_0, self.btn_1, self.btn_2, self.btn_3, self.btn_4,self.btn_5, self.btn_6, self.btn_7, self.btn_8, self.btn_9,self.btn_plus, self.btn_min, self.btn_multi, self.btn_div,self.btn_sqrt, self.btn_pow, self.btn_equal, self.btn_dot]
    
    def disable(self):
        btn = self.btn_list()
        for button in btn:
            button.config(state="disabled")
        self.error = True
    
    def enable(self):
        btn = self.btn_list()
        for button in btn:
            button.config(state="normal")
        self.error = False    

    def show_error(self, msg):  
        self.monitor.config(state="normal")
        self.monitor.delete(0, tkinter.END)
        self.monitor.insert(0, msg)
        self.monitor.config(state="disabled")
        self.disable()
        
    def show_number(self, num):
        if self.error:  
            self.clear_all()
            
        self.monitor.config(state="normal")
        data = self.monitor.get()
        self.op_list = ["+", "-", "*", "÷", "^"]

        if data == "0" or data in self.op_list:
            self.monitor.delete(0, tkinter.END)

        if data.startswith("√"):
            self.monitor.delete(0, tkinter.END)

        self.monitor.insert(tkinter.END, num)
        self.monitor.config(state="disabled")

    def show_op(self, op):
        self.monitor.config(state="normal")
        current_value = self.monitor.get()
        
        try:
            if current_value.replace(".", "").replace("-", "").isdigit() or current_value.replace("-", "").replace(".", "").isdigit():
                self.first_number = float(current_value)
                self.op = op
                formatted_num = self.format_number(self.first_number)
                self.update_last_operation(f"{formatted_num} {op}")
                self.monitor.delete(0, tkinter.END)
                self.monitor.insert(0, op)
        except ValueError:
            pass
            
        self.monitor.config(state="disabled")

    def show_sqrt(self):
            
        self.monitor.config(state="normal")
        current_value = self.monitor.get()
        
        try:
            if current_value.replace(".", "").replace("-", "").isdigit():
                self.number = float(current_value)
                if self.number >= 0:
                    result = math.sqrt(self.number)
                    formatted_input = self.format_number(self.number)
                    formatted_result = self.format_number(result)
                    self.update_last_operation(f"√{formatted_input} = {formatted_result}")
                    self.monitor.delete(0, tkinter.END)
                    if result == int(result):
                        self.monitor.insert(0, str(int(result)))
                    else:
                        self.monitor.insert(0, str(result))
                else:
                    self.show_error("Invalid Input")
                    return
        except ValueError:
            self.show_error("Invalid Input")
            return
            
        self.monitor.config(state="disabled")

    def equal(self):
            
        self.monitor.config(state="normal")
        try:
            if self.op:
                current_value = self.monitor.get()
                
                if current_value in ["+", "-", "*", "÷", "^"]:
                    second_number = self.first_number
                else:
                    second_number = float(current_value)
                
                formatted_first = self.format_number(self.first_number)
                formatted_second = self.format_number(second_number)
                
                if self.op == "+":
                    result = self.first_number + second_number
                elif self.op == "-":
                    result = self.first_number - second_number
                elif self.op == "*":
                    result = self.first_number * second_number
                elif self.op == "÷":
                    if second_number == 0:
                        self.show_error("Cannot divide by zero")
                        return
                    result = self.first_number / second_number
                elif self.op == "^":
                    result = self.first_number ** second_number
                
                formatted_result = self.format_number(result)
                self.update_last_operation(f"{formatted_first} {self.op} {formatted_second} = {formatted_result}")
                
                self.monitor.delete(0, tkinter.END)
                if result == int(result):
                    self.monitor.insert(0, str(int(result)))
                else:
                    self.monitor.insert(0, str(result))
                
                self.op = None
                self.first_number = result
            
        except Exception as e:
            self.show_error("Error")
            return
            
        self.monitor.config(state="disabled")

    def clear_all(self):
        self.enable()
        self.monitor.config(state="normal")
        self.monitor.delete(0, tkinter.END)
        self.monitor.insert(0, "0")
        self.op = None
        self.first_number = 0
        self.monitor.config(state="disabled")
        self.update_last_operation("")

    def clear_one(self):
        self.enable()
        self.monitor.config(state="normal")
        data = self.monitor.get()
        
        if len(data) <= 1 or data in ["+", "-", "*", "÷", "^", "Error", "Cannot divide by zero", "Invalid Input"]:
            self.monitor.delete(0, tkinter.END)
            self.monitor.insert(0, "0")
        else:
            self.monitor.delete(len(data)-1, tkinter.END)
            
        self.monitor.config(state="disabled")

    def show_dot(self):
            
        self.monitor.config(state="normal")
        data = self.monitor.get()
        op_list = ["+", "-", "*", "÷", "^"]
        
        if data == "" or data in op_list:
            self.monitor.delete(0, tkinter.END)
            self.monitor.insert(0, "0.")
        elif "." not in data and (data.replace(".", "").replace("-", "").isdigit()):
            self.monitor.insert(tkinter.END, ".")

        self.monitor.config(state="disabled")
        
    def create(self):
        num_bg = "#00b4d8"
        num_abg = "#0077b6"
        num_fg = "#000"
        num_afg = "#fff"

        op_bg = "#fca311"
        op_abg = "#fb8500"

        eq_bg = "#e63946"
        eq_abg = "#c1121f"

        font = ("Arial", 12)
        
        self.history_monitor = tkinter.Entry(self, state="normal", width=35,disabledforeground="#666",font=("Arial", 10),border=0, bg="#f0f0f0", relief="flat",justify="right")
        self.history_monitor.config(state="disabled")
        
        self.monitor = tkinter.Entry(self, state="normal", width=35,disabledforeground="#000", font=("Arial", 16),border=0, bg="white", relief="solid", bd=2,justify="right")
        self.monitor.insert(0, "0")
        self.monitor.config(state="disabled")
        
        self.btn_0 = tkinter.Button(self, text="0", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("0"))
        self.btn_1 = tkinter.Button(self, text="1", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("1"))
        self.btn_2 = tkinter.Button(self, text="2", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("2"))
        self.btn_3 = tkinter.Button(self, text="3", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("3"))
        self.btn_4 = tkinter.Button(self, text="4", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("4"))
        self.btn_5 = tkinter.Button(self, text="5", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("5"))
        self.btn_6 = tkinter.Button(self, text="6", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("6"))
        self.btn_7 = tkinter.Button(self, text="7", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("7"))
        self.btn_8 = tkinter.Button(self, text="8", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("8"))
        self.btn_9 = tkinter.Button(self, text="9", font=font, bg=num_bg, cursor="hand2",activebackground=num_abg, fg=num_fg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_number("9"))

        self.btn_plus = tkinter.Button(self, text="+", font=font, fg=num_afg, bg=op_bg,cursor="hand2", activebackground=op_abg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_op("+"))
        self.btn_min = tkinter.Button(self, text="-", font=font, fg=num_afg, bg=op_bg,cursor="hand2", activebackground=op_abg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_op("-"))
        self.btn_multi = tkinter.Button(self, text="*", font=font, fg=num_afg, bg=op_bg,cursor="hand2", activebackground=op_abg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_op("*"))
        self.btn_div = tkinter.Button(self, text="÷", font=font, fg=num_afg, bg=op_bg,cursor="hand2", activebackground=op_abg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_op("÷"))
        self.btn_sqrt = tkinter.Button(self, text="√", font=font, fg=num_afg, bg=op_bg,cursor="hand2", activebackground=op_abg, activeforeground=num_afg,padx=10, pady=5, command=self.show_sqrt)
        self.btn_pow = tkinter.Button(self, text="x²", font=font, fg=num_afg, bg=op_bg,cursor="hand2", activebackground=op_abg, activeforeground=num_afg,padx=10, pady=5, command=lambda: self.show_op("^"))
        self.btn_equal = tkinter.Button(self, text="=", font=font, fg=num_afg, bg=eq_bg,cursor="hand2", activebackground=eq_abg, activeforeground=num_afg,padx=10, pady=5, command=self.equal)
        self.btn_dot = tkinter.Button(self, text=".", font=font, fg=num_afg, bg=op_bg,cursor="hand2", activebackground=op_abg, activeforeground=num_afg,padx=10, pady=5, command=self.show_dot)
        self.btn_c = tkinter.Button(self, text="C", font=font, fg=num_afg, bg=eq_bg,cursor="hand2", activebackground=eq_abg, activeforeground=num_afg,padx=10, pady=5, command=self.clear_one)
        self.btn_ca = tkinter.Button(self, text="CA", font=font, fg=num_afg, bg=eq_bg,cursor="hand2", activebackground=eq_abg, activeforeground=num_afg,padx=10, pady=5, command=self.clear_all)

    def locate(self):
        for i in range(5):
            self.grid_columnconfigure(i, weight=1)
        for i in range(6):
            self.grid_rowconfigure(i, weight=1)
        
        self.history_monitor.grid(row=0, column=0, columnspan=5, sticky="ew", padx=5, pady=(5, 0))
        self.monitor.grid(row=1, column=0, columnspan=5, sticky="ew", padx=5, pady=(0, 5))

        self.btn_7.grid(row=2, column=0, sticky="nsew", padx=1, pady=1)
        self.btn_8.grid(row=2, column=1, sticky="nsew", padx=1, pady=1)
        self.btn_9.grid(row=2, column=2, sticky="nsew", padx=1, pady=1)
        self.btn_c.grid(row=2, column=3, sticky="nsew", padx=1, pady=1)
        self.btn_ca.grid(row=2, column=4, sticky="nsew", padx=1, pady=1)
        
        self.btn_4.grid(row=3, column=0, sticky="nsew", padx=1, pady=1)
        self.btn_5.grid(row=3, column=1, sticky="nsew", padx=1, pady=1)
        self.btn_6.grid(row=3, column=2, sticky="nsew", padx=1, pady=1)
        self.btn_plus.grid(row=3, column=3, sticky="nsew", padx=1, pady=1)
        self.btn_min.grid(row=3, column=4, sticky="nsew", padx=1, pady=1)
        
        self.btn_1.grid(row=4, column=0, sticky="nsew", padx=1, pady=1)
        self.btn_2.grid(row=4, column=1, sticky="nsew", padx=1, pady=1)
        self.btn_3.grid(row=4, column=2, sticky="nsew", padx=1, pady=1)
        self.btn_multi.grid(row=4, column=3, sticky="nsew", padx=1, pady=1)
        self.btn_div.grid(row=4, column=4, sticky="nsew", padx=1, pady=1)
        
        self.btn_dot.grid(row=5, column=0, sticky="nsew", padx=1, pady=1)
        self.btn_0.grid(row=5, column=1, sticky="nsew", padx=1, pady=1)
        self.btn_equal.grid(row=5, column=2, sticky="nsew", padx=1, pady=1)
        self.btn_pow.grid(row=5, column=3, sticky="nsew", padx=1, pady=1)
        self.btn_sqrt.grid(row=5, column=4, sticky="nsew", padx=1, pady=1)
    
    def show(self):
        self.mainloop()

if __name__ == "__main__":
    test = Calculator()
    test.show()