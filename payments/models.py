from django.db import models

class Payments(models.Model):
    payment_method = models.CharField(
        max_length=20,
        choices=[
            ('COD', 'Cash on Delivery'),
            ('ONLINE', 'Online Payment')
        ]
    )

    payment_status = models.CharField(
        max_length=20,
        default='PENDING'
    )

    def __str__(self):
        return self.payment_method