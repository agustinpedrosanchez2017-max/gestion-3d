import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Gestión de Gastos y Presupuesto", layout="wide")

# --- CARGA DE DATOS ---
def cargar_inventario():
    if os.path.exists("inventario.csv"):
        return pd.read_csv("inventario.csv")
    return pd.DataFrame(columns=["Marca", "Color", "Tipo", "Precio ($)"])

# --- INTERFAZ ---
st.title("📊 Sistema de Gestión de Gastos y Presupuesto")
st.markdown("---")

if 'carrito' not in st.session_state: st.session_state.carrito = []
inventario = cargar_inventario()

tab1, tab2, tab3 = st.tabs(["🛒 Nuevo Presupuesto", "📦 Inventario Existente", "📈 Reporte de Rentabilidad"])

with tab1:
    st.subheader("Carga de Presupuesto")
    col1, col2 = st.columns(2)
    with col1:
        pieza = st.text_input("Nombre de la pieza")
        # Selector de filamento desde tu inventario actual
        opcion_fil = st.selectbox("Filamento usado", inventario["Marca"] + " " + inventario["Color"])
        gramos = st.number_input("Gramos", 0.0)
    with col2:
        precio_venta = st.number_input("Precio de venta ($)", 0.0)
        extras = st.number_input("Costo insumos extra (argollas, etc.)", 0.0)
    
    if st.button("Calcular Ganancia"):
        # Lógica: (Precio_Bobina/1000 * gramos) + extras
        precio_bobina = inventario.loc[inventario["Marca"] + " " + inventario["Color"] == opcion_fil, "Precio ($)"].values[0]
        costo_mat = (precio_bobina / 1000) * gramos
        ganancia = precio_venta - (costo_mat + extras)
        
        st.session_state.carrito.append({"pieza": pieza, "ganancia": ganancia})
        st.success(f"Ganancia real calculada: ${ganancia:,.2f}")

with tab2:
    st.subheader("Tu Inventario Actual")
    st.table(inventario)
    st.info("💡 Este inventario viene de tu archivo 'inventario.csv'.")

with tab3:
    st.subheader("Análisis de Rentabilidad")
    if st.session_state.carrito:
        df = pd.DataFrame(st.session_state.carrito)
        st.metric("Total Ganancia Proyectada", f"${df['ganancia'].sum():,.2f}")
        st.bar_chart(df.set_index("pieza")["ganancia"])
    else:
        st.write("Carga un presupuesto para ver el análisis.")