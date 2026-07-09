from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import GuestFeedback, AISentimentReport
from .forms import GuestFeedbackForm
from django.db.models import Count

@login_required
def submit_feedback(request):
    if request.method == 'POST':
        form = GuestFeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.guest = request.user
            feedback.save()
            messages.success(request, "Feedback submitted successfully! AI analysis triggered.")
            return redirect('feedback_list')
    else:
        form = GuestFeedbackForm()
    return render(request, 'feedback_ai/submit_feedback.html', {'form': form})


@login_required
def feedback_list(request):
    feedbacks = GuestFeedback.objects.all().select_related('guest', 'sentiment_report')
    return render(request, 'feedback_ai/feedback_list.html', {'feedbacks': feedbacks})


@login_required
def ai_dashboard(request):
    # Aggregations
    sentiment_counts = AISentimentReport.objects.values('sentiment').annotate(count=Count('id'))
    total_feedbacks = GuestFeedback.objects.count()
    
    # Structure data for easy template utilization
    summary = {'POSITIVE': 0, 'NEUTRAL': 0, 'NEGATIVE': 0}
    for item in sentiment_counts:
        summary[item['sentiment']] = item['count']

    latest_negative = AISentimentReport.objects.filter(sentiment='NEGATIVE').select_related('feedback', 'feedback__guest')[:5]
    
    return render(request, 'feedback_ai/ai_dashboard.html', {
        'summary': summary,
        'total': total_feedbacks,
        'latest_negative': latest_negative
    })
