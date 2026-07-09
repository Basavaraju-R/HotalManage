from django.db import models

class TenantSettings(models.Model):
    hotel_name = models.CharField(max_length=200, default='Grand Horizon Resort')
    tagline = models.CharField(max_length=255, default='SaaS Hospitality Platform')
    address = models.TextField(blank=True, null=True)
    tax_rate = models.DecimalField(max_digits=5, decimal_places=4, default=0.0800)  # 8%
    service_charge_rate = models.DecimalField(max_digits=5, decimal_places=4, default=0.1000)  # 10%
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.hotel_name


class SystemLog(models.Model):
    LOG_LEVELS = (
        ('INFO', 'Information'),
        ('WARNING', 'Warning'),
        ('ERROR', 'Error'),
    )

    log_level = models.CharField(max_length=20, choices=LOG_LEVELS, default='INFO')
    message = models.TextField()
    source = models.CharField(max_length=100, default='system')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.log_level}] {self.message[:50]}"
