import tkinter as tk
from tkinter import messagebox
import base64

# Definimos os caracteres invisíveis
CHAR_0 = '\u200b'     # Representa o bit 0
CHAR_1 = '\u200c'     # Representa o bit 1
SEPARATOR = '\u200d'  # Separador de caracteres

def processar_ocultar():
    publico = entry_publico.get()
    secreto = entry_secreto.get()
    senha = entry_senha.get()
    
    if not publico or not secreto or not senha:
        messagebox.showwarning("Atenção", "Preencha o Texto Público, o Segredo e a Senha!")
        return

    try:
        # 1. Criptografia XOR (Transforma o texto e a senha em bytes)
        secret_bytes = secreto.encode('utf-8')
        key_bytes = senha.encode('utf-8')
        xored_bytes = bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(secret_bytes)])
        
        # 2. Proteção Base64 (Evita caracteres estranhos que quebram ao copiar)
        b64_str = base64.b64encode(xored_bytes).decode('utf-8')
        
        # 3. Conversão para Binário e Caracteres Invisíveis
        bits_totales = [format(ord(c), '08b').replace('0', CHAR_0).replace('1', CHAR_1) for c in b64_str]
        payload_invisivel = SEPARATOR.join(bits_totales)
        
        # 4. Junta o texto normal com o invisível
        texto_final = publico + payload_invisivel
        
        # 5. COPIAR PARA A ÁREA DE TRANSFERÊNCIA AUTOMATICAMENTE
        root.clipboard_clear()
        root.clipboard_append(texto_final)
        root.update() # Mantém o texto no clipboard do sistema
        
        messagebox.showinfo("Sucesso!", "O texto foi ocultado e COPIADO para a sua área de transferência!\n\nAgora é só dar Ctrl+V (ou Colar) no WhatsApp, Discord, Bloco de Notas, etc.")
        
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {str(e)}")


def processar_revelar():
    # Pega o texto colado na caixa de texto
    texto_com_segredo = text_revelar.get("1.0", tk.END)
    senha = entry_senha_revelar.get()
    
    if not texto_com_segredo.strip() or not senha:
        messagebox.showwarning("Atenção", "Cole o texto com a mensagem oculta e digite a senha!")
        return

    try:
        # 1. Filtra APENAS os caracteres invisíveis (Ignora qualquer ruído)
        data = "".join([c for c in texto_com_segredo if c in [CHAR_0, CHAR_1, SEPARATOR]])
        
        if not data:
            messagebox.showinfo("Resultado", "Não foi encontrado nenhum texto oculto válido aqui.")
            return

        # 2. Separa os blocos e converte de volta para texto Base64
        bloques = data.split(SEPARATOR)
        b64_str_recovered = ""
        for b in bloques:
            if len(b) == 8: # Apenas bytes completos
                binario = b.replace(CHAR_0, '0').replace(CHAR_1, '1')
                b64_str_recovered += chr(int(binario, 2))
                
        # 3. Desfaz o Base64 e a criptografia XOR
        xored_recovered = base64.b64decode(b64_str_recovered)
        key_bytes = senha.encode('utf-8')
        secret_bytes_recovered = bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(xored_recovered)])
        
        # 4. Texto revelado
        secreto = secret_bytes_recovered.decode('utf-8')
        
        entry_resultado.config(state=tk.NORMAL)
        entry_resultado.delete(0, tk.END)
        entry_resultado.insert(0, secreto)
        entry_resultado.config(state=tk.READONLY)
        
    except Exception as e:
        messagebox.showerror("Erro de Decodificação", "Não foi possível revelar o segredo.\n\nA senha pode estar errada ou o texto perdeu pedaços ao ser copiado da fonte original.")


# --- CONFIGURAÇÃO DA JANELA PRINCIPAL (GUI) ---
root = tk.Tk()
root.title("Mensagens Invisíveis - Criptografia Avançada")
root.geometry("450x620")
root.configure(padx=20, pady=10)

# --- SESSÃO 1: OCULTAR ---
frame_ocultar = tk.LabelFrame(root, text=" 🔒 Esconder Mensagem ", padx=10, pady=10)
frame_ocultar.pack(fill="x", pady=10)

tk.Label(frame_ocultar, text="Texto Visível (Ex: Olá tudo bem?):").pack(anchor="w")
entry_publico = tk.Entry(frame_ocultar, width=50)
entry_publico.pack(pady=2)

tk.Label(frame_ocultar, text="O Segredo:").pack(anchor="w", pady=(10, 0))
entry_secreto = tk.Entry(frame_ocultar, width=50)
entry_secreto.pack(pady=2)

tk.Label(frame_ocultar, text="Senha de Proteção:").pack(anchor="w", pady=(10, 0))
entry_senha = tk.Entry(frame_ocultar, width=50, show="*")
entry_senha.pack(pady=2)

btn_ocultar = tk.Button(frame_ocultar, text="Ocultar e COPIAR Texto", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), command=processar_ocultar)
btn_ocultar.pack(pady=15)


# --- SESSÃO 2: REVELAR ---
frame_revelar = tk.LabelFrame(root, text=" 🔓 Revelar Mensagem ", padx=10, pady=10)
frame_revelar.pack(fill="both", expand=True, pady=10)

tk.Label(frame_revelar, text="Cole o texto recebido aqui:").pack(anchor="w")
text_revelar = tk.Text(frame_revelar, height=5, width=48)
text_revelar.pack(pady=5)

tk.Label(frame_revelar, text="Senha para desbloquear:").pack(anchor="w")
entry_senha_revelar = tk.Entry(frame_revelar, width=50, show="*")
entry_senha_revelar.pack(pady=2)

btn_revelar = tk.Button(frame_revelar, text="Descobrir Segredo", bg="#2196F3", fg="white", font=("Arial", 10, "bold"), command=processar_revelar)
btn_revelar.pack(pady=10)

tk.Label(frame_revelar, text="Mensagem Revelada:").pack(anchor="w")
entry_resultado = tk.Entry(frame_revelar, width=50, state="readonly", font=("Arial", 10, "bold"))
entry_resultado.pack(pady=2)

# Inicia o aplicativo
root.mainloop()