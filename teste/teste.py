import requests
import json # Para formatar a saída

def testar_conexao_igdb():
    # Seus tokens
    client_id = "0lng4xfcer47apzz6gf40oy6a7580a"
    access_token = "a29kkin606tmgwh659ysj0vtnsd5h2"

    headers = {
        "Client-ID": client_id,
        "Authorization": f"Bearer {access_token}"
    }

    query = 'fields name, rating, first_release_date, platforms.name, summary, cover.url, genres.name; search "Elden Ring";'
    
    print("Tentando conexão com a API da IGDB...")
    
    try:
        response = requests.post(
            "https://api.igdb.com/v4/games", 
            headers=headers, 
            data=query
        )
        
        # Imprime o status HTTP (deve ser 200)
        print(f"\nStatus HTTP: {response.status_code}")
        
        # Imprime o conteúdo em formato JSON legível
        if response.status_code == 200:
            dados = response.json()
            print("Resposta da API (dados de Elden Ring):")
            print(json.dumps(dados, indent=4))
        else:
            print(f"Erro na requisição. Resposta da API: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"\nErro de conexão (pode ser problema de rede ou URL): {e}")

# Executa a função
testar_conexao_igdb()