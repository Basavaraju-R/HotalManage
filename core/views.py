from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import TenantSettings, SystemLog
from .forms import TenantSettingsForm
from .services import ExecutiveDashboardService

def landing_page(request):
    settings = TenantSettings.objects.first()
    if not settings:
        settings = TenantSettings.objects.create()
    return render(request, 'core/landing.html', {'settings': settings})


@login_required
def executive_dashboard(request):
    # Ensure tenant settings exist
    settings = TenantSettings.objects.first()
    if not settings:
        settings = TenantSettings.objects.create()
        
    metrics = ExecutiveDashboardService.get_summary_metrics()
    logs = SystemLog.objects.all().order_index_by('-timestamp')[:10] if hasattr(SystemLog.objects, 'order_index_by') else SystemLog.objects.all().order_by('-timestamp')[:10]

    return render(request, 'core/dashboard.html', {
        'metrics': metrics,
        'settings': settings,
        'logs': logs
    })


@login_required
def update_settings(request):
    settings = TenantSettings.objects.first()
    if not settings:
        settings = TenantSettings.objects.create()
        
    if request.method == 'POST':
        form = TenantSettingsForm(request.POST, instance=settings)
        if form.is_valid():
            form.save()
            messages.success(request, "Tenant settings updated successfully.")
            return redirect('core_dashboard')
    else:
        form = TenantSettingsForm(instance=settings)
        
    return render(request, 'core/settings.html', {'form': form})
