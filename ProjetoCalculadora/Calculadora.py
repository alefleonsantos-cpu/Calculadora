import tkinter 

# Valores dos botões da calculadora
button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

# Símbolos da lateral direita (operações)
right_symbols = ["÷", "×", "-", "+", "="]

# Símbolos da parte superior
top_symbols = ["AC", "+/-", "%"]

# Quantidade de linhas e colunas
row_count = len(button_values)      # 5 linhas
column_count = len(button_values[0]) # 4 colunas

# Cores usadas na interface
color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

# Configuração da janela
window = tkinter.Tk()  # Cria a janela
window.title("Calculadora Alef")
window.resizable(False, False)

# Frame principal
frame = tkinter.Frame(window)

# Visor da calculadora
label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 45),
    background=color_black,
    foreground=color_white,
    anchor="e",
    width=column_count
)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

# Criação dos botões
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]

        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 30),
            width=column_count - 1,
            height=1,
            command=lambda value=value: button_clicked(value)
        )

        # Define as cores de acordo com o tipo do botão
        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
        else:
            button.config(foreground=color_white, background=color_dark_gray)

        button.grid(row=row + 1, column=column)

frame.pack()

# Variáveis para armazenar os valores da operação
A = "0"
operator = None
B = None

# Limpa todos os valores
def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None

# Remove casas decimais desnecessárias
def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

# Função chamada ao clicar em qualquer botão
def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, operator

    # Botões de operação
    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    label["text"] = remove_zero_decimal(numA + numB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(numA - numB)
                elif operator == "×":
                    label["text"] = remove_zero_decimal(numA * numB)
                elif operator == "÷":
                    label["text"] = remove_zero_decimal(numA / numB)

                clear_all()

        # Quando clica em +, -, × ou ÷
        elif value in "+-×÷":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"

            operator = value

    # Botões do topo
    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"

        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)

        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)

    # Números e ponto decimal
    else:
        if value == ".":
            if value not in label["text"]:
                label["text"] += value

        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value

# Centraliza a janela na tela
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

# Inicia a aplicação
window.mainloop()
