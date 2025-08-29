from django.shortcuts import render,redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .models import Payment
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login, logout
from .models import Shoes, Watches, Diecasts
from django.contrib.auth.decorators import login_required
from .models import Profile
from django.utils import timezone


def message(request):
    return render(request, 'home.html')

def sign(request):
    return render(request, 'signup.html')

def log(request):
    return render(request, 'login.html')

def pay(request):
    return render(request, 'payment.html')

def home(request):
    print("User authenticated:", request.user.is_authenticated)
    return render(request, 'home1.html', {
        'nike_shoes': Shoes.objects.filter(brand='Nike'),
        'adidas_shoes': Shoes.objects.filter(brand='Adidas'),
        'puma_shoes': Shoes.objects.filter(brand='Puma'),
        'rolex_watches': Watches.objects.filter(brand='rolex'),
        'seiko_watches': Watches.objects.filter(brand='seiko'),
        'jacob_watches': Watches.objects.filter(brand='jacob'),
        'Diecasts': Diecasts.objects.all(),
    })

def submit_payment(request):
    if request.method == 'POST':
        cardholder_name = request.POST.get('cardholder-name')
        card_number = request.POST.get('card-number')
        expiry_date = request.POST.get('expiry-date')
        cvv = request.POST.get('cvv')
        billing_address = request.POST.get('billing-address')
        email = request.POST.get('email')

        # Save to database
        Payment.objects.create(
            cardholder_name=cardholder_name,
            card_number=card_number,
            expiry_date=expiry_date + "-01",  # Add day to match DateField
            cvv=cvv,
            billing_address=billing_address,
            email=email,

        )

        messages.success(request, "Payment submitted successfully!")
        return redirect('home')  # Replace with actual success page name

    return render(request, 'payment.html')

def sign(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm-password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('sign')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email is already registered.")
            return redirect('sign')

        # Create user
        user = User.objects.create_user(username=email.split('@')[0], email=email, password=password)
        user.first_name = name
        user.save()

        # Create profile
        Profile.objects.create(user=user)

        # messages.success(request, "Account created successfully! Please log in.")
        return redirect('log') 

    return render(request, 'signup.html')

def log(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user_obj = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "User with this email does not exist.")
            return redirect('log')

        user = authenticate(username=user_obj.username, password=password)

        if user is not None:
            login(request, user)
            # messages.success(request, "Logged in successfully!")

            #  Redirect to 'next' if available
            next_url = request.POST.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('home')
        else:
            messages.error(request, "Incorrect password.")
            return redirect('log')

    #  Pass the 'next' value into the login form template
    next_url = request.GET.get('next', '')
    return render(request, 'login.html', {'next': next_url})



# LOGOUT VIEW (Optional)
def logout_view(request):
    logout(request)
    # messages.success(request, "Logged out successfully.")
    return redirect('log')

@login_required
def profile_view(request):
    user = request.user  # Access the logged-in user

    # Ensure the profile exists, if not create it
    profile, created = Profile.objects.get_or_create(user=user)

    return render(request, 'profile.html', {
        'user': user,  # Pass the user to the template
        'profile': profile  # Pass the profile to the template
    })

