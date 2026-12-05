from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect
from .models import Payment
from .services import create_payment, verify_payment

@login_required
def start_payment_view(request):
    if request.method != 'POST':
        return HttpResponseBadRequest('POST required')
    try:
        amount = int(request.POST.get('amount', '0'))
    except ValueError:
        return HttpResponseBadRequest('Invalid amount')
    if amount <= 0:
        return HttpResponseBadRequest('Amount must be positive')
    payment, url = create_payment(user=request.user, amount=amount, description=request.POST.get('description', ''))
    return redirect(url)

def callback_view(request):
    payment_id = request.GET.get('payment_id')
    if not payment_id:
        return HttpResponseBadRequest('Missing payment_id')
    payment = get_object_or_404(Payment, pk=payment_id)
    if not request.user.is_authenticated or payment.user_id != request.user.id:
        return HttpResponseBadRequest('Invalid payment owner')
    payment = verify_payment(payment=payment, callback_data=request.GET.dict())
    return JsonResponse({'payment_id': str(payment.pk), 'status': payment.status})
