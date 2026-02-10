# Sistema de Uniformes Escolares

Aplicación de escritorio (Python + Tkinter) para:

- Registrar **costos**, **talles** y **precios de venta** por artículo.
- Registrar **unidades vendidas** e **importe pagado** en cada venta.
- Generar un **recibo** al momento de vender.
- Guardar automáticamente la venta en la pestaña **Ventas**.

## Artículos contemplados

- Chomba
- Bermuda
- Pollera
- Buzo

## Requisitos

- Python 3.10+
- Tkinter (normalmente viene con Python)

## Ejecución

```bash
python app.py
```

## Datos guardados

Los datos se persisten en `uniformes.db` (SQLite), creado automáticamente en la carpeta del proyecto.
