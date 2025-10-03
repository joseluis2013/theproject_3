from django import forms
from .models import Profile
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate


#class ProfileForm(forms.ModelForm):
#    class Meta:
#        model = Profile
#        fields = ["bio", "avatar"]


class CustomLoginForm(AuthenticationForm):
    def confirm_login_allowed(self, user):
        return super().confirm_login_allowed(user)

    def clean(self):
        username = self.cleaned_data.get("username")
        password = self.cleaned_data.get("password")

        if username and not User.objects.filter(username=username).exists():
            raise forms.ValidationError(
                "Este usuario no existe. ¿Quieres registrarte?"
            )
            
        user = authenticate(username=username, password=password)
        if username and password and not user:
            if User.objects.filter(username=username).exists():
                # User exists but wrong password
                raise forms.ValidationError(
                    "Usuario existe, pero la contraseña es incorrecta. "
                    "¿Olvidaste tu contraseña? "
                    '<a href="/usuarios/password-reset/?username={0}">Restablecer contraseña</a>'.format(username)
                    
            
                )
        return super().clean()
    
class ProfileForm(forms.ModelForm):
       class Meta:
        model = Profile
        fields = ['bio', 'birth_date', 'location']