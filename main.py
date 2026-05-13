import tkinter as tk
from tkinter import messagebox
import csv
import os
import random
import string

from crypto_utils import encrypt_text, decrypt_text, encrypt_file, decrypt_file

DATA_FILE = "password_data.csv"

def create_file_if_not_exists():
    # Comprueba si el archivo CSV existe
    if not os.path.exists(DATA_FILE):
        # Si no existe, lo crea con los encabezados necesarios
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Title", "EncryptedPassword", "URL", "Notes"])

def load_data():
    # Crea una lista vacía para guardar las entradas
    entries = []

    # Abre el archivo CSV en modo lectura
    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        # Recorre cada fila del archivo
        for row in reader:
            entries.append(row)

    # Devuelve todas las entradas
    return entries

def save_data(entries):
    # Abre el archivo CSV en modo escritura
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["Title", "EncryptedPassword", "URL", "Notes"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        # Escribe los encabezados
        writer.writeheader()

        # Escribe todas las entradas
        writer.writerows(entries)

def add_entry():
    # Obtiene los valores introducidos por el usuario
    title = title_entry.get()
    password = password_entry.get()
    url = url_entry.get()
    notes = notes_entry.get()

    # Comprueba que título y contraseña no estén vacíos
    if title == "" or password == "":
        messagebox.showerror("Error", "Title and password are required.")
        return

    # Carga las entradas existentes
    entries = load_data()

    # Comprueba si ya existe una entrada con ese título
    for entry in entries:
        if entry["Title"].lower() == title.lower():
            messagebox.showerror("Error", "An entry with this title already exists.")
            return

    # Cifra la contraseña antes de guardarla
    encrypted_password = encrypt_text(password)

    # Crea una nueva entrada
    new_entry = {
        "Title": title,
        "EncryptedPassword": encrypted_password,
        "URL": url,
        "Notes": notes
    }

    # Añade la nueva entrada a la lista
    entries.append(new_entry)

    # Guarda los datos actualizados
    save_data(entries)

    # Limpia los campos de texto
    clear_fields()

    messagebox.showinfo("Success", "Password entry added successfully.")

def search_entry():
    # Obtiene el título que se quiere buscar
    title = title_entry.get()

    # Comprueba que el título no esté vacío
    if title == "":
        messagebox.showerror("Error", "Enter a title to search.")
        return

    # Carga todas las entradas
    entries = load_data()

    # Busca la entrada por título
    for entry in entries:
        if entry["Title"].lower() == title.lower():
            # Muestra URL y notas, pero NO muestra la contraseña directamente
            url_entry.delete(0, tk.END)
            url_entry.insert(0, entry["URL"])

            notes_entry.delete(0, tk.END)
            notes_entry.insert(0, entry["Notes"])

            password_entry.delete(0, tk.END)
            password_entry.insert(0, "********")

            messagebox.showinfo("Found", "Entry found. Password is hidden.")
            return

    messagebox.showwarning("Not found", "No entry found with this title.")

def reveal_password():
    # Obtiene el título actual
    title = title_entry.get()

    # Comprueba que haya un título
    if title == "":
        messagebox.showerror("Error", "Enter a title first.")
        return

    # Carga todas las entradas
    entries = load_data()

    # Busca la entrada
    for entry in entries:
        if entry["Title"].lower() == title.lower():
            # Descifra la contraseña solamente cuando el usuario lo pide
            decrypted_password = decrypt_text(entry["EncryptedPassword"])

            password_entry.delete(0, tk.END)
            password_entry.insert(0, decrypted_password)

            messagebox.showinfo("Password revealed", "Password has been revealed.")
            return

    messagebox.showwarning("Not found", "No entry found with this title.")

def update_entry():
    # Obtiene los datos escritos por el usuario
    title = title_entry.get()
    new_password = password_entry.get()
    new_url = url_entry.get()
    new_notes = notes_entry.get()

    # Comprueba que haya título
    if title == "":
        messagebox.showerror("Error", "Enter a title to update.")
        return

    # Comprueba que la contraseña no esté vacía ni sea el valor oculto
    if new_password == "" or new_password == "********":
        messagebox.showerror("Error", "Enter a new password before updating.")
        return

    # Carga todas las entradas
    entries = load_data()

    # Busca la entrada y la actualiza
    for entry in entries:
        if entry["Title"].lower() == title.lower():
            entry["EncryptedPassword"] = encrypt_text(new_password)
            entry["URL"] = new_url
            entry["Notes"] = new_notes

            save_data(entries)
            clear_fields()

            messagebox.showinfo("Success", "Entry updated successfully.")
            return

    messagebox.showwarning("Not found", "No entry found with this title.")

def delete_entry():
    # Obtiene el título a eliminar
    title = title_entry.get()

    # Comprueba que haya título
    if title == "":
        messagebox.showerror("Error", "Enter a title to delete.")
        return

    # Carga todas las entradas
    entries = load_data()

    # Crea una nueva lista sin la entrada eliminada
    new_entries = [
        entry for entry in entries
        if entry["Title"].lower() != title.lower()
    ]

    # Si el tamaño no cambia, significa que no se encontró
    if len(entries) == len(new_entries):
        messagebox.showwarning("Not found", "No entry found with this title.")
        return

    # Guarda la lista actualizada
    save_data(new_entries)

    # Limpia los campos
    clear_fields()

    messagebox.showinfo("Success", "Entry deleted successfully.")

def generate_password():
    # Define los caracteres que se pueden usar
    characters = string.ascii_letters + string.digits + string.punctuation

    # Genera una contraseña aleatoria de 12 caracteres
    generated = "".join(random.choice(characters) for _ in range(12))

    # Inserta la contraseña generada en el campo password
    password_entry.delete(0, tk.END)
    password_entry.insert(0, generated)

def copy_password():
    # Obtiene la contraseña visible
    password = password_entry.get()

    # Comprueba que haya una contraseña real
    if password == "" or password == "********":
        messagebox.showerror("Error", "Reveal or enter a password first.")
        return

    # Copia la contraseña al portapapeles
    root.clipboard_clear()
    root.clipboard_append(password)

    messagebox.showinfo("Copied", "Password copied to clipboard.")

def clear_fields():
    # Borra el campo title
    title_entry.delete(0, tk.END)

    # Borra el campo password
    password_entry.delete(0, tk.END)

    # Borra el campo URL
    url_entry.delete(0, tk.END)

    # Borra el campo notes
    notes_entry.delete(0, tk.END)

def on_close():
    # Cifra el archivo completo antes de cerrar la aplicación
    encrypt_file(DATA_FILE)

    # Cierra la ventana
    root.destroy()

# Crea el archivo CSV si no existe
create_file_if_not_exists()

# Descifra el archivo al iniciar la aplicación
decrypt_file(DATA_FILE)

# Vuelve a asegurarse de que el archivo existe
create_file_if_not_exists()

# Crea la ventana principal
root = tk.Tk()

# Título de la ventana
root.title("Password Manager")

# Tamaño de la ventana
root.geometry("500x420")

# Detecta cuando el usuario cierra la ventana
root.protocol("WM_DELETE_WINDOW", on_close)

# Etiqueta y campo para Title
tk.Label(root, text="Title").pack()
title_entry = tk.Entry(root, width=50)
title_entry.pack()

# Etiqueta y campo para Password
tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, width=50)
password_entry.pack()

