# from django.forms import *
from django import forms
from django_form.models import *

class TopicForm(forms.Form):
    topic_name=forms.CharField(max_length=100,widget=forms.TextInput(attrs={'placeholder': 'Enter Topic Name'}))
    
class WebpageForm(forms.Form):
    topic_name=forms.ModelChoiceField(queryset=Topic.objects.all())
    name=forms.CharField()
    url=forms.URLField()
    
class AccessRecordForm(forms.Form):
    name=forms.ModelChoiceField(queryset=Webpage.objects.all())
    author=forms.CharField()
    date=forms.DateField()