import os
import shutil
import json
import tkinter as tk
from tkinter import filedialog, messagebox

class FileOrganizerLogic:
    def __init__(self):
        try:
            with open('config.json', 'r') as file:
                self.rules = json.load(file)
        except FileNotFoundError:
            messagebox.showerror("Error", "File config.json tidak ditemukan!")
            self.rules = {}

    def organize(self, target_folder):
        if not target_folder or not os.path.exists(target_folder):
            return False, "Path folder tidak valid."
        
        if not self.rules:
            return False, "Aturan klasifikasi kosong atau gagal dimuat."
        
        moved_count = 0
        for filename in os.listdir(target_folder):
            file_path = os.path.join(target_folder, filename)

            if os.path.isdir(file_path):
                continue

            _, ext = os.path.splitext(filename)

            for category, extensions in self.rules.items():
                if ext.lower() in extensions:
                    cat_folder = os.path.join(target_folder, category)

                    if not os.path.exists(cat_folder):
                        os.makedirs(cat_folder)

                    try:
                        shutil.move(file_path, os.path.join(cat_folder, filename))
                        moved_count += 1
                    except Exception:
                        pass
                    break

        return True, f"Berhasil merapikan {moved_count} file!"
    
class OrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Organizer")
        self.root.geometry("400x200")
        self.root.resizable(False, False)
        
        self.logic = FileOrganizerLogic()
        self.selected_folder = tk.StringVar()
        
        tk.Label(root, text="File Organizer", font=("Helvetica", 14, "bold")).pack(pady=10)
        
        self.lbl_path = tk.Label(root, textvariable=self.selected_folder, fg="blue", wraplength=350)
        self.lbl_path.pack(pady=5)
        
        tk.Button(root, text="📂 Pilih Folder Target", command=self.browse_folder, width=20).pack(pady=5)
        
        tk.Button(root, text="⚙️ Organize Now!", command=self.run_organizer, bg="#4CAF50", fg="white", width=20, font=("Helvetica", 10, "bold")).pack(pady=10)

    def browse_folder(self):
        folder = filedialog.askdirectory(title="Pilih folder yang ingin dirapikan")
        if folder:
            self.selected_folder.set(folder)

    def run_organizer(self):
        folder = self.selected_folder.get()
        if not folder:
            messagebox.showwarning("Peringatan", "Harap pilih folder terlebih dahulu!")
            return
        
        success, message = self.logic.organize(folder)
        
        if success:
            messagebox.showinfo("Sukses", message)
        else:
            messagebox.showerror("Error", message)




if __name__ == "__main__":
    root = tk.Tk()
    app = OrganizerApp(root)
    root.mainloop()