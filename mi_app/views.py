from django.http import HttpResponse
from django.http import JsonResponse

def inicio(request):
    return HttpResponse("Hola! Esta es mi app Django básica funcionando.")

def api_basica(request):
    return JsonResponse({"msg": "Hola desde la API"})
