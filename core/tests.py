from django.test import TestCase
from .models import TenantSettings, SystemLog

class CoreTests(TestCase):
    def test_tenant_settings_creation(self):
        settings = TenantSettings.objects.create(
            hotel_name='Test Palace Hotel',
            tax_rate=0.08,
            service_charge_rate=0.10
        )
        self.assertEqual(settings.hotel_name, 'Test Palace Hotel')
        self.assertEqual(settings.tax_rate, 0.08)
        # Signal should create a system log
        self.assertEqual(SystemLog.objects.count(), 1)

    def test_system_log_creation(self):
        SystemLog.objects.create(
            log_level='INFO',
            message='System initialized',
            source='test'
        )
        log = SystemLog.objects.first()
        self.assertEqual(log.log_level, 'INFO')