# Etiqueta y campo para URL/Application
tk.Label(root, text="URL or Application").pack()
url_entry = tk.Entry(root, width=50)
url_entry.pack()

# Etiqueta y campo para Notes
tk.Label(root, text="Notes").pack()
notes_entry = tk.Entry(root, width=50)
notes_entry.pack()

# Espacio visual
tk.Label(root, text="").pack()

# Botón para añadir una entrada
tk.Button(root, text="Add Password", width=25, command=add_entry).pack(pady=2)

# Botón para buscar una entrada
tk.Button(root, text="Search by Title", width=25, command=search_entry).pack(pady=2)

# Botón para revelar la contraseña
tk.Button(root, text="Reveal Password", width=25, command=reveal_password).pack(pady=2)

# Botón para actualizar una entrada
tk.Button(root, text="Update Password", width=25, command=update_entry).pack(pady=2)

# Botón para eliminar una entrada
tk.Button(root, text="Delete Entry", width=25, command=delete_entry).pack(pady=2)

# Botón para generar contraseña aleatoria
tk.Button(root, text="Generate Random Password", width=25, command=generate_password).pack(pady=2)

# Botón para copiar contraseña
tk.Button(root, text="Copy Password", width=25, command=copy_password).pack(pady=2)

# Botón para limpiar campos
tk.Button(root, text="Clear Fields", width=25, command=clear_fields).pack(pady=2)

# Botón para salir de la aplicación
tk.Button(root, text="Exit", width=25, command=on_close).pack(pady=2)

# Mantiene abierta la ventana
root.mainloop()