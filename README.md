# Python Journey

Estoy aprendiendo Python construyendo herramientas reales para negocios, paso a paso.

## Proyecto 1: Sistema de pedidos para negocios

Herramienta para negocios que reciben pedidos por encargo.

- Recordatorios de pedidos atrasados, de hoy y de manana
- Agregar pedidos y marcar entregados
- Control de inventario simple con alertas de stock bajo
- Generador de cotizaciones
- Reporte de ventas y resumen diario para el dueno
- Tablero visual con Streamlit
- Mensajes listos para copiar y enviar al cliente

Comandos:

    python src/reiniciar_demo_pedidos.py
    python src/menu_negocio.py
    python -m streamlit run src/tablero_visual.py

## Proyecto 2: Seguimiento de prospectos Domeva

Herramienta para registrar negocios contactados, respuestas, interesados y fechas de seguimiento.

- Agregar prospectos desde terminal
- Actualizar estado y fecha de seguimiento
- Ver seguimientos de hoy y proximos
- Tablero visual con Streamlit, filtros y busqueda
- Datos reales solo en local: data/prospectos.csv esta en .gitignore

Comandos:

    python src/seguimiento_prospectos.py
    python src/agregar_prospecto.py
    python src/actualizar_prospecto.py
    python -m streamlit run src/prospectos_visual.py

## Otros proyectos de practica

- Organizador de archivos
- Control de gastos
- Gestor de tareas
- Clima con API
- Monitor de precios simulado

## Estado

Proyectos en construccion con datos de ejemplo. La meta es convertirlos en herramientas utiles para negocios reales, sin inventar clientes ni resultados.

## Mejoras recientes
- Guia simple para cliente en GUIA_CLIENTE.md
- Validacion de cliente, producto y monto mayor a 0 en el tablero visual
- Boton para descargar el resumen del dueno en texto
- Demo de pedidos reiniciable con datos de ejemplo
