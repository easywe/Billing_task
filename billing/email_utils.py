import threading
from django.core.mail import send_mail
from django.conf import settings


def send_invoice_email_async(to_email, subject, message):
  

    def _send_email():
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[to_email],
            fail_silently=True,
        )

   
    email_thread = threading.Thread(target=_send_email)
    email_thread.start()
