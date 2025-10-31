#tarea terremotos
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#Se toma la base de datos
ruta = r"C:\Users\eagg9\Documents\Mater MIM\Programacion Bussnes Analitics\Terremotos data\Earthquakes_USGS.csv"
tr = pd.read_csv(ruta, nrows=10000) 
print(tr.head())

#Se filtran los terremotos iguales o inferiores a 0, tambien se filtras las que no tenian medidas las magnitudes
tr = tr[tr["mag"] >= 0]

#Borro columnas que no me aportan nada
tr = tr.drop(columns=["url", "tz","nst","dmin","detail","rms","felt","cdi","nmi","gap","sources","net","ids","nmi","types","mmi","depth","alert","code"], errors="ignore")

if 'place' in tr.columns:
    tr['pais'] = tr['place'].astype('string').str.split(',', n=1).str[-1].str.strip()
else:
    tr['pais'] = pd.NA

# hago una tabla con los terremotos agrupados por lugar con las magnitudes promediadas
tr_agg = tr.groupby("pais", as_index=False).agg(magnitud=("mag", "mean"))

# print del lugar con mas terremotos en promedio
print(f"{tr_agg.loc[tr_agg['magnitud'].idxmax(), 'pais']}: {tr_agg['magnitud'].max()}")

# tomar los primeros 4 caracteres y forzar a número (NaN si no son 4 dígitos válidos)
tr['año'] = pd.to_numeric(tr['time'].str[:4], errors='coerce').astype('Int64')  

año_magnitud = (tr.groupby('año', as_index=False)['mag']
               .mean()
               .rename(columns={'mag': 'promedio_magnitud'})
               .sort_values('año'))

print(año_magnitud.sort_values('promedio_magnitud', ascending=False).head(10))

plt.figure(figsize=(10,5))
plt.plot(año_magnitud['año'].astype(int),
         año_magnitud['promedio_magnitud'],
         marker='o', linestyle='-', linewidth=2)
plt.xlabel('Año')
plt.ylabel('Magnitud promedio')
plt.title('Promedio de magnitud por año (línea)')
plt.grid(True)
plt.xticks(año_magnitud['año'].astype(int), rotation=45)
plt.tight_layout()
plt.savefig("promedio_magnitud_linea.png", dpi=200)
plt.show()

#prueba top 20 terremotos
top_n = 20
tr_top = tr_agg.sort_values('magnitud', ascending=False).head(top_n)
tr_top = tr_top.sort_values('magnitud', ascending=True) 
# Crear eje X numérico
x = np.arange(len(tr_top))

plt.figure(figsize=(10,5))
plt.plot(x,
         tr_top['magnitud'].values,
         marker='o', linestyle='-', linewidth=2)
plt.xlabel('País')
plt.ylabel('Magnitud promedio')
plt.title(f'Promedio de magnitud por país (top {len(tr_top)})')
plt.grid(True)
plt.xticks(x, tr_top['pais'].astype(str), rotation=45, ha='right')
plt.tight_layout()
plt.savefig("promedio_magnitud_por_pais_linea.png", dpi=200)
plt.show()

# Importar los 1.000.000 ultimos datos años mas recientes 
with open(ruta, 'r', encoding='utf-8') as f:
    total_filas = sum(1 for _ in f)
    
skip = max(1, total_filas - 1000000)  

tr2 = pd.read_csv(ruta, skiprows=range(1, skip))

#Se filtran los terremotos iguales o inferiores a 0, tambien se filtr2as las que no tenian medidas las magnitudes
tr2 = tr2[tr2["mag"] >= 0]

#Borro columnas que no me aportan nada
tr2 = tr2.drop(columns=["url", "tz","nst","dmin","detail","rms","felt","cdi","nmi","gap","sources","net","ids","nmi","types","mmi","depth","alert","code"], errors="ignore")

if 'place' in tr2.columns:
    tr2['pais'] = tr2['place'].astype('string').str.split(',', n=1).str[-1].str.strip()
else:
    tr2['pais'] = pd.NA

# hago una tabla con los terremotos agrupados por lugar con las magnitudes promediadas
tr2_agg = tr2.groupby("pais", as_index=False).agg(magnitud=("mag", "mean"))

# print del lugar con mas terremotos en promedio
print(f"{tr2_agg.loc[tr2_agg['magnitud'].idxmax(), 'pais']}: {tr2_agg['magnitud'].max()}")

#tomar los primeros 4 caracteres y forzar a número (NaN si no son 4 dígitos válidos)
tr2['año'] = pd.to_numeric(tr2['time'].str[:4], errors='coerce').astype('Int64')  

año_magnitud2 = (tr2.groupby('año', as_index=False)['mag']
               .mean()
               .rename(columns={'mag': 'promedio_magnitud'})
               .sort_values('año'))

print(año_magnitud2.sort_values('promedio_magnitud', ascending=False).head(10))

plt.figure(figsize=(10,5))
plt.plot(año_magnitud2['año'].astype(int),
         año_magnitud2['promedio_magnitud'],
         marker='o', linestyle='-', linewidth=2)
plt.xlabel('Año')
plt.ylabel('Magnitud promedio')
plt.title('Promedio de magnitud por año (línea)')
plt.grid(True)
plt.xticks(año_magnitud2['año'].astype(int), rotation=45)  
plt.tight_layout()
plt.savefig("promedio_magnitud_linea.png", dpi=200)
plt.show()

#prueba  grafico top 20 años mas recientes
top_n = 20
tr2_top = tr2_agg.sort_values('magnitud', ascending=False).head(top_n)
tr2_top = tr2_top.sort_values('magnitud', ascending=True)  # Para que el gráfico crezca visualmente de izquierda a derecha

# Crear eje X numérico
x = np.arange(len(tr2_top))

plt.figure(figsize=(10,5))
plt.plot(x,
         tr2_top['magnitud'].values,
         marker='o', linestyle='-', linewidth=2)
plt.xlabel('País')
plt.ylabel('Magnitud promedio')
plt.title(f'Promedio de magnitud por país (top {len(tr2_top)})')
plt.grid(True)
plt.xticks(x, tr2_top['pais'].astype(str), rotation=45, ha='right')
plt.tight_layout()
plt.savefig("promedio_magnitud_por_pais_linea.png", dpi=200)
plt.show()
