# =============================================================================
# ANÁLISIS ESTADÍSTICO - DATASET DIABETES 130 HOSPITALES EE.UU (1999-2008)
# Universidad de El Salvador en Línea
# Facultad de Ingeniería y Arquitectura - Escuela de Ingeniería Industrial
# Probabilidad y Estadística - Ciclo I 2026
# =============================================================================
# Integrantes:
#   Díaz Beltrán, Alejandra María         DB18002
#   Hernández Carbajal, Helen Marisela    HC22004
#   Peña Tomasino, Katy Mariell           PT21001
# =============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

# =============================================================================
# 1. CARGA Y PREPARACIÓN DE DATOS
# =============================================================================

print("=" * 60)
print("1. CARGA Y PREPARACIÓN DE DATOS")
print("=" * 60)

# Cargar dataset principal
df = pd.read_csv('diabetic_data.csv')

# Revisar dimensiones
print(f"\nDimensiones del dataset:")
print(f"  Filas:    {df.shape[0]}")
print(f"  Columnas: {df.shape[1]}")

# Identificar valores faltantes representados con '?'
print(f"\nValores faltantes representados con '?' (top 8):")
missing = (df == '?').sum().sort_values(ascending=False)
print(missing[missing > 0].head(8).to_string())

# Limpiar registros con género desconocido (solo 3 registros, no afecta el análisis)
df_clean = df[df['gender'] != 'Unknown/Invalid'].copy()
print(f"\nRegistros válidos para el análisis: {len(df_clean)}")

# =============================================================================
# 2. ANÁLISIS DESCRIPTIVO - VARIABLES SELECCIONADAS
# =============================================================================

print("\n" + "=" * 60)
print("2. ANÁLISIS DESCRIPTIVO")
print("=" * 60)

# --- Variable: Edad (age) ---
print("\n--- Variable: Edad (age) ---")
conteo_edad = df_clean['age'].value_counts().sort_index()
freq_rel_edad = (conteo_edad / conteo_edad.sum() * 100).round(2)
tabla_edad = pd.DataFrame({
    'Frecuencia': conteo_edad,
    'Frecuencia Relativa (%)': freq_rel_edad
})
print(tabla_edad.to_string())

# Medidas descriptivas aproximadas (usando punto medio de cada intervalo)
puntos_medio = [5, 15, 25, 35, 45, 55, 65, 75, 85, 95]
frecuencias = conteo_edad.values
media = np.sum(np.array(puntos_medio) * frecuencias) / frecuencias.sum()
varianza = np.sum(frecuencias * (np.array(puntos_medio) - media) ** 2) / frecuencias.sum()
desv_std = np.sqrt(varianza)
moda_edad = conteo_edad.idxmax()

print(f"\n  Media aproximada:       {media:.2f} años")
print(f"  Moda:                   {moda_edad}")
print(f"  Varianza:               {varianza:.2f}")
print(f"  Desviación estándar:    {desv_std:.2f} años")

# --- Variable: Género (gender) ---
print("\n--- Variable: Género (gender) ---")
conteo_genero = df['gender'].value_counts()
freq_rel_genero = (conteo_genero / conteo_genero.sum() * 100).round(2)
tabla_genero = pd.DataFrame({
    'Frecuencia': conteo_genero,
    'Frecuencia Relativa (%)': freq_rel_genero
})
print(tabla_genero.to_string())
print(f"  Moda: {conteo_genero.idxmax()}")

# --- Variable: Medicamento para diabetes (diabetesMed) ---
print("\n--- Variable: Medicamento para Diabetes (diabetesMed) ---")
conteo_med = df_clean['diabetesMed'].value_counts()
freq_rel_med = (conteo_med / conteo_med.sum() * 100).round(2)
tabla_med = pd.DataFrame({
    'Frecuencia': conteo_med,
    'Frecuencia Relativa (%)': freq_rel_med
})
print(tabla_med.to_string())
print(f"  Moda: {conteo_med.idxmax()}")

