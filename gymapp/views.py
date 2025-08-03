from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .forms import LoginForm, SignUpForm, ContactForm
from gymapp.models import Trainer, Service, Membership, Schedule, PurchasedService
from django.contrib.auth.forms import UserCreationForm
from django.conf import settings
import razorpay
from django.core.mail import send_mail
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseBadRequest
from django.contrib.auth.decorators import login_required

# ---------- Static Pages ----------
def about_view(request):
    return render(request, 'about.html')

def about(request):
    trainers = Trainer.objects.all()
    return render(request, 'about.html', {'trainers': trainers})

# ---------- Services ----------
def services(request):
    services = Service.objects.all()
    return render(request, "services.html", {"services": services})

def service_list(request):
    services = Service.objects.all()
    return render(request, 'service_list.html', {'services': services})

def service_detail(request, id):
    service = get_object_or_404(Service, id=id)
    return render(request, 'service_details.html', {'service': service})

@login_required(login_url='login')
def service_payment(request, service_id):
    service = get_object_or_404(Service, id=service_id)

    # 🚫 Check if already purchased
    if PurchasedService.objects.filter(user=request.user, service=service).exists():
        messages.warning(request, "You have already purchased this service.")
        return redirect('user_services')

    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    amount_paise = int(service.price * 100)
    DATA = {
        "amount": amount_paise,
        "currency": "INR",
        "receipt": f"service_receipt_{service.id}",
        "payment_capture": 1
    }
    order = client.order.create(data=DATA)
    request.session['service_id'] = service.id  # Store for callback
    context = {
        "service": service,
        "order_id": order['id'],
        "razorpay_key_id": settings.RAZORPAY_KEY_ID,
        "amount": amount_paise,
    }
    return render(request, 'service_payment.html', context)


@csrf_exempt
def service_payment_callback(request):
    if request.method == "POST":
        try:
            data = request.POST
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            params_dict = {
                'razorpay_order_id': data.get('razorpay_order_id'),
                'razorpay_payment_id': data.get('razorpay_payment_id'),
                'razorpay_signature': data.get('razorpay_signature')
            }
            client.utility.verify_payment_signature(params_dict)
            user = request.user if request.user.is_authenticated else None
            service_id = request.session.get('service_id')
            amount_paid = float(data.get('amount')) / 100 if data.get('amount') else None
            if user and service_id:
                service = Service.objects.get(id=service_id)
                PurchasedService.objects.create(
                    user=user,
                    service=service,
                    payment_id=data.get('razorpay_payment_id'),
                    order_id=data.get('razorpay_order_id'),
                    amount_paid=amount_paid
                )
            send_mail(
                subject="Service Payment Confirmation",
                message=f"Your payment for service was successful.\n\nPayment ID: {data.get('razorpay_payment_id')}",
                from_email="mangeshthakur110@gmail.com",
                recipient_list=[user.email] if user else ["user@example.com"],
                fail_silently=False,
            )
            return render(request, 'payment_success.html', {'payment_id': data.get('razorpay_payment_id')})
        except razorpay.errors.SignatureVerificationError:
            return HttpResponseBadRequest("Payment verification failed.")
    else:
        return HttpResponseBadRequest("Invalid request")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import PurchasedService

@login_required
def user_services(request):
    purchased_services = PurchasedService.objects.filter(user=request.user).select_related('service')
    return render(request, 'user_service.html', {
        'purchased_services': purchased_services
    })

# ---------- Membership ----------
def memberships(request):
    all_memberships = Membership.objects.all()
    return render(request, 'membership_list.html', {'memberships': all_memberships})

@login_required(login_url='login')
def membership_payment(request, membership_id):
    membership = get_object_or_404(Membership, id=membership_id)
    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    DATA = {
        "amount": int(membership.price * 100),
        "currency": "INR",
        "receipt": f"receipt_{membership.id}",
        "payment_capture": 1
    }
    order = client.order.create(data=DATA)
    context = {
        "membership": membership,
        "order_id": order['id'],
        "razorpay_key_id": settings.RAZORPAY_KEY_ID,
        "amount": DATA['amount'],
    }
    return render(request, 'membership_payment.html', context)

@csrf_exempt
def payment_callback_view(request):
    if request.method == "POST":
        try:
            data = request.POST
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            params_dict = {
                'razorpay_order_id': data.get('razorpay_order_id'),
                'razorpay_payment_id': data.get('razorpay_payment_id'),
                'razorpay_signature': data.get('razorpay_signature')
            }
            client.utility.verify_payment_signature(params_dict)
            service_id = request.session.get('service_id')
            user = request.user if request.user.is_authenticated else None
            amount_paid = float(data.get('amount')) / 100 if data.get('amount') else None
            if user and service_id:
                service = Service.objects.get(id=service_id)
                PurchasedService.objects.create(
                    user=user,
                    service=service,
                    payment_id=data.get('razorpay_payment_id'),
                    order_id=data.get('razorpay_order_id'),
                    amount_paid=amount_paid
                )
            send_mail(
                subject="Payment Confirmation - Training Studio",
                message=f"Your payment was successful.\n\nOrder ID: {data.get('razorpay_order_id')}\nPayment ID: {data.get('razorpay_payment_id')}",
                from_email="mangeshthakur110@gmail.com",
                recipient_list=[user.email] if user else ["mangeshthakur110@gmail.com"],
                fail_silently=False,
            )
            return render(request, 'payment_success.html', {'payment_id': data.get('razorpay_payment_id')})
        except razorpay.errors.SignatureVerificationError:
            return HttpResponseBadRequest("Payment verification failed.")
    else:
        return HttpResponseBadRequest("Invalid request")

# ---------- Schedule ----------
def schedule_page(request):
    schedule = Schedule.objects.all()
    return render(request, 'schedule.html', {'schedule': schedule})

# ---------- Contact ----------
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            message = f"""
You have received a new contact message.

Name: {contact.name}
Email: {contact.email}

Message:
{contact.message}
"""
            send_mail(
                subject="New Contact Form Submission",
                message=message,
                from_email='mangeshthakur110@gmail.com',
                recipient_list=['mangeshthakur110@gmail.com'],
                fail_silently=False,
            )
            messages.success(request, "✅ Your message has been sent successfully!")
            return redirect('contact')
        else:
            messages.error(request, "⚠️ Please correct the errors below.")
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})

# ---------- Signup (with email) ----------
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            send_mail(
                subject="account created",
                message="your account has been created",
                recipient_list=[user.email],
                from_email="mangeshthakur110@gmail.com",
                fail_silently=False
            )
            messages.success(request, "🎉 Account created successfully! Please check your email ")
            messages.success(request, "🎉 Account created successfully! Please log in.")
            return redirect('login')
        else:
            messages.error(request, "❌ Please correct the errors in the form.")
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, "Login successful!")
                return redirect('home')
            else:
                messages.error(request, "Invalid credentials.")
    else:
        form = LoginForm()
    return render(request, 'signin.html', {'form': form})



# ---------- Logout ----------
def logout_view(request):
    logout(request)
    messages.success(request, '👋 Logged out successfully!')
    return redirect('home')

# ---------- Trainers ----------
def trainer_list(request):
    trainers = Trainer.objects.all()
    return render(request, 'trainers/trainer_list.html', {'trainers': trainers})

def trainer_detail(request, slug):
    trainer = get_object_or_404(Trainer, slug=slug)
    return render(request, 'trainer_details.html', {'trainer': trainer})

def search_view(request):
    query = request.GET.get("q")
    services = Service.objects.filter(name__icontains=query)
    return render(request, 'service_list.html', {'services': services, "query": query})