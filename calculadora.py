import streamlit as st
import pandas as pd

# Configuración básica
st.set_page_config(page_title="Calculadora de Presupuesto", page_icon="💰", layout="centered")

st.title(" Cálculos de tu Presupuesto actual")
st.markdown("---")

# Formulario de entrada
with st.form("mi_formulario"):
    st.subheader("👤 Datos Personales")
    col1, col2 = st.columns(2)
    with col1:
        nombre_usuario = st.text_input("Nombre:")
    with col2:
        dni_usuario = st.text_input("DNI/ Identificacion:")

    st.divider()
    
    st.subheader("💵 Ingresos y Egresos")
    col3, col4 = st.columns(2)
    with col3:
        monto_total = st.number_input("Tus ingresos ($):", min_value=0.0, step=10.0)
    with col4:
        gasto_total = st.number_input("Tus gastos ($):", min_value=0.0, step=10.0)
    
    # Error corregido aquí: es unsafe_allow_html
    st.markdown("<br>", unsafe_allow_html=True) 
    
    # El botón DEBE estar dentro del bloque 'with' (fíjate en la sangría)
    boton_enviar = st.form_submit_button("Calcular Ahora", use_container_width=True)

# Lógica del programa (Fuera del formulario)
if boton_enviar:
    if nombre_usuario.strip() == "" or dni_usuario.strip() == "":
        st.error("⚠️ Por favor, completa tu nombre y DNI.")
    else:
        saldo_final = monto_total - gasto_total
        
        st.write(f"### Reporte para: {nombre_usuario}")
        st.caption(f"ID: {dni_usuario}")

        # Métricas
        m1, m2, m3 = st.columns(3)
        m1.metric("Ingresos", f"${monto_total:,.2f}")
        m2.metric("Gastos", f"${gasto_total:,.2f}", delta_color="inverse")
        m3.metric("Saldo Final", f"${saldo_final:,.2f}", delta=saldo_final)

        st.markdown("---")

        col_tabla, col_msg = st.columns([2, 1])
        
        with col_tabla:
            resumen = {
                "Descripción": ["Ingresos", "Gastos", "Saldo"],
                "Cantidad": [monto_total, gasto_total, saldo_final]
            }
            df_resumen = pd.DataFrame(resumen)
            st.dataframe(df_resumen, use_container_width=True)

        with col_msg:
            st.write("**Estado Financiero:**")
            if saldo_final > 0:
                st.success("Presupuesto estable.")
            elif saldo_final < 0:
                st.error("Gastando de más.")
            else:
                st.warning("Cuenta en cero.")