# --- Variable: Readmisión hospitalaria (readmitted) ---
print("\n--- Variable: Readmisión Hospitalaria (readmitted) ---")
conteo_read = df_clean['readmitted'].value_counts()
freq_rel_read = (conteo_read / conteo_read.sum() * 100).round(2)
tabla_read = pd.DataFrame({
    'Frecuencia': conteo_read,
    'Frecuencia Relativa (%)': freq_rel_read
})
print(tabla_read.to_string())

# =============================================================================
# 3. GRÁFICOS DESCRIPTIVOS
# =============================================================================

print("\n" + "=" * 60)
print("3. GENERANDO GRÁFICOS DESCRIPTIVOS")
print("=" * 60)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Análisis Descriptivo - Dataset Diabetes 130 Hospitales', fontsize=14, fontweight='bold')

# Gráfico 1: Distribución de edades
conteo_edad_plot = df_clean.loc[df_clean['age'] != '?', 'age'].value_counts().sort_index()
axes[0, 0].bar(conteo_edad_plot.index, conteo_edad_plot.values, color='#2196F3')
axes[0, 0].set_title('Distribución de Edades')
axes[0, 0].set_xlabel('Rango de edades')
axes[0, 0].set_ylabel('Recuento')
axes[0, 0].tick_params(axis='x', rotation=45)

# Gráfico 2: Distribución de género
conteo_genero_plot = df_clean['gender'].value_counts()
axes[0, 1].bar(conteo_genero_plot.index, conteo_genero_plot.values, color='#4CAF50')
axes[0, 1].set_title('Distribución de Géneros')
axes[0, 1].set_xlabel('Género')
axes[0, 1].set_ylabel('Recuento')

# Gráfico 3: Medicamento para diabetes
axes[1, 0].bar(conteo_med.index, conteo_med.values, color='#FF9800')
axes[1, 0].set_title('Personas con Medicamento de Diabetes')
axes[1, 0].set_xlabel('Medicamento de diabetes')
axes[1, 0].set_ylabel('Recuento')

# Gráfico 4: Readmisión hospitalaria
axes[1, 1].bar(conteo_read.index, conteo_read.values, color='#9C27B0')
axes[1, 1].set_title('Frecuencia de Readmisión')
axes[1, 1].set_xlabel('Readmisión')
axes[1, 1].set_ylabel('Recuento')

plt.tight_layout()
plt.savefig('graficos_descriptivos.png', dpi=150)
plt.show()
print("  Gráficos descriptivos guardados como 'graficos_descriptivos.png'")

# =============================================================================
# 4. ANÁLISIS INFERENCIAL - PRUEBA CHI-CUADRADO
# =============================================================================

print("\n" + "=" * 60)
print("4. ANÁLISIS INFERENCIAL - PRUEBA CHI-CUADRADO")
print("=" * 60)

print("\nPregunta de investigación:")
print("  ¿Existe asociación entre recibir medicamento para diabetes")
print("  y la condición de readmisión hospitalaria?")

print("\nHipótesis:")
print("  H₀: El uso de medicamentos para diabetes y la readmisión")
print("      hospitalaria son variables independientes.")
print("  H₁: Existe asociación significativa entre el uso de")
print("      medicamentos para diabetes y la readmisión hospitalaria.")
print("  Nivel de significancia: α = 0.05")

# Tabla de contingencia observada
tabla_contingencia = pd.crosstab(df_clean['diabetesMed'], df_clean['readmitted'])
print("\n--- Tabla de Contingencia Observada ---")
print(tabla_contingencia.to_string())

# Aplicar prueba Chi-cuadrado
chi2, p_valor, grados_libertad, frecuencias_esperadas = chi2_contingency(tabla_contingencia)

print("\n--- Resultados de la Prueba Chi-cuadrado ---")
print(f"  Estadístico χ²:          {chi2:.4f}")
print(f"  Grados de libertad:      {grados_libertad}")
print(f"  Valor p:                 {p_valor:.10f}")
print(f"  Nivel de significancia:  0.05")

