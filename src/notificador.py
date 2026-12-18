import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def enviar_correo_alerta(destinatario, asunto, cuerpo):
    # Configuración del servidor SMTP (ejemplo usando Gmail)
    # Nota: Para producción, se usa una contraseña de aplicación de Gmail.
    remitente = "tu_correo@gmail.com"
    password = "tu_password_de_aplicacion"

    msg = MIMEMultipart()
    msg['From'] = remitente
    msg['To'] = destinatario
    msg['Subject'] = asunto

    msg.attach(MIMEText(cuerpo, 'plain'))

    try:
        # Conexión al servidor SMTP de Google
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(remitente, password)
        text = msg.as_string()
        server.sendmail(remitente, destinatario, text)
        server.quit()
        print(f"[📧 EMAIL] Correo enviado exitosamente a {destinatario}")
    except Exception as e:
        print(f"[❌ ERROR] No se pudo enviar el correo: {e}")

if __name__ == "__main__":
    # Prueba local
    print("Módulo de notificaciones cargado correctamente.")
    print("Para usarlo, configura tu correo y contraseña de aplicación.")