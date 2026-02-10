from __future__ import annotations

import sqlite3
import subprocess
import tempfile
from datetime import date
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

DB_PATH = Path(__file__).resolve().parent / "uniformes.db"
ARTICULOS = ["Chomba", "Bermuda", "Pollera", "Buzo"]


class SistemaUniformesApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Sistema de Uniformes Escolares")
        self.root.geometry("1100x700")

        self.db = sqlite3.connect(DB_PATH)
        self.db.row_factory = sqlite3.Row
        self._crear_tablas()
        self._cargar_catalogo_inicial()

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_catalogo = ttk.Frame(self.notebook)
        self.tab_nueva_venta = ttk.Frame(self.notebook)
        self.tab_ventas = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_catalogo, text="Catálogo")
        self.notebook.add(self.tab_nueva_venta, text="Nueva venta")
        self.notebook.add(self.tab_ventas, text="Ventas")

        self._armar_tab_catalogo()
        self._armar_tab_nueva_venta()
        self._armar_tab_ventas()

        self.recargar_catalogo()
        self.recargar_ventas()

    def _crear_tablas(self) -> None:
        self.db.executescript(
            """
            CREATE TABLE IF NOT EXISTS catalogo (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                articulo TEXT NOT NULL,
                talle TEXT NOT NULL,
                costo REAL NOT NULL,
                precio_venta REAL NOT NULL,
                UNIQUE(articulo, talle)
            );

            CREATE TABLE IF NOT EXISTS ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha_venta TEXT NOT NULL,
                nombre_alumno TEXT NOT NULL,
                apellido_alumno TEXT NOT NULL,
                articulo TEXT NOT NULL,
                talle TEXT NOT NULL,
                unidades INTEGER NOT NULL,
                importe_pagado REAL NOT NULL
            );
            """
        )
        self.db.commit()

    def _cargar_catalogo_inicial(self) -> None:
        for articulo in ARTICULOS:
            self.db.execute(
                """
                INSERT OR IGNORE INTO catalogo (articulo, talle, costo, precio_venta)
                VALUES (?, 'S', 0, 0)
                """,
                (articulo,),
            )
        self.db.commit()

    def _armar_tab_catalogo(self) -> None:
        frm = ttk.LabelFrame(self.tab_catalogo, text="Registro de costos, talles y precios")
        frm.pack(fill="x", padx=10, pady=10)

        self.catalogo_articulo = tk.StringVar(value=ARTICULOS[0])
        self.catalogo_talle = tk.StringVar()
        self.catalogo_costo = tk.StringVar()
        self.catalogo_precio = tk.StringVar()

        ttk.Label(frm, text="Artículo").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        ttk.Combobox(frm, textvariable=self.catalogo_articulo, values=ARTICULOS, state="readonly", width=15).grid(row=1, column=0, padx=5, pady=5)
        ttk.Label(frm, text="Talle").grid(row=0, column=1, padx=5, pady=5, sticky="w")
        ttk.Entry(frm, textvariable=self.catalogo_talle, width=12).grid(row=1, column=1, padx=5, pady=5)
        ttk.Label(frm, text="Costo").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        ttk.Entry(frm, textvariable=self.catalogo_costo, width=12).grid(row=1, column=2, padx=5, pady=5)
        ttk.Label(frm, text="Precio de venta").grid(row=0, column=3, padx=5, pady=5, sticky="w")
        ttk.Entry(frm, textvariable=self.catalogo_precio, width=14).grid(row=1, column=3, padx=5, pady=5)
        ttk.Button(frm, text="Guardar / Actualizar", command=self.guardar_catalogo).grid(row=1, column=4, padx=10, pady=5)

        self.tree_catalogo = ttk.Treeview(self.tab_catalogo, columns=("articulo", "talle", "costo", "precio"), show="headings", height=20)
        for col, txt, w in [
            ("articulo", "Artículo", 200),
            ("talle", "Talle", 140),
            ("costo", "Costo", 160),
            ("precio", "Precio venta", 160),
        ]:
            self.tree_catalogo.heading(col, text=txt)
            self.tree_catalogo.column(col, width=w)
        self.tree_catalogo.pack(fill="both", expand=True, padx=10, pady=10)

    def _armar_tab_nueva_venta(self) -> None:
        frm = ttk.LabelFrame(self.tab_nueva_venta, text="Registrar venta y generar recibo")
        frm.pack(fill="x", padx=10, pady=10)

        self.venta_fecha = tk.StringVar(value=date.today().isoformat())
        self.venta_nombre = tk.StringVar()
        self.venta_apellido = tk.StringVar()
        self.venta_articulo = tk.StringVar(value=ARTICULOS[0])
        self.venta_talle = tk.StringVar()
        self.venta_unidades = tk.StringVar(value="1")
        self.venta_importe = tk.StringVar()

        fields = [
            ("Fecha venta", self.venta_fecha),
            ("Nombre", self.venta_nombre),
            ("Apellido", self.venta_apellido),
            ("Talle", self.venta_talle),
            ("Unidades", self.venta_unidades),
            ("Importe pagado", self.venta_importe),
        ]

        ttk.Label(frm, text="Artículo").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        ttk.Combobox(frm, textvariable=self.venta_articulo, values=ARTICULOS, state="readonly", width=14).grid(row=1, column=0, padx=5, pady=5)

        col = 1
        for text, var in fields:
            ttk.Label(frm, text=text).grid(row=0, column=col, padx=5, pady=5, sticky="w")
            ttk.Entry(frm, textvariable=var, width=16).grid(row=1, column=col, padx=5, pady=5)
            col += 1

        ttk.Button(frm, text="Registrar venta y generar recibo", command=self.registrar_venta).grid(row=1, column=col, padx=10, pady=5)

        ayuda = ttk.Label(
            self.tab_nueva_venta,
            text="Formato sugerido de fecha: AAAA-MM-DD.\nEl recibo se abre automáticamente y se puede imprimir.",
        )
        ayuda.pack(anchor="w", padx=12, pady=8)

    def _armar_tab_ventas(self) -> None:
        self.tree_ventas = ttk.Treeview(
            self.tab_ventas,
            columns=("id", "fecha", "alumno", "articulo", "talle", "unidades", "importe"),
            show="headings",
            height=25,
        )
        for col, txt, w in [
            ("id", "ID", 60),
            ("fecha", "Fecha", 120),
            ("alumno", "Alumno", 260),
            ("articulo", "Indumentaria", 160),
            ("talle", "Talle", 100),
            ("unidades", "Unidades", 100),
            ("importe", "Importe pagado", 140),
        ]:
            self.tree_ventas.heading(col, text=txt)
            self.tree_ventas.column(col, width=w)
        self.tree_ventas.pack(fill="both", expand=True, padx=10, pady=10)

    def guardar_catalogo(self) -> None:
        articulo = self.catalogo_articulo.get().strip()
        talle = self.catalogo_talle.get().strip().upper()

        try:
            costo = float(self.catalogo_costo.get())
            precio = float(self.catalogo_precio.get())
        except ValueError:
            messagebox.showerror("Error", "Costo y precio deben ser numéricos.")
            return

        if articulo not in ARTICULOS or not talle:
            messagebox.showerror("Error", "Debes indicar artículo válido y talle.")
            return

        self.db.execute(
            """
            INSERT INTO catalogo (articulo, talle, costo, precio_venta)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(articulo, talle)
            DO UPDATE SET costo = excluded.costo, precio_venta = excluded.precio_venta
            """,
            (articulo, talle, costo, precio),
        )
        self.db.commit()

        self.catalogo_talle.set("")
        self.catalogo_costo.set("")
        self.catalogo_precio.set("")

        self.recargar_catalogo()
        messagebox.showinfo("Catálogo", "Catálogo actualizado correctamente.")

    def recargar_catalogo(self) -> None:
        for item in self.tree_catalogo.get_children():
            self.tree_catalogo.delete(item)

        filas = self.db.execute(
            "SELECT articulo, talle, costo, precio_venta FROM catalogo ORDER BY articulo, talle"
        ).fetchall()

        for fila in filas:
            self.tree_catalogo.insert("", "end", values=(fila["articulo"], fila["talle"], f"${fila['costo']:.2f}", f"${fila['precio_venta']:.2f}"))

    def registrar_venta(self) -> None:
        fecha_venta = self.venta_fecha.get().strip()
        nombre = self.venta_nombre.get().strip()
        apellido = self.venta_apellido.get().strip()
        articulo = self.venta_articulo.get().strip()
        talle = self.venta_talle.get().strip().upper()

        try:
            unidades = int(self.venta_unidades.get())
            importe_pagado = float(self.venta_importe.get())
        except ValueError:
            messagebox.showerror("Error", "Unidades e importe pagado deben ser numéricos.")
            return

        if not (fecha_venta and nombre and apellido and articulo in ARTICULOS and talle and unidades > 0 and importe_pagado >= 0):
            messagebox.showerror("Error", "Completa todos los campos correctamente.")
            return

        existe = self.db.execute(
            "SELECT 1 FROM catalogo WHERE articulo = ? AND talle = ?",
            (articulo, talle),
        ).fetchone()
        if not existe:
            messagebox.showerror("Error", "Ese artículo y talle no existe en catálogo. Cárgalo primero.")
            return

        cursor = self.db.execute(
            """
            INSERT INTO ventas (fecha_venta, nombre_alumno, apellido_alumno, articulo, talle, unidades, importe_pagado)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (fecha_venta, nombre, apellido, articulo, talle, unidades, importe_pagado),
        )
        self.db.commit()

        venta_id = cursor.lastrowid
        self.recargar_ventas()
        self.notebook.select(self.tab_ventas)

        self.mostrar_recibo(
            venta_id=venta_id,
            fecha_venta=fecha_venta,
            nombre=nombre,
            apellido=apellido,
            articulo=articulo,
            talle=talle,
            unidades=unidades,
            importe_pagado=importe_pagado,
        )

        self.venta_nombre.set("")
        self.venta_apellido.set("")
        self.venta_talle.set("")
        self.venta_unidades.set("1")
        self.venta_importe.set("")

    def recargar_ventas(self) -> None:
        for item in self.tree_ventas.get_children():
            self.tree_ventas.delete(item)

        filas = self.db.execute(
            """
            SELECT id, fecha_venta, nombre_alumno, apellido_alumno, articulo, talle, unidades, importe_pagado
            FROM ventas
            ORDER BY id DESC
            """
        ).fetchall()

        for fila in filas:
            alumno = f"{fila['nombre_alumno']} {fila['apellido_alumno']}"
            self.tree_ventas.insert(
                "",
                "end",
                values=(
                    fila["id"],
                    fila["fecha_venta"],
                    alumno,
                    fila["articulo"],
                    fila["talle"],
                    fila["unidades"],
                    f"${fila['importe_pagado']:.2f}",
                ),
            )

    def mostrar_recibo(
        self,
        venta_id: int,
        fecha_venta: str,
        nombre: str,
        apellido: str,
        articulo: str,
        talle: str,
        unidades: int,
        importe_pagado: float,
    ) -> None:
        texto_recibo = (
            f"RECIBO DE VENTA #{venta_id}\n"
            f"Fecha de venta: {fecha_venta}\n"
            f"Nombre y Apellido del alumno: {nombre} {apellido}\n"
            f"Indumentaria comprada: {articulo}\n"
            f"Talle: {talle}\n"
            f"Unidades: {unidades}\n"
            f"Importe pagado: ${importe_pagado:.2f}\n"
        )

        ventana = tk.Toplevel(self.root)
        ventana.title(f"Recibo #{venta_id}")
        ventana.geometry("500x360")

        txt = tk.Text(ventana, wrap="word", font=("Courier New", 11))
        txt.insert("1.0", texto_recibo)
        txt.configure(state="disabled")
        txt.pack(fill="both", expand=True, padx=10, pady=10)

        botones = ttk.Frame(ventana)
        botones.pack(fill="x", padx=10, pady=(0, 10))

        ttk.Button(botones, text="Imprimir", command=lambda: self.imprimir_recibo(texto_recibo)).pack(side="left")
        ttk.Button(botones, text="Cerrar", command=ventana.destroy).pack(side="right")

    @staticmethod
    def imprimir_recibo(texto_recibo: str) -> None:
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".txt", encoding="utf-8") as tmp:
            tmp.write(texto_recibo)
            archivo = tmp.name

        try:
            subprocess.run(["lpr", archivo], check=True)
            messagebox.showinfo("Impresión", "Recibo enviado a la impresora por defecto.")
        except FileNotFoundError:
            messagebox.showwarning(
                "Impresión",
                f"No se encontró 'lpr'. El recibo se guardó temporalmente en:\n{archivo}\nPuedes imprimirlo manualmente.",
            )
        except subprocess.CalledProcessError as exc:
            messagebox.showerror("Impresión", f"No fue posible imprimir el recibo.\n{exc}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaUniformesApp(root)
    root.mainloop()
