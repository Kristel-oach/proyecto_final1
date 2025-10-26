from diseño.estilos import (
    configurar_ventana, 
    crear_titulo, 
    crear_subtitulo, 
    crear_boton, 
    crear_frame,
    crear_frame_botones,
    configurar_treeview
)
from diseño.componentes import crear_frame_con_titulo, crear_boton_icono, crear_separador
from diseño.fuentes import configurar_fuente
from diseño.colores import COLORES

from email.message import EmailMessage
import mimetypes
import smtplib
import ssl
import os

SERVIDOR = "smtp.gmail.com"
PUERTO = 587
CONTRASENA = os.getenv('GOOGLE_APP_PASS')
USUARIO = os.getenv("GOOGLE_EMAIL")


def enviar_mensaje(asunto, cuerpo, destinatario, titulo, nombre_archivo, ruta_de_adjunto):
    mensaje = EmailMessage()
    mensaje["Subject"] = asunto
    mensaje["From"] = USUARIO
    mensaje["To"] = destinatario

    mensaje.set_content(cuerpo)
    mensaje.add_alternative(f"""
    <html>
        <body>
            <h2>{titulo}</h2>
            <p>{cuerpo}</p>
        </body>
    </html>
    """, subtype="html")

    ctype, encoding = mimetypes.guess_type(nombre_archivo)
    if ctype is None or encoding is not None:
        ctype = "application/octet-stream"

    tipo_principal, sub_tipo = ctype.split("/", 1)
    with open(os.path.join(ruta_de_adjunto, nombre_archivo), 'rb') as archivo:
        mensaje.add_attachment(archivo.read(),
                               maintype=tipo_principal,
                               subtype=sub_tipo,
                               filename=nombre_archivo)

    context = ssl.create_default_context()
    with smtplib.SMTP(SERVIDOR, PUERTO) as smtp:
        smtp.starttls(context=context)
        smtp.login(USUARIO, CONTRASENA)
        smtp.send_message(mensaje)
