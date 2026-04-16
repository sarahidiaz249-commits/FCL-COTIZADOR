import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Cotizador FCL Puebla", page_icon="🚛")

st.title("🚛 Calculadora de Fletes Terrestres FCL")
st.markdown("Herramienta de cálculo con impuestos y retenciones para rutas desde Puebla.")

# --- BASE DE DATOS ---
rutas_db = {
    "Puebla a Zumpango": {"dist": 161.49, 2: 683, 3: 683, 4: 815, 5: 1121},
    "Puebla a Nuevo Laredo": {"dist": 1231.04, 2: 2388, 3: 2388, 4: 2762, 5: 3741},
    "Puebla a Veracruz": {"dist": 281.64, 2: 1084, 3: 1084, 4: 1703, 5: 1851},
    "Puebla a Villahermosa": {"dist": 622.71, 2: 2082, 3: 2082, 4: 3149, 5: 3640},
    "Puebla a Manzanillo": {"dist": 952.52, 2: 4433, 3: 4528, 4: 4772, 5: 6846}
}

config_camion = {
    "Camión (2 ejes)": {"ejes": 2, "base": 5750, "km_extra": 24},
    "Camión (3 ejes)": {"ejes": 3, "base": 8250, "km_extra": 30},
    "Camión (4 ejes)": {"ejes": 4, "base": 12750, "km_extra": 40},
    "Tractocamión (5 ejes)": {"ejes": 5, "base": 21000, "km_extra": 50}
}

# --- INTERFAZ LATERAL (INPUTS) ---
st.sidebar.header("Configuración del Viaje")

ruta_sel = st.sidebar.selectbox("Selecciona la Ruta:", list(rutas_db.keys()))
unidad_sel = st.sidebar.selectbox("Tipo de Unidad:", list(config_camion.keys()))
km_manuales = st.sidebar.number_input("Kilómetros adicionales (opcional):", min_value=0.0, value=0.0)

# --- LÓGICA DE CÁLCULO ---
datos_ruta = rutas_db[ruta_sel]
datos_unidad = config_camion[unidad_sel]
num_ejes = datos_unidad["ejes"]

distancia_total = datos_ruta["dist"] + km_manuales
km_a_cobrar = max(0.0, distancia_total - 100.0)

costo_base = datos_unidad["base"]
costo_km_extra = km_a_cobrar * datos_unidad["km_extra"]
costo_casetas = datos_ruta[num_ejes]

subtotal = costo_base + costo_km_extra + costo_casetas
iva = subtotal * 0.16
retencion = subtotal * 0.04
total_neto = subtotal + iva - retencion

# --- MOSTRAR RESULTADOS ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("Desglose de Costos")
    st.write(f"**Distancia de ruta:** {datos_ruta['dist']} km")
    st.write(f"**KM excedentes (100km libres):** {km_a_cobrar:.2f} km")
    st.write(f"**Costo Casetas:** ${costo_casetas:,.2f}")
    st.write(f"**Flete Base:** ${costo_base:,.2f}")
    st.write(f"**Total por KM Extra:** ${costo_km_extra:,.2f}")

with col2:
    st.subheader("Resumen Fiscal")
    st.info(f"**Subtotal:** ${subtotal:,.2f}")
    st.warning(f"**IVA (16%):** ${iva:,.2f}")
    st.error(f"**Retención (4%):** -${retencion:,.2f}")
    st.success(f"### TOTAL: ${total_neto:,.2f}")

st.divider()
st.caption("Nota: Los precios base incluyen los primeros 100 km de recorrido.")
