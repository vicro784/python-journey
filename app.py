import streamlit as st
import subprocess
import os
import sys

# Asegurar que Python encuentre los scripts en 'src/'
sys.path.append(os.path.abspath("src"))
from notificador import enviar_correo_alerta

st.set_page_config(page_title="Mi Dashboard de Automatización", page_icon="⚡", layout="centered")

st.title("⚡ Centro de Control de Automatizaciones")
st.write(f"Hola **Miguel**. Bienvenido a tu panel operativo. Desde aquí controlas tu imperio de software.")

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
        resultado = subprocess.run(["python", "src/monitor_precios.py"], capture_output=True, text=True)
    st.text(resultado.stdout)
    st.success("¡Monitoreo completado!")

st.divider()

# Sección 3: Generador de Leads
st.subheader("🎯 Extractor de Leads (Google Maps)")
if st.button("Extraer Inmobiliarias"):
    with st.spinner("Extrayendo datos de negocio..."):
        subprocess.run(["python", "src/lead_scraper_pro.py"])
    st.success("¡Leads extraídos en data/leads_profesionales.csv!")

st.divider()

# Sección 4: Módulo de Notificaciones (¡NUEVO!)
st.subheader("📧 Centro de Alertas y Reportes")
destinatario = st.text_input("Correo del Cliente:")
asunto = st.text_input("Asunto del Correo:", "Aquí tienes tus leads de hoy")
cuerpo = st.text_area("Mensaje:", "Hola, adjunto los datos extraídos por el sistema automatizado.")

if st.button("Enviar Alerta por Email"):
    if destinatario:
        with st.spinner("Enviando correo..."):
            # Llamamos a nuestra función importada directamente
            enviar_correo_alerta(destinatario, asunto, cuerpo)
        st.success(f"¡Correo enviado a {destinatario}!")
    else:
        st.error("Por favor ingresa un correo electrónico válido.")

st.markdown("---")
st.caption("Desarrollado por Miguel | Ruta Libertad Financiera a los 23")