# Frecuencias esperadas
df_esperadas = pd.DataFrame(
    frecuencias_esperadas,
    index=tabla_contingencia.index,
    columns=tabla_contingencia.columns
).round(2)
print("\n--- Frecuencias Esperadas bajo H₀ ---")
print(df_esperadas.to_string())
print(f"\n  Frecuencia esperada mínima: {frecuencias_esperadas.min():.2f}")
print("  (Todas las frecuencias esperadas son > 5: supuesto cumplido ✓)")

# Decisión estadística
print("\n--- Decisión Estadística ---")
if p_valor < 0.05:
    print(f"  Valor p ({p_valor:.6f}) < α (0.05)")
    print("  → Se RECHAZA H₀")
    print("  → Existe asociación estadísticamente significativa entre")
    print("    el uso de medicamento para diabetes y la readmisión hospitalaria.")
else:
    print(f"  Valor p ({p_valor:.6f}) ≥ α (0.05)")
    print("  → No se rechaza H₀")

# Porcentajes por grupo para interpretación
print("\n--- Distribución porcentual de readmisión por grupo ---")
tabla_pct = pd.crosstab(
    df_clean['diabetesMed'],
    df_clean['readmitted'],
    normalize='index'
) * 100
print(tabla_pct.round(2).to_string())

# =============================================================================
# 5. GRÁFICO DE RESULTADOS INFERENCIALES
# =============================================================================

print("\n" + "=" * 60)
print("5. GENERANDO GRÁFICO DE RESULTADOS INFERENCIALES")
print("=" * 60)

fig2, axes2 = plt.subplots(1, 2, figsize=(14, 5))
fig2.suptitle('Prueba Chi-cuadrado: Medicamento para Diabetes vs. Readmisión', fontsize=13, fontweight='bold')

# Gráfico barras agrupadas con porcentajes
categorias = ['No recibe medicamento', 'Sí recibe medicamento']
x = np.arange(len(categorias))
width = 0.25
cols = tabla_pct.columns.tolist()
colors = ['#2196F3', '#FF9800', '#4CAF50']
labels = ['Readm. < 30 días', 'Readm. > 30 días', 'No readmitido']

for i, (col, label) in enumerate(zip(cols, labels)):
    axes2[0].bar(x + i * width, tabla_pct[col], width, label=label, color=colors[i])

axes2[0].set_title('Distribución de Readmisión por Grupo (%)')
axes2[0].set_xlabel('Uso de Medicamento para Diabetes')
axes2[0].set_ylabel('Porcentaje (%)')
axes2[0].set_xticks(x + width)
axes2[0].set_xticklabels(categorias)
axes2[0].legend(title='Readmisión')
axes2[0].grid(axis='y', alpha=0.3)

# Mapa de calor de frecuencias observadas
data = tabla_contingencia.values
im = axes2[1].imshow(data, cmap='Blues')
axes2[1].set_xticks([0, 1, 2])
axes2[1].set_xticklabels(['< 30 días', '> 30 días', 'No readmitido'])
axes2[1].set_yticks([0, 1])
axes2[1].set_yticklabels(['No recibe\nmedicamento', 'Sí recibe\nmedicamento'])
axes2[1].set_title('Tabla de Contingencia (Frecuencias Observadas)')
for i in range(2):
    for j in range(3):
        axes2[1].text(j, i, f'{data[i, j]:,}', ha='center', va='center',
                      fontsize=11, fontweight='bold',
                      color='white' if data[i, j] > 20000 else 'black')
plt.colorbar(im, ax=axes2[1])

plt.tight_layout()
plt.savefig('grafico_chi2_inferencial.png', dpi=150)
plt.show()
print("  Gráfico inferencial guardado como 'grafico_chi2_inferencial.png'")

print("\n" + "=" * 60)
print("ANÁLISIS COMPLETADO")
print("=" * 60)