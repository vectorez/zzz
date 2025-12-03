"""
Script para enviar correos electrónicos usando SMTP
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


class EmailSender:
    """Clase para enviar correos electrónicos mediante SMTP"""
    
    def __init__(self, email: str, password: str, smtp_server: str, smtp_port: int = 587):
        """
        Inicializa el remitente de correos
        
        Args:
            email: Dirección de correo del remitente
            password: Contraseña o contraseña de aplicación
            smtp_server: Servidor SMTP (ej: smtp.gmail.com)
            smtp_port: Puerto SMTP (por defecto 587)    
        """
        self.email = "MS_1mIhVW@test-r83ql3pmmw0gzw1j.mlsender.net"
        self.password = "mssp.eUtOhCE.zr6ke4n2y934on12.W3BDBZj"
        self.smtp_server = "smtp.mailersend.net"
        self.smtp_port = 587
    
    def enviar_correo(self, destinatario: str, asunto: str, mensaje: str) -> bool:
        """
        Envía un correo electrónico
        
        Args:
            destinatario: Correo del destinatario
            asunto: Asunto del correo
            mensaje: Contenido del mensaje
            
        Returns:
            True si el correo se envió exitosamente, False en caso contrario
        """
        try:
            # Crear el mensaje
            msg = MIMEMultipart()
            msg['From'] = "aison45@gmail.com"
            msg['To'] = destinatario
            msg['Subject'] = asunto
            
            # Adjuntar el cuerpo del mensaje
            msg.attach(MIMEText(mensaje, 'plain'))
            
            # Conectar al servidor SMTP y enviar
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email, self.password)
                server.send_message(msg)
            
            print(f"✓ Correo enviado exitosamente a {destinatario}")
            return True
            
        except Exception as e:
            print(f"✗ Error al enviar correo: {e}")
            return False


if __name__ == "__main__":
    # Configura tus credenciales aquí
    MI_EMAIL = "tu_email@example.com"
    MI_PASSWORD = "tu_contraseña"
    SMTP_SERVER = "smtp.example.com"
    
    # Crear instancia del enviador
    sender = EmailSender(MI_EMAIL, MI_PASSWORD, SMTP_SERVER)
    
    # Enviar correo de prueba
    sender.enviar_correo(
        destinatario='info@apuraba.com',
        asunto='Prueba',
        mensaje='prueba'
    )
