import csv
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

import streamlit as st

CAMPOS = ["negocio", "canal", "estado", "fecha_contacto", "fecha_seguimiento", "nota"]
ESTADOS = ["contactado", "respondio", "interesado", "seguimiento", "descartado", "cliente"]
CANALES = ["Facebook", "Instagram", "WhatsApp", "Telefono", "Otro"]

archivo_real = Path("data/prospectos.csv")
archivo = archivo_real if archivo_real.exists() else Path("data/prospectos_ejemplo.csv")
hoy = date.today()

def leer_prospectos():
    with archivo.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def guardar_prospectos(prospectos):
    with archivo.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(prospectos)

def fecha_valida(texto):
    try:
        return date.fromisoformat(texto)
    except (TypeError, ValueError):
        return None

prospectos = leer_prospectos()
conteo = Counter(p["estado"] for p in prospectos)

st.set_page_config(page_title="Prospectos Domeva", layout="wide")
st.title("Seguimiento de prospectos Domeva")
st.caption(f"Archivo local: {archivo} | Hoy: {hoy.isoformat()}")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total", len(prospectos))
c2.metric("Interesados", conteo.get("interesado", 0))
c3.metric("Contactados", conteo.get("contactado", 0))
c4.metric("Respondieron", conteo.get("respondio", 0))

para_hoy = []
proximos = []
for p in prospectos:
    fecha = fecha_valida(p["fecha_seguimiento"])
    if fecha and fecha <= hoy and p["estado"] not in ("descartado", "cliente"):
        para_hoy.append(p)
    elif fecha and fecha > hoy:
        proximos.append(p)

st.subheader("Seguimiento para hoy")
if para_hoy:
    for p in para_hoy:
        st.warning(f"{p['negocio']} | {p['canal']} | {p['estado']} | {p['nota']}")
else:
    st.success("Nada para hoy. Revisa respuestas sin mandar mensajes en masa.")

tab_proximos, tab_todos = st.tabs(["Proximos seguimientos", "Todos los prospectos"])

with tab_proximos:
    proximos_ordenados = sorted(proximos, key=lambda p: p["fecha_seguimiento"])
    st.dataframe(proximos_ordenados, use_container_width=True, hide_index=True)

with tab_todos:
    filtro_estado = st.selectbox("Filtrar por estado", ["todos"] + ESTADOS)
    buscar = st.text_input("Buscar negocio")
    filtrados = prospectos
    if filtro_estado != "todos":
        filtrados = [p for p in filtrados if p["estado"] == filtro_estado]
    if buscar:
        filtrados = [p for p in filtrados if buscar.lower() in p["negocio"].lower()]
    st.dataframe(filtrados, use_container_width=True, hide_index=True)

st.sidebar.header("Agregar prospecto")
with st.sidebar.form("agregar_prospecto"):
    negocio = st.text_input("Negocio")
    canal = st.selectbox("Canal", CANALES)
    estado = st.selectbox("Estado", ESTADOS)
    fecha_contacto = st.date_input("Fecha de contacto", value=hoy)
    fecha_seguimiento = st.date_input("Fecha de seguimiento", value=hoy + timedelta(days=3))
    nota = st.text_input("Nota", value="Esperando respuesta")
    guardar = st.form_submit_button("Guardar prospecto")

if guardar:
    if not negocio.strip():
        st.sidebar.error("Falta el negocio.")
    else:
        prospectos.append({
            "negocio": negocio.strip(),
            "canal": canal,
            "estado": estado,
            "fecha_contacto": fecha_contacto.isoformat(),
            "fecha_seguimiento": fecha_seguimiento.isoformat(),
            "nota": nota.strip(),
        })
        guardar_prospectos(prospectos)
        st.sidebar.success("Prospecto guardado.")
        st.rerun()

st.sidebar.header("Actualizar prospecto")
if prospectos:
    opciones = [f"{i + 1}. {p['negocio']} | {p['estado']}" for i, p in enumerate(prospectos)]
    elegido = st.sidebar.selectbox("Prospecto", opciones)
    indice = opciones.index(elegido)
    actual = prospectos[indice]
    nuevo_estado = st.sidebar.selectbox(
        "Nuevo estado",
        ESTADOS,
        index=ESTADOS.index(actual["estado"]) if actual["estado"] in ESTADOS else 0,
    )
    fecha_actual = fecha_valida(actual["fecha_seguimiento"]) or hoy
    nueva_fecha = st.sidebar.date_input("Nueva fecha de seguimiento", value=fecha_actual)
    nueva_nota = st.sidebar.text_input("Nota actualizada", value=actual["nota"])

    if st.sidebar.button("Actualizar"):
        actual["estado"] = nuevo_estado
        actual["fecha_seguimiento"] = nueva_fecha.isoformat()
        actual["nota"] = nueva_nota.strip()
        guardar_prospectos(prospectos)
        st.sidebar.success("Prospecto actualizado.")
        st.rerun()
