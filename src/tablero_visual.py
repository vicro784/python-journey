import csv
from datetime import date, timedelta
from pathlib import Path

import streamlit as st

hoy = date.today()
manana = hoy + timedelta(days=1)

def leer_csv(ruta):
    with Path(ruta).open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

pedidos = leer_csv("data/pedidos.csv")
inventario = leer_csv("data/inventario.csv")

pendientes = [p for p in pedidos if p["estado"] != "entregado"]
entregados = [p for p in pedidos if p["estado"] == "entregado"]
atrasados = [p for p in pendientes if date.fromisoformat(p["fecha_entrega"]) < hoy]
de_hoy = [p for p in pendientes if date.fromisoformat(p["fecha_entrega"]) == hoy]
de_manana = [p for p in pendientes if date.fromisoformat(p["fecha_entrega"]) == manana]
bajos = [p for p in inventario if int(p["cantidad"]) <= int(p["minimo"])]

def total(lista):
    return sum(float(p.get("monto", 0) or 0) for p in lista)

st.set_page_config(page_title="Tablero del negocio", layout="wide")
nombre_negocio = "Mi negocio"
st.title(f"Tablero de {nombre_negocio}")
st.caption(f"Resumen del {hoy} | Pedidos, dinero pendiente e inventario")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Atrasados", len(atrasados), f"${total(atrasados):,.2f}")
c2.metric("Hoy", len(de_hoy), f"${total(de_hoy):,.2f}")
c3.metric("Manana", len(de_manana), f"${total(de_manana):,.2f}")
c4.metric("Dinero pendiente", f"${total(pendientes):,.2f}", f"Entregado ${total(entregados):,.2f}")
ticket_promedio = total(entregados) / len(entregados) if entregados else 0
st.metric("Ticket promedio entregado", f"${ticket_promedio:,.2f}")
st.subheader("Contactar primero")
if atrasados:
    for p in atrasados:
        st.warning(f"{p['cliente']} - {p['producto']} - {p['telefono']}")
else:
    st.success("No hay pedidos atrasados.")

tab1, tab2, tab3 = st.tabs(["Pedidos", "Inventario", "Mensajes"])

with tab1:
    st.dataframe(pendientes)

with tab2:
    if bajos:
        st.error(f"Hay {len(bajos)} producto(s) bajos de inventario.")
    else:
        st.success("Inventario bien, nada bajo.")
    valor_inventario = sum(int(p["cantidad"]) * float(p["precio"]) for p in inventario)
    st.metric("Valor del inventario", f"${valor_inventario:,.2f}")
    st.dataframe(inventario)
with tab3:
    mensajes = []
    for p in de_hoy:
        mensajes.append(f"Hola {p['cliente']}, soy de {nombre_negocio}. Tu pedido de {p['producto']} es para hoy. ¿A qué hora pasas por él?")
    for p in de_manana:
        mensajes.append(f"Hola {p['cliente']}, soy de {nombre_negocio}. Te recuerdo tu pedido de {p['producto']} para manana.")
    for p in atrasados:
        mensajes.append(f"Hola {p['cliente']}, soy de {nombre_negocio}. Tu pedido de {p['producto']} estaba para el {p['fecha_entrega']}. ¿Quieres que lo reagendemos?")
    st.text_area("Mensajes listos para copiar", "\n".join(mensajes), height=160)

st.sidebar.header("Agregar pedido")
with st.sidebar.form("agregar_pedido"):
    cliente = st.text_input("Cliente")
    producto = st.text_input("Producto")
    fecha_entrega = st.date_input("Fecha de entrega", value=manana)
    telefono = st.text_input("Telefono")
    monto = st.number_input("Monto", min_value=0.0, step=10.0)
    guardar = st.form_submit_button("Guardar pedido")

