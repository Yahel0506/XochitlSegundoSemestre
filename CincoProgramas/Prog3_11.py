# Programa 3
# Enunciado: Realizar un programa que reproduzca una canción (con IA).
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

# main.py
import tkinter as tk
from tkinter import filedialog, messagebox
from importlib import import_module
from pathlib import Path

try:
    pygame = import_module("pygame")
except ModuleNotFoundError as exc:
    raise SystemExit(
        "No se encontro 'pygame'. Instala la dependencia con: python3 -m pip install pygame-ce"
    ) from exc

# Inicializar pygame mixer
pygame.mixer.init()

class MusicPlayer(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Reproductor simple (Tkinter + Pygame)")
        self.geometry("420x180")
        self.resizable(False, False)

        self.current_file = None

        # Etiqueta archivo
        self.label = tk.Label(self, text="Archivo: (ninguno)", anchor="w")
        self.label.pack(fill="x", padx=10, pady=(10, 4))

        # Botones
        frame = tk.Frame(self)
        frame.pack(padx=10, pady=4)

        btn_load = tk.Button(frame, text="Cargar", width=10, command=self.load_file)
        btn_play = tk.Button(frame, text="Reproducir", width=10, command=self.play_music)
        btn_pause = tk.Button(frame, text="Pausar", width=10, command=self.pause_music)
        btn_resume = tk.Button(frame, text="Reanudar", width=10, command=self.resume_music)
        btn_stop = tk.Button(frame, text="Detener", width=10, command=self.stop_music)

        btn_load.grid(row=0, column=0, padx=4, pady=4)
        btn_play.grid(row=0, column=1, padx=4, pady=4)
        btn_pause.grid(row=0, column=2, padx=4, pady=4)
        btn_resume.grid(row=0, column=3, padx=4, pady=4)
        btn_stop.grid(row=0, column=4, padx=4, pady=4)

        # Control de volumen
        vol_frame = tk.Frame(self)
        vol_frame.pack(fill="x", padx=10, pady=(6,10))
        tk.Label(vol_frame, text="Volumen:").pack(side="left")
        self.volume_var = tk.DoubleVar(value=70)  # 0-100
        vol_slider = tk.Scale(vol_frame, from_=0, to=100, orient="horizontal",
                              variable=self.volume_var, command=self.change_volume, length=260)
        vol_slider.pack(side="left", padx=(8,0))

        # Estado
        self.status = tk.Label(self, text="Estado: detenido", anchor="w")
        self.status.pack(fill="x", padx=10)

        # Ajustar volumen inicial
        pygame.mixer.music.set_volume(self.volume_var.get() / 100.0)

    def load_file(self):
        filetypes = [("Audio files", "*.mp3 *.wav *.ogg *.flac"), ("All files", "*.*")]
        path = filedialog.askopenfilename(title="Selecciona un archivo de audio", filetypes=filetypes)
        if not path:
            return
        self.current_file = Path(path)
        self.label.config(text=f"Archivo: {self.current_file.name}")
        self.status.config(text="Estado: archivo cargado")
        try:
            # Cargar la música (no la reproduce aún)
            pygame.mixer.music.load(str(self.current_file))
        except Exception as e:
            messagebox.showerror("Error al cargar", f"No se pudo cargar el archivo:\n{e}")
            self.current_file = None
            self.label.config(text="Archivo: (ninguno)")
            self.status.config(text="Estado: error")

    def play_music(self):
        if not self.current_file:
            messagebox.showinfo("Sin archivo", "Carga primero un archivo de audio (.mp3, .wav...)")
            return
        try:
            # Si está pausado, usar unpause. Para forzar reinicio, stop() + play()
            pygame.mixer.music.play()
            self.status.config(text=f"Estado: reproduciendo — {self.current_file.name}")
        except Exception as e:
            messagebox.showerror("Error reproducción", f"No se pudo reproducir:\n{e}")
            self.status.config(text="Estado: error reproducción")

    def pause_music(self):
        try:
            pygame.mixer.music.pause()
            self.status.config(text="Estado: pausado")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo pausar:\n{e}")

    def resume_music(self):
        try:
            pygame.mixer.music.unpause()
            self.status.config(text="Estado: reproduciendo")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo reanudar:\n{e}")

    def stop_music(self):
        try:
            pygame.mixer.music.stop()
            self.status.config(text="Estado: detenido")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo detener:\n{e}")

    def change_volume(self, _=None):
        v = self.volume_var.get() / 100.0
        pygame.mixer.music.set_volume(v)

if __name__ == "__main__":
    app = MusicPlayer()
    app.mainloop()