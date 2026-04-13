# 1.1 Fila de Processamento

def process_line(items):
    # Organiza os itens, priorizando os urgentes e depois pelo tempo
    sorted_items = sorted(items, key=lambda x: (x['tipo'] != 'URGENTE', x['timestamp']))

    # Retorna os IDs na ordem organizada
    return [item['id'] for item in sorted_items]

requests = [
    { 'id': 1, 'tipo': 'NORMAL', 'timestamp': 10 },
    { 'id': 2, 'tipo': 'URGENTE', 'timestamp': 20 },
    { 'id': 3, 'tipo': 'NORMAL', 'timestamp': 15 },
    { 'id': 4, 'tipo': 'URGENTE', 'timestamp': 5 }
]

result = process_line(requests)
print(result)  # Saída esperada: [4, 2, 1, 3]
