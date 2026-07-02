import requests

headers = {
    'Authorization': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMyIsImV4cCI6MTc3NDAxMDgzMH0.-4Vggd18Q8ZCtPaIGFKiahz939_svSJcwpUCGfudLHM' 
}

requisicao = requests.get('http://127.0.0.1:8000/autenticacao/refresh', headers=headers)
print(requisicao)
print(requisicao.json())
