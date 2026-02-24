import tkinter as tk
from tkinter import messagebox
import base64

# Configuración técnica de caracteres invisibles
CHAR_0, CHAR_1, SEPARATOR = '\u200b', '\u200c', '\u200d'

def processar_ocultar():
    publico = entry_publico.get()
    secreto = entry_secreto.get()
    if not publico or not secreto:
        messagebox.showwarning("Aviso", "Escribe el texto público y el secreto")
        return
    try:
        b64_str = base64.b64encode(secreto.encode('utf-8')).decode('utf-8')
        bits_totales = [format(ord(c), '08b').replace('0', CHAR_0).replace('1', CHAR_1) for c in b64_str]
        payload = SEPARATOR.join(bits_totales)
        
        resultado = publico + payload
        root.clipboard_clear()
        root.clipboard_append(resultado)
        root.update()
        messagebox.showinfo("Hacker Mode", "¡Mensaje copiado al portapapeles!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def processar_revelar():
    raw_text = text_revelar.get("1.0", tk.END)
    try:
        data = "".join([c for c in raw_text if c in [CHAR_0, CHAR_1, SEPARATOR]])
        bloques = data.split(SEPARATOR)
        b64_recuperado = ""
        for b in bloques:
            if len(b) == 8:
                binario = b.replace(CHAR_0, '0').replace(CHAR_1, '1')
                b64_recuperado += chr(int(binario, 2))
        
        secreto = base64.b64decode(b64_recuperado).decode('utf-8')
        lbl_resultado.config(text=f"SECRET REVEALED: {secreto}", fg="#00FF00")
    except:
        lbl_resultado.config(text="ERROR: Bits corruptos o incompletos", fg="red")

# --- INTERFAZ CORREGIDA ---
root = tk.Tk()
root.title("HACKER STEGANO v2.2")
root.geometry("500x550")
root.configure(bg="#0a0a0a")

# Definimos estilos sin incluir 'font' para evitar duplicados
style_label = {"bg": "#0a0a0a", "fg": "#00FF00"}
style_input = {
    "bg": "#0a0a0a", 
    "fg": "#00FF00", 
    "insertbackground": "#00FF00", 
    "highlightthickness": 1, 
    "highlightcolor": "#00FF00",
    "font": ("Courier", 10)
}

tk.Label(root, text="--- HACKER ENCODER ---", **style_label, font=("Courier", 12, "bold")).pack(pady=10)

tk.Label(root, text="Texto Público:", **style_label, font=("Courier", 10)).pack()
entry_publico = tk.Entry(root, width=50, **style_input)
entry_publico.pack(pady=5)

tk.Label(root, text="Mensaje Secreto:", **style_label, font=("Courier", 10)).pack(pady=(10,0))
entry_secreto = tk.Entry(root, width=50, **style_input)
entry_secreto.pack(pady=5)

tk.Button(root, text="OCULTAR Y COPIAR", bg="#003300", fg="#00FF00", activebackground="#00FF00", font=("Courier", 10, "bold"), command=processar_ocultar).pack(pady=15)

tk.Label(root, text="--- HACKER DECODER ---", **style_label, font=("Courier", 12, "bold")).pack(pady=10)
text_revelar = tk.Text(root, height=5, width=50, **style_input)
text_revelar.pack(pady=5)

tk.Button(root, text="REVELAR SECRETO", bg="#003300", fg="#00FF00", activebackground="#00FF00", font=("Courier", 10, "bold"), command=processar_revelar).pack(pady=10)

# Aquí ya no hay duplicados de font
lbl_resultado = tk.Label(root, text="Esperando datos...", **style_label, font=("Courier", 11, "bold"))
lbl_resultado.pack(pady=10)

root.mainloop()