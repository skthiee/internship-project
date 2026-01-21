from django.http import HttpResponse

def home(request):
    return HttpResponse("Matching App Working Successfully")
