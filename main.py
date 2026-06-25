from datetime import datetime, timedelta
import sys
from threading import Thread
from time import sleep
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
#from tkcalendar import DateEntry
from tkfontawesome import icon_to_image
import utils
import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg, NavigationToolbar2Tk)

DF1= None
DF2= None
    
def ver_datos_ui(parent=None):
    envios_ventana = tk.Tk()

    envios_ventana.title("Analisis de Datos Medicos")
    envios_ventana.geometry("1200x800")
    envios_ventana.resizable(True, True)
    
    def on_closing():
        envios_ventana.destroy()
            
    envios_ventana.protocol("WM_DELETE_WINDOW", on_closing)
    
    envios_ventana.rowconfigure(0, weight=0)
    envios_ventana.rowconfigure(1, weight=0)
    envios_ventana.columnconfigure(0, weight=1)
    
    #Frames principales
    title_frame = ttk.Frame(envios_ventana)
    title_frame.grid(row=0, columnspan=5)
    buttons_frame = ttk.Frame(envios_ventana)
    buttons_frame.grid(row=1, column=0, sticky='ew')
    table_frame = ttk.Frame(envios_ventana)
    table_frame.grid(row=2, column=0, sticky='nsew')
    visor_frame = ttk.Frame(envios_ventana)
    visor_frame.grid(row=3, column=0, sticky='nsew')

    label_title= ttk.Label(title_frame, text=f"Analisis de Datos Medicos\n", font=("Arial", 14))
    label_title.pack()
    
    # Centrar columnas
    buttons_frame.columnconfigure(0, weight=1)
    buttons_frame.columnconfigure(1, weight=1)

    
    #Iconos
    start_img = icon_to_image("play", "#1E1F22", scale_to_width=25)
    export_img = icon_to_image("file-export", "#1E1F22", scale_to_width=32)
    mag_glass_img = icon_to_image("magnifying-glass", "#1E1F22", scale_to_width=16)
    paperclicp_img = icon_to_image("paperclip","#1E1F22", scale_to_width=32)
    
    #Buttons Frame
    start_btn = ttk.Button(buttons_frame, image=start_img, command=lambda: cargar_datos_thread())
    start_btn.grid(row=0, column=0)
    start_btn.image = start_img
    ttk.Label(buttons_frame, text="Cargar").grid(row=1, column=0)

    export_btn = ttk.Button(buttons_frame, image=export_img)
    export_btn.grid(row=0, column=1)
    export_btn.image = export_img
    ttk.Label(buttons_frame, text="Exportar").grid(row=1, column=1)
    export_btn.config(state="disabled")
    
    cargando_lbl = ttk.Label(buttons_frame, text="Cargando Datos ...")
    cargando_lbl.grid(row=3, columnspan=2)
    cargando_lbl.grid_remove()
    #utils.rotate_image_loop(envios_ventana, cargando_lbl, enviroment.loading)
    
    #Tabla Frame
    tree = ttk.Treeview(table_frame)
    scroll_y = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
    scroll_y.pack(side="right", fill="y")
    scroll_x = ttk.Scrollbar(table_frame, orient="horizontal", command=tree.xview)
    scroll_x.pack(side="bottom", fill="x")
    tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
    table_frame.grid_remove()

    #PDF Frame
    info_frame = ttk.Frame(visor_frame)
    info_frame.grid(row=0, column=0) 
    #visor_frame.columnconfigure(1, weight=1)
    
    graph_frame = ttk.Frame(visor_frame)
    graph_frame.grid(row=0, column=1)
    
    graph_info_frame = ttk.Frame(visor_frame)
    graph_info_frame.grid(row=0, column=2)
    
    export_btn.configure(command=lambda: exp())
    
    def exp():
        buttons_frame.rowconfigure(3, minsize=100)
        table_frame.grid_remove()
        cargando_lbl.configure(text="Exportando Datos ...")
        cargando_lbl.grid()
        
        #Exportar
        Thread(target=utils.exportar_excel(tree, "datos_medicos", envios_ventana))
        
        cargando_lbl.grid_remove()
        table_frame.grid()
        buttons_frame.rowconfigure(3, minsize=0)

    def cargar_datos():
        global DF1, DF2
        start_btn.config(state="disabled")
        
        #Limpiar
        table_frame.grid_remove()

        for widget in graph_frame.winfo_children():
            widget.destroy()
            
        for widget in info_frame.winfo_children():
            widget.destroy()
            
        for widget in graph_info_frame.winfo_children():
            widget.destroy()
            
            
        tree.delete(*tree.get_children())
        
        buttons_frame.rowconfigure(2, minsize=120)
        cargando_lbl.grid()

        #Datos principales
        DF1, msg1= utils.cargar_csv(utils.elegir_csv(title="Elegir base principal"))
        
        #Datos de mapeo
        DF2, msg2= utils.cargar_csv(utils.elegir_csv(title="Elegir base de Mapeo"))
        
        if "Error" in msg1:
            messagebox.showerror("Error", msg1, parent=envios_ventana)
            start_btn.config(state="normal")
            cargando_lbl.grid_remove()
            return
        
        #if "Error" not in msg2:
            
            # Pasar a datos numericos
            #DF1["admission_type_id"] = pd.to_numeric(DF1["admission_type_id"], errors="coerce")
            #DF2["admission_type_id"] = pd.to_numeric(DF2["admission_type_id"], errors="coerce")
            
            #DF1 = DF1.merge(
            #    DF2.rename(columns={"admission_type_id": "admission_type_definition"}),
            #    on="admission_type_id",
            #    how="left"
            #)

        columnas_df= list(DF1.columns)
        #Columnas
        tree["columns"] = columnas_df
        tree["show"] = "headings"

        # Columna extra para el numero de filas
        columns = list(DF1.columns)
        columns.insert(0, "#") 
        tree["columns"] = columns
        
        # Llenar Encabezados
        for col in columns:
            tree.heading(col, text=col)
            if col == "#":
                tree.column(col, anchor="center", width=30, stretch=False)  # Columna de numeral
            else:
                tree.column(col, anchor="center")  # Otras
             
        #Llenar tabla   
        for _, row in DF1.iterrows():
            item = tree.insert("", "end", values=[_+1] + list(row)) 
        
        #Consola 
        text_var = tk.StringVar(value=f"Dimensiones de base de datos:\n\nFilas: {DF1.shape[0]}\nColumnas: {DF1.shape[1]}")
            
        consola_lbl = ttk.Label(info_frame, textvariable=text_var)
        consola_lbl.textvariable = text_var
        consola_lbl.pack(padx="25", pady="5")
        
        text_var = utils.append_with_var(text_var, new_text=f"\n\nValores faltantes representados con '?': \n\n{(DF1 == '?').sum().sort_values(ascending=False).head(8) }")
        
        #Graficos botones
        
        edad_btn= ttk.Button(info_frame, text="Distribución de edades", command=lambda: utils.grafico_barras(graph_frame, graph_info_frame, DF1, "age", "Rango de edades", "Recuento", "Distribución de Edades", True))
        edad_btn.pack()
        
        genero_btn= ttk.Button(info_frame, text="Distribución de generos", command=lambda: utils.grafico_barras(graph_frame, graph_info_frame, DF1, "gender", "Genero", "Recuento", "Distribución de Generos", True))
        genero_btn.pack()
        
        peso_btn= ttk.Button(info_frame, text="Distribución de Pesos", command=lambda: utils.grafico_barras(graph_frame, graph_info_frame, DF1, "weight", "Peso (Libras)", "Recuento", "Distribución de Pesos", True))
        peso_btn.pack()
        
        freq_readmision_btn= ttk.Button(info_frame, text="Frecuencia de Readmision", command=lambda: utils.grafico_barras(graph_frame, graph_info_frame, DF1, "readmitted", "Readmision", "Recuento", "Frecuencia de Readmision", True))
        freq_readmision_btn.pack()
        
        raza_btn= ttk.Button(info_frame, text="Distribución Racial", command=lambda: utils.grafico_barras(graph_frame, graph_info_frame, DF1, "race", "Raza", "Recuento", "Distribución Racial", True))
        raza_btn.pack()
        
        diabetes_btn= ttk.Button(info_frame, text="Personas con medicamentos de diabetes", command=lambda: utils.grafico_barras(graph_frame, graph_info_frame, DF1, "diabetesMed", "Medicamento de diabetes", "Recuento", "Personas con medicamento de diabetes", True))
        diabetes_btn.pack()
        
        #Ocultar widget cargando y mostrar
        cargando_lbl.grid_remove()
        buttons_frame.rowconfigure(2, minsize=0)
        table_frame.grid()
        tree.pack(expand=True, fill="both")
        start_btn.config(state="normal")
        export_btn.config(state="normal")
        
        def on_row_double_click(event):
            col_id = tree.identify_column(event.x)
            col_nombre = tree.heading(col_id, "text")
            utils.grafico_barras(graph_frame, graph_info_frame, DF1, col_nombre, col_nombre, "Recuento", f"Distribución de {col_nombre}", True)
                        
        # Doble click al tree
        tree.bind("<Double-1>", on_row_double_click)
        
        
    def cargar_datos_thread():
        Thread(target=cargar_datos, args=(), daemon=True).start()
        
    envios_ventana.mainloop()
        
if __name__ == '__main__':
    try:
        ver_datos_ui()
    except KeyboardInterrupt:
        print("Cerrando aplicacion")
        sys.exit()
        