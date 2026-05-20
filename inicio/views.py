from django.http import HttpResponse

def index(request):
    return HttpResponse("Solo verde se oyo?")                   