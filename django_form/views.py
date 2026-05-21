from django.shortcuts import render
from django.http import HttpResponse
from django_form.models import *
from django_form.forms import *
# Create your views here.
def insert_topic(request):
    ETDFO=TopicForm()
    d={'ETDFO':ETDFO}
    if request.method=='POST':
        TDFDO=TopicForm(request.POST)
        if TDFDO.is_valid():
            topicname=TDFDO.cleaned_data['topic_name']
            TTO= Topic.objects.get_or_create(topic_name=topicname)
            if TTO[1]:
                return HttpResponse('Topic is Created')
            else:
                return HttpResponse('Topic is present')
        else:
            return HttpResponse('Invalid Data')
                
    return render(request,'insert_topic.html',d)


def insert_webpage(request):
    EWDFO=WebpageForm()
    d={'EWDFO':EWDFO}
    if request.method=='POST':
        WDFDO=WebpageForm(request.POST)
        if WDFDO.is_valid():
            TO=WDFDO.cleaned_data['topic_name']
            name=WDFDO.cleaned_data['name']
            url=WDFDO.cleaned_data['url']
            
            TWO=Webpage.objects.get_or_create(topic_name=TO,name=name,url=url)
            if TWO[1]:
                return HttpResponse('Create')
            else:
                return HttpResponse('Present')
        else:
            return HttpResponse('no topic object is there')
        
    return render(request,'insert_webpage.html',d)
            
def insert_AccessRecord(request):
    EARDFO=AccessRecordForm()
    d={'EARDFO':EARDFO}
    if request.method=='POST':
        ARDFDO=AccessRecordForm(request.POST)
        if ARDFDO.is_valid():
            WO=ARDFDO.cleaned_data['name']
            author=ARDFDO.cleaned_data['author']
            date=ARDFDO.cleaned_data['date']
            
            TARO=AccessRecord.objects.get_or_create(name=WO,author=author,date=date)
            if TARO[1]:
                return HttpResponse('Created')
            else:
                return HttpResponse('Present')
        else:
            return HttpResponse('invalid Name')

    return render(request,'insert_Accessrecord.html',d)