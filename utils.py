from tkinter import filedialog, messagebox
import tkinter as tk
import pandas as pd
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg, NavigationToolbar2Tk)
import matplotlib.pyplot as plt

def elegir_csv(title):
        archivo_direccion = filedialog.askopenfilename(
            title=title,
            filetypes=(("Archivos CSV","*.csv"), ("Todos los archivos", "*.*"))
        )
        if archivo_direccion:
            print(f"Archivo seleccionado: {archivo_direccion}")
            archivo_xlsx = archivo_direccion
            return archivo_xlsx
        else:
            print("No archivo seleccionado.")
            
def cargar_csv(csv_arch):
    try:
        # Intentar leer el archivo
        if ".csv" in csv_arch:
            df = pd.read_csv(csv_arch)
        
        # Eliminar filas completamente vacías
        df = df.dropna(how='all')
        
        return df, ""
        
    except FileNotFoundError:
        error = f"Error: Archivo CSV no encontrado en {csv_arch}"
        print(error)
        return None, error

    except pd.errors.ParserError:
        error = "Error: El archivo tiene errores de formato."
        print(error)
        return None, error

    except Exception as e:
        error = f"Error al leer el archivo CSV: {e}"
        print(error)
        return None, error
    
def append_with_var(text_var, new_text):
    current_text = text_var.get()
    text_var.set(current_text + new_text)
    return text_var

def tk_add_graph(graph, parent):
    canvas = FigureCanvasTkAgg(graph, master=parent)
    canvas.draw()
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)
    toolbar = NavigationToolbar2Tk(canvas, parent)
    toolbar.update()
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)

def grafico_barras(widget_parent_graph, widget_parent_info, DF, columna, x_texto, y_texto, titulo, obviar_datos=False):
    #Limpiar
    for widget in widget_parent_graph.winfo_children():
            widget.destroy()
            
    for widget in widget_parent_info.winfo_children():
            widget.destroy()
            
    # contar ocuurencias
    # limpiar datos (obviar si es Verdadero)
    if obviar_datos:
        ignorados = (DF[f'{columna}'] == '?').sum()
        contar = DF.loc[DF[f'{columna}'] != '?', f'{columna}'].value_counts().sort_index()
        
        tk.Label(widget_parent_info, text=f"Total de datos analizados: {contar.sum()}").pack(padx=25, pady=25)
        tk.Label(widget_parent_info, text=contar).pack(padx=25, pady=25)
        porcentaje = (ignorados / DF.shape[0]) * 100
        tk.Label(widget_parent_info, text=f"\nDatos ignorados debido\na que no hay informacion valida: {ignorados}\n Porcentaje de datos ignorados:\n{porcentaje}%").pack(padx=25, pady=25)
        
    
    else:
        contar = DF[f'{columna}'].value_counts().sort_index()
        tk.Label(widget_parent_info, text=f"Total de datos analizados: {contar.sum()}").pack(padx=25, pady=25)
        tk.Label(widget_parent_info, text=contar).pack(padx=25, pady=25)
    

    # Crear grafico de barras
    graph = plt.figure(figsize=(7, 4))
    plt.bar(contar.index, contar.values)

    plt.xlabel(f'{x_texto}')
    plt.ylabel(f'{y_texto}')
    plt.title(f'{titulo}')
    plt.xticks(rotation=45)
    plt.tight_layout()

    tk_add_graph(graph, widget_parent_graph)
    
def exportar_excel(tk_tree, nombre, parent):
    file = filedialog.asksaveasfile(
        initialfile=f'{nombre}.xlsx',
        defaultextension=".xlsx",
        filetypes=[("Archivos Excel","*.xlsx"), ("All Files","*.*")]
    )
    if file:
        data = [tk_tree.item(child)["values"] for child in tk_tree.get_children()]
        columns = tk_tree["columns"]
        df = pd.DataFrame(data, columns=columns)
        df.to_excel(file.name, sheet_name='Datos', index=False)
        messagebox.showinfo("Correcto", f"Archivo Excel exportado correctamente en {file.name}")
    else:
        messagebox.showwarning("Error", "Debes de seleccionar una localizacion para guardar")
