import tkinter as tk

class KalkulatorGUI:
    def __init__(self, master):
        self.master = master
        master.title("Kalkulator Python GUI")
        
        # Variabel untuk menyimpan input yang ditampilkan
        self.ekspresi = ""
        self.input_text = tk.StringVar()

        # --- Membuat Layar Tampilan (Entry Field) ---
        input_frame = tk.Frame(master, bd=0, relief=tk.RIDGE, bg='lightgray')
        input_frame.pack(side=tk.TOP)

        self.input_field = tk.Entry(input_frame, font=('arial', 20, 'bold'), 
                                    textvariable=self.input_text, width=25, 
                                    bg="#eee", bd=0, justify=tk.RIGHT)
        self.input_field.grid(row=0, column=0, ipady=10, columnspan=4)

        # --- Membuat Tombol ---
        tombol_frame = tk.Frame(master)
        tombol_frame.pack()
        
        # Definisi tombol (teks, baris, kolom)
        tombol = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
            ('C', 5, 0)
        ]

        # Membuat tombol di grid
        for (text, row, col) in tombol:
            self.buat_tombol(text, row, col, tombol_frame)

    def buat_tombol(self, text, row, col, frame):
        """Fungsi pembantu untuk membuat dan menempatkan tombol."""
        if text == '=':
            button = tk.Button(frame, text=text, fg="black", width=10, height=3, bd=0, 
                               bg="#FF9500", cursor="hand2", command=self.hitung)
        elif text == 'C':
            button = tk.Button(frame, text=text, fg="black", width=10, height=3, bd=0, 
                               bg="#FF3B30", cursor="hand2", command=self.bersihkan)
        else:
            button = tk.Button(frame, text=text, fg="black", width=10, height=3, bd=0, 
                               bg="#E0E0E0", cursor="hand2", command=lambda: self.tekan_tombol(text))
        
        button.grid(row=row, column=col, padx=1, pady=1)

    # --- Logika Kalkulator ---

    def tekan_tombol(self, item):
        """Menambahkan teks tombol ke ekspresi."""
        self.ekspresi = self.ekspresi + str(item)
        self.input_text.set(self.ekspresi)

    def bersihkan(self):
        """Mengatur ulang ekspresi."""
        self.ekspresi = ""
        self.input_text.set("")

    def hitung(self):
        """Mengevaluasi ekspresi matematika."""
        try:
            # Menggunakan fungsi eval() untuk mengevaluasi ekspresi string
            hasil = str(eval(self.ekspresi))
            self.input_text.set(hasil)
            self.ekspresi = hasil
        except ZeroDivisionError:
            self.ekspresi = "Error: Pembagian Nol"
            self.input_text.set("Error: Pembagian Nol")
        except Exception:
            self.ekspresi = "Error"
            self.input_text.set("Error")

# --- Menjalankan Aplikasi ---
if __name__ == '__main__':
    root = tk.Tk()
    kalkulator_app = KalkulatorGUI(root)
    root.mainloop()