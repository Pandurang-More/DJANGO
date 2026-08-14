from django.http import HttpResponse

def shop(request):
    return HttpResponse("shop home page")

def products(request):
    return HttpResponse("shop products page")

