import streamlit as st
import subprocess
import os

st.set_page_config(page_title="Mi Dashboard de Automatización", page_icon="⚡", layout="centered")

st.title("⚡ Centro de Control de Automatizaciones")
st.write("Bienvenido a tu panel operativo. Desde aquí puedes ejecutar tus herramientas de software.")

st.divider()

# Sección 1: Organizador
st.subheader("📁 Organizador de Archivos")
if st.button("Ejecutar Organizador de Descargas"):
    with st.spinner("Organizando archivos..."):
        subprocess.run(["python", "src/organizador.py"])
    st.success("¡Archivos organizados con éxito!")

st.divider()

# Sección 2: Monitor de Precios
st.subheader("📉 Monitor de Precios")
if st.button("Consultar Ofertas"):
    with st.spinner("Rastreando precios en la web..."):
        # Capturamos la salida para mostrarla en pantalla
        resultado = subprocess.run(["python", "src/monitor_precios.py"], capture_output=True, text=True)
    st.text(resultado.stdout)
    st.success("¡Monitoreo completado!")

st.divider()

# Sección 3: Generador de Leads
st.subheader("🎯 Extractor de Leads (Google Maps)")
if st.button("Extraer Inmobiliarias"):
    with st.spinner("Extrayendo datos de negocio..."):
        subprocess.run(["python", "src/lead_scraper_pro.py"])
    st.success("¡Leads extraídos y guardados en data/leads_profesionales.csv!")

st.markdown("---")
st.caption("Desarrollado por Víctor | Proyecto Ruta Libertad Financiera a los 23")