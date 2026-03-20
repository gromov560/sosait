from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _
from django import forms
from .models import Comment
from .models import Blog 
class BootstrapAuthenticationForm(AuthenticationForm):
    """Форма аутентификации с русскими labels"""
    username = forms.CharField(
        max_length=254,
        widget=forms.TextInput({
            'class': 'form-control',
            'placeholder': 'Имя пользователя'
        }),
        label=_("Имя пользователя")
    )
    password = forms.CharField(
        widget=forms.PasswordInput({
            'class': 'form-control',
            'placeholder': 'Пароль'
        }),
        label=_("Пароль")
    )
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': "Comment"}
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['text'].widget.attrs.update({'class': 'form-control', 'rows': 3})

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'description', 'content', 'image')
        labels = {
            'title': "Title",
            'description': "Description", 
            'content': "Content",
            'image': "Image"
        }