if guardar:
    if not cliente.strip() or not producto.strip():
        st.error("Falta cliente o producto")
    elif telefono.strip() and not (telefono.strip().isdigit() and len(telefono.strip()) == 10):
        st.error("El telefono debe tener 10 digitos")
    elif monto <= 0:
        st.error("El monto debe ser mayor a 0")
    else:
        with Path("data/pedidos.csv").open("a", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow([cliente.strip(), producto.strip(), fecha_entrega.isoformat(), "pendiente", telefono.strip(), monto])
        st.success("Pedido guardado")
        st.rerun()

st.sidebar.header("Marcar entregado")
if pendientes:
    opciones = [
        f"{i + 1}. {p['cliente']} - {p['producto']} - {p['fecha_entrega']}"
        for i, p in enumerate(pendientes)
    ]
    elegido = st.sidebar.selectbox("Pedido pendiente", opciones)
    if st.sidebar.button("Marcar como entregado"):
        indice = opciones.index(elegido)
        pendientes[indice]["estado"] = "entregado"
        with Path("data/pedidos.csv").open("w", newline="", encoding="utf-8") as f:
            escritor = csv.DictWriter(f, fieldnames=list(pedidos[0].keys()))
            escritor.writeheader()
            escritor.writerows(pedidos)
        st.success("Pedido marcado como entregado")
        st.rerun()
else:
    st.sidebar.success("No hay pedidos pendientes")

resumen = chr(10).join([
    f"Resumen de {nombre_negocio} - {hoy}",
    "",
    f"Atrasados: {len(atrasados)} | ${total(atrasados):,.2f}",
    f"Hoy: {len(de_hoy)} | ${total(de_hoy):,.2f}",
    f"Manana: {len(de_manana)} | ${total(de_manana):,.2f}",
    f"Pendientes total: {len(pendientes)} | ${total(pendientes):,.2f}",
    f"Entregados: {len(entregados)} | ${total(entregados):,.2f}",
    f"Productos bajos: {len(bajos)}",
    "",
    "Mensajes listos:",
    chr(10).join(mensajes) if mensajes else "Sin mensajes por enviar.",
])
st.download_button("Descargar resumen del dueno", resumen, file_name="resumen_dueno.txt", mime="text/plain")

st.sidebar.header("Agregar producto")
with st.sidebar.form("agregar_producto"):
    nuevo_producto = st.text_input("Producto nuevo")
    nueva_cantidad = st.number_input("Cantidad", min_value=0, step=1)
    nuevo_minimo = st.number_input("Minimo", min_value=0, step=1)
    nuevo_precio = st.number_input("Precio", min_value=0.0, step=10.0)
    guardar_producto = st.form_submit_button("Guardar producto")

if guardar_producto:
    if not nuevo_producto.strip():
        st.error("Falta el nombre del producto")
    elif any(p["producto"].strip().lower() == nuevo_producto.strip().lower() for p in inventario):
        st.error("Ese producto ya existe en inventario")
    elif nuevo_precio <= 0:
        st.error("El precio debe ser mayor a 0")
    else:
        with Path("data/inventario.csv").open("a", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow([nuevo_producto.strip(), nueva_cantidad, nuevo_minimo, nuevo_precio])
        st.success("Producto guardado")
        st.rerun()

st.sidebar.header("Actualizar inventario")
if inventario:
    nombres = [p["producto"] for p in inventario]
    producto_elegido = st.sidebar.selectbox("Producto a actualizar", nombres)
    cantidad_nueva = st.sidebar.number_input("Cantidad nueva", min_value=0, step=1)
    if st.sidebar.button("Actualizar cantidad"):
        for p in inventario:
            if p["producto"] == producto_elegido:
                p["cantidad"] = cantidad_nueva
        with Path("data/inventario.csv").open("w", newline="", encoding="utf-8") as f:
            escritor = csv.DictWriter(f, fieldnames=list(inventario[0].keys()))
            escritor.writeheader()
            escritor.writerows(inventario)
        st.success("Inventario actualizado")
        st.rerun()

st.download_button("Descargar pedidos CSV", Path("data/pedidos.csv").read_bytes(), file_name="pedidos.csv", mime="text/csv")
st.download_button("Descargar inventario CSV", Path("data/inventario.csv").read_bytes(), file_name="inventario.csv", mime="text/csv")

st.header("Buscar pedido")
busqueda = st.text_input("Cliente o producto")
if busqueda:
    encontrados = [p for p in pedidos if busqueda.lower() in p["cliente"].lower() or busqueda.lower() in p["producto"].lower()]
    if encontrados:
        st.dataframe(encontrados, use_container_width=True)
    else:
        st.info("No se encontraron pedidos")

st.header("Respaldo")
respaldo = "PEDIDOS\n" + Path("data/pedidos.csv").read_text(encoding="utf-8-sig") + "\nINVENTARIO\n" + Path("data/inventario.csv").read_text(encoding="utf-8-sig")
st.download_button("Descargar respaldo completo", respaldo, file_name=f"respaldo_{hoy}.txt", mime="text/plain")
