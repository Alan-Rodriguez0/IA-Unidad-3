import tkinter as tk
import time

TAMANO_CELDA = 80
VELOCIDAD = 0.1

class AppDFS:
    def __init__(self, root):
        self.root = root
        self.root.title("Busqueda en profundidad (DFS)")

        # Marco superior: controles
        frame_controls = tk.Frame(root)
        frame_controls.pack(pady=10)

        tk.Label(frame_controls, text="Filas:").grid(row=0, column=0, padx=5)
        self.e_filas = tk.Entry(frame_controls, width=5)
        self.e_filas.grid(row=0, column=1, padx=5)

        tk.Label(frame_controls, text="Columnas:").grid(row=0, column=2, padx=5)
        self.e_columnas = tk.Entry(frame_controls, width=5)
        self.e_columnas.grid(row=0, column=3, padx=5)

        tk.Label(frame_controls, text="Paredes (fila,col):").grid(row=0, column=4, padx=5)
        self.e_paredes = tk.Entry(frame_controls, width=20)
        self.e_paredes.grid(row=0, column=5, padx=5)
        self.e_paredes.insert(0, "0,3 1,3 3,0 3,1 3,3")

        tk.Button(frame_controls, text="Generar laberinto", command=self.generar_laberinto).grid(
            row=0, column=6, padx=10
        )
        tk.Button(frame_controls, text="Iniciar DFS", command=self.iniciar_ia_dfs).grid(
            row=0, column=7, padx=10
        )

        # Canvas abajo (laberinto)
        self.canvas_frame = tk.Frame(root)
        self.canvas_frame.pack()
        self.canvas = tk.Canvas(self.canvas_frame, width=600, height=400)
        self.canvas.pack()

        # Laberinto por defecto
        self.lab = [
            [0, 1, 0, 0, 0],
            [0, 1, 0, 1, 0],
            [0, 0, 0, 1, 0],
            [1, 1, 0, 1, 0],
            [0, 0, 0, 0, 2]
        ]
        self.FILAS = len(self.lab)
        self.COLUMNAS = len(self.lab[0])
        self.dibujar_laberinto()
    def generar_laberinto(self):
        try:
            filas = int(self.e_filas.get() or 5)
            columnas = int(self.e_columnas.get() or 5)
            if filas <= 0 or columnas <= 0:
                raise ValueError("Filas y columnas deben ser > 0.")

            # Crear matriz 0
            lab = [[0] * columnas for _ in range(filas)]
            lab[filas - 1][columnas - 1] = 2  # objetivo en esquina inferior derecha

            # Paredes
            if self.e_paredes.get().strip():
                for parte in self.e_paredes.get().split():
                    f_str, c_str = parte.strip().replace("(", "").replace(")", "").split(",")
                    f = int(f_str)
                    c = int(c_str)
                    if 0 <= f < filas and 0 <= c < columnas:
                        lab[f][c] = 1
            self.lab = lab
            self.FILAS = filas
            self.COLUMNAS = columnas
            self.dibujar_laberinto()

        except Exception as e:
            tk.messagebox.showerror("Error", f"Entrada inválida: {e}")

    def dibujar_laberinto(self):
        self.canvas.delete("all")
        ancho = max(self.COLUMNAS * TAMANO_CELDA, 400)
        alto = max(self.FILAS * TAMANO_CELDA, 300)
        self.canvas.config(width=ancho, height=alto)

        for f in range(self.FILAS):
            for c in range(self.COLUMNAS):
                color = "#ecf0f1"
                if self.lab[f][c] == 1:
                    color = "#2c3e50"  # pared
                if self.lab[f][c] == 2:
                    color = "#27ae60"  # objetivo

                self.canvas.create_rectangle(
                    c * TAMANO_CELDA, f * TAMANO_CELDA,
                    (c + 1) * TAMANO_CELDA, (f + 1) * TAMANO_CELDA,
                    fill=color, outline="#bdc3c7"
                )

    def marcar_visita(self, f, c, color="red"):
        margen = TAMANO_CELDA * 0.2
        self.canvas.create_oval(
            c * TAMANO_CELDA + margen, f * TAMANO_CELDA + margen,
            (c + 1) * TAMANO_CELDA - margen, (f + 1) * TAMANO_CELDA - margen,
            fill=color, outline=""
        )
        self.root.update()
        time.sleep(VELOCIDAD)

    def encontrar_camino_dfs(self, f, c, camino, visitados):
        visitados.add((f, c))
        self.marcar_visita(f, c, "red")  # rojo al recorrer

        if self.lab[f][c] == 2:
            return camino + [(f, c)]  # retorna el camino completo
        for df, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nf, nc = f + df, c + dc
            if (0 <= nf < self.FILAS and 0 <= nc < self.COLUMNAS and
                self.lab[nf][nc] != 1 and (nf, nc) not in visitados):

                resultado = self.encontrar_camino_dfs(nf, nc, camino + [(f, c)], visitados)
                if resultado is not None:
                    return resultado
        return None  # no encontró camino

    def iniciar_ia_dfs(self):
        visitados = set()
        camino = self.encontrar_camino_dfs(0, 0, [], visitados)

        if camino:
            # pinta de verde el camino más corto que encontró (el primero que complete la recursión)
            for f, c in camino:
                self.marcar_visita(f, c, "green")
            print("¡DFS encontró un camino!")
        else:
            print("No se encontró camino.")

if __name__ == "__main__":
    root = tk.Tk()
    app = AppDFS(root)
    root.mainloop()
