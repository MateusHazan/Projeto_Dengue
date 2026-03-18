import folium

# Lista simulada de focos detectados com coordenadas GPS
focos = [
    {'lat': -23.504, 'lon': -46.608, 'tipo': 'agua_parada'},
    {'lat': -23.502, 'lon': -46.605, 'tipo': 'pneu'},
    {'lat': -23.503, 'lon': -46.607, 'tipo': 'vaso_planta'},
]

# Cria o mapa centralizado na área
mapa = folium.Map(location=[-23.503, -46.606], zoom_start=16)

# Adiciona marcadores ao mapa
for foco in focos:
    folium.Marker(
        location=[foco['lat'], foco['lon']],
        popup=foco['tipo'],
        icon=folium.Icon(color='red', icon='info-sign')
    ).add_to(mapa)

# Salva o mapa como arquivo HTML
mapa.save('mapa_focos_dengue.html')
print("Mapa salvo como mapa_focos_dengue.html")
