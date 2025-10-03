from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from .forms import CustomLoginForm, ProfileForm
from django.contrib.auth.models import User 
from django.contrib.auth.hashers import make_password
from .models import Profile

# -----------------------------
# Signup view
# -----------------------------
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # automatically log in new user
            return redirect("profile")
    else:
        form = UserCreationForm()
    return render(request, "usuarios/signup.html", {"form": form})

# -----------------------------
# Profile view
# -----------------------------
@login_required
def profile_view(request):
    # Render the logged-in user's profile
    return render(request, "usuarios/profile.html", {"profile": request.user.profile})

# -----------------------------
# Edit profile view
# -----------------------------
@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile)
    return render(request, "usuarios/edit_profile.html", {"form": form})

# -----------------------------
# Custom login view
# -----------------------------
class CustomLoginView(LoginView):
    authentication_form = CustomLoginForm
    template_name = "registration/login.html"

    def form_valid(self, form):
        """Log in user and ensure Profile exists, then redirect to profile."""
        user = form.get_user()
        login(self.request, user)
        Profile.objects.get_or_create(user=user)  # create profile if missing
        return redirect("profile")

# -----------------------------
# Logged out view
# -----------------------------
def logged_out(request):
    print("After logout, authenticated?", request.user.is_authenticated)
    return render(request, "usuarios/logged_out.html")

# -----------------------------
# Password reset view
# -----------------------------


def password_reset_view(request):
    username = request.GET.get("username", "")
    error = ""
    success = ""
    if request.method == "POST":
        username = request.POST.get("username")
        new_password = request.POST.get("new_password")
        try:
            user = User.objects.get(username=username)
            user.password = make_password(new_password)
            user.save()
            success = "Contraseña restablecida correctamente. Ahora puedes iniciar sesión."
        except User.DoesNotExist:
            error = "Usuario no encontrado."
    return render(request, "usuarios/password_reset.html", {
        "username": username,
        "error": error,
        "success": success,
    })