from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
import requests

def buscar_jogos(request):
    client_id = "0lng4xfcer47apzz6gf40oy6a7580a"
    access_token = "a29kkin606tmgwh659ysj0vtnsd5h2"

    headers = {
        "Client-ID": client_id,
        "Authorization": f"Bearer {access_token}"
    }

    query = 'fields name, rating, first_release_date, platforms.name; search "Elden Ring";'
    response = requests.post("https://api.igdb.com/v4/games", headers=headers, data=query)

    return JsonResponse(response.json(), safe=False)
