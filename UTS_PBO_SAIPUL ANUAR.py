import tkinter as tk

class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulator GUI")
        self.root.geometry("300x400")
        self.root.configure(bg='lightgray')

        self.expression = ""
        self.display = ""
        self.input_text = tk.StringVar()

        # Entry display
        input_frame = tk.Frame(self.root, bd=2, relief="ridge", bg='white')
        input_frame.pack(side="top", fill="both")

        input_field = tk.Entry(
            input_frame, textvariable=self.input_text,
            font=("Arial", 18), bd=5, relief="groove", justify="right", bg='white'
        )
        input_field.pack(fill="both", ipadx=8, ipady=15)

        # Tombol
        btns_frame = tk.Frame(self.root, bg='lightgray')
        btns_frame.pack()

        buttons = [
            ("7","8","9","÷"),
            ("4","5","6","x"),
            ("1","2","3","-"),
            ("⌫","0","=","+"),
        ]

        for row in buttons:
            row_frame = tk.Frame(btns_frame, bg='lightgray')
            row_frame.pack(fill="both", expand=True)
            for btn in row:
                if btn.isdigit():
                    bg_color = 'blue'
                    fg_color = 'white'
                elif btn in ['+', '-', 'x', '÷']:
                    bg_color = 'yellow'
                    fg_color = 'black'
                elif btn == 'C':
                    bg_color = 'red'
                    fg_color = 'white'
                elif btn == '=':
                    bg_color = 'green'
                    fg_color = 'white'
                button = tk.Button(
                    row_frame, text=btn, font=("Arial", 16),
                    width=5, height=2, bg=bg_color, fg=fg_color,
                    activebackground=bg_color,
                    command=lambda b=btn: self.button_click(b)
                )
                button.pack(side="left", fill="both", expand=True)

    def button_click(self, value):
        if value == "⌫":
            if self.display:
                last_char = self.display[-1]
                self.display = self.display[:-1]
                if last_char == 'x':
                    self.expression = self.expression[:-1]
                elif last_char == '÷':
                    self.expression = self.expression[:-1]
                else:
                    self.expression = self.expression[:-1]
                self.input_text.set(self.display)
        elif value == "=":
            try:
                result = str(eval(self.expression))
                self.input_text.set(result)
                self.display = result
                self.expression = result
            except:
                self.input_text.set("Error")
                self.display = "Error"
                self.expression = ""
        else:
            self.display += value
            if value == 'x':
                self.expression += '*'
            elif value == '÷':
                self.expression += '/'
            else:
                self.expression += value
            self.input_text.set(self.display)


# Main program
root = tk.Tk()
calc = CalculatorGUI(root)
root.mainloop()