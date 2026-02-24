import tkinter as tk
from tkinter import messagebox
import base64

# Caracteres invisíveis
CHAR_0 = '\u200b'     
CHAR_1 = '\u200c'     
SEPARATOR = '\u200d'  

def processar_ocultar():
    publico = entry_publico.get()
    secreto = entry_secreto.get()
    
    if not publico or not secreto:
        messagebox.showwarning("Atenção", "Preencha o Texto Público e o Segredo!")
        return

    try:
        # 1. Transformar em Base64 (apenas para estabilidade dos dados)
        b64_str = base64.b64encode(secreto.encode('utf-8')).decode('utf-8')
        
        # 2. Converter para Binário Invisível
        bits_totales = [format(ord(c), '08b').replace('0', CHAR_0).replace('1', CHAR_1) for c in b64_str]
        payload_invisivel = SEPARATOR.join(bits_totales)
        
        # 3. Gerar resultado e copiar
        texto_final = publico + payload_invisivel
        root.clipboard_clear()
        root.clipboard_append(texto_final)
        root.update()
        
        messagebox.showinfo("Sucesso!", "Texto ocultado e COPIADO!")
        
    except Exception as e:
        messagebox.showerror("Erro", str(e))

def processar_revelar():
    texto_com_segredo = text_revelar.get("1.0", tk.END)
    
    try:
        # 1. FILTRO TOTAL: Solo permitimos nuestros 3 caracteres especiales
        data = "".join([c for c in texto_com_segredo if c in [CHAR_0, CHAR_1, SEPARATOR]])
        
        # 2. VALIDACIÓN: Cada letra DEBE tener 8 bits. 
        # Si sobran bits al final, los ignoramos para evitar errores.
        bloques = data.split(SEPARATOR)
        b64_str_recovered = ""
        
        for b in bloques:
            if len(b) == 8: # Solo procesa si el bloque está completo
                binario = b.replace(CHAR_0, '0').replace(CHAR_1, '1')
                b64_str_recovered += chr(int(binario, 2))
        
        # 3. DECODIFICAR
        secreto = base64.b64decode(b64_str_recovered).decode('utf-8')
        
        # Mostrar resultado
        entry_resultado.config(state=tk.NORMAL)
        entry_resultado.delete(0, tk.END)
        entry_resultado.insert(0, secreto)
        entry_resultado.config(state=tk.READONLY)
        
    except Exception:
        messagebox.showerror("Error de Hacker", "Los bits están corruptos o incompletos. ¡Intenta copiar todo el bloque de nuevo!")

# --- GUI ---
root = tk.Tk()
root.title("Ocultador Simples (Sem Senha)")
root.geometry("450x500")

# Seção Ocultar
tk.Label(root, text="Texto Visível:").pack(pady=(10,0))
entry_publico = tk.Entry(root, width=50)
entry_publico.pack()

tk.Label(root, text="Mensagem Secreta:").pack(pady=(10,0))
entry_secreto = tk.Entry(root, width=50)
entry_secreto.pack()

btn_ocultar = tk.Button(root, text="Ocultar e COPIAR", bg="#4CAF50", fg="white", command=processar_ocultar)
btn_ocultar.pack(pady=15)

# Seção Revelar
tk.Label(root, text="Cole o texto aqui para revelar:").pack()
text_revelar = tk.Text(root, height=5, width=48)
text_revelar.pack(pady=5)

btn_revelar = tk.Button(root, text="Revelar Agora", bg="#2196F3", fg="white", command=processar_revelar)
btn_revelar.pack(pady=10)

entry_resultado = tk.Entry(root, width=50, state="readonly")
entry_resultado.pack()

root.mainloop()