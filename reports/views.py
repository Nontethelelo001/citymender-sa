from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Report
import uuid

def home(request):
    recent_reports = Report.objects.all().order_by('-created_at')[:5]
    return render(request, 'home.html', {'reports': recent_reports})

def submit_report(request):
    if request.method == 'POST':
        tracking_id = str(uuid.uuid4())[:8].upper()
        
       
        lat = request.POST.get('latitude', '')
        lon = request.POST.get('longitude', '')
        
        
        if lat == '' or lat is None:
            lat = 0
        if lon == '' or lon is None:
            lon = 0
        
        report = Report.objects.create(
            tracking_id=tracking_id,
            latitude=lat,
            longitude=lon,
            phone_number=request.POST.get('phone_number', ''),
            status='submitted'
        )
        
        if request.FILES.get('photo'):
            report.photo = request.FILES['photo']
            report.save()
        
        return render(request, 'confirmation.html', {
            'tracking_id': tracking_id,
            'report': report
        })
    
    return render(request, 'submit.html')

def track_status(request, tracking_id):
    report = get_object_or_404(Report, tracking_id=tracking_id)
    
    status_stage = {
        'submitted': 1,
        'in_progress': 2,
        'resolved': 3,
        'confirmed': 3
    }
    
    return render(request, 'track.html', {
        'report': report,
        'current_stage': status_stage.get(report.status, 1),
        'progress_percent': report.get_progress_percentage()
    })

def confirm_fix(request, tracking_id):
    report = get_object_or_404(Report, tracking_id=tracking_id)
    
    if request.method == 'POST':
        if request.POST.get('confirmed') == 'yes':
            report.status = 'confirmed'
            report.save()
            messages.success(request, 'Thank you for confirming!')
        else:
            report.status = 'in_progress'
            report.save()
            messages.warning(request, 'Report reopened for investigation.')
        
        return redirect('final_confirmation', tracking_id=report.tracking_id)
    
    return render(request, 'confirm_fix.html', {'report': report})

def final_confirmation(request, tracking_id):
    report = get_object_or_404(Report, tracking_id=tracking_id)
    return render(request, 'final_confirmation.html', {'report': report})