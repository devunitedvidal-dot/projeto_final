# Adaptado do notebook Folium — Aula (Mapa Customizado)
# Gera mapa_guia_ai.html com a sede estratégica do Guia AI

# pip install folium

import folium

LAT = -22.896684981946635
LNG = -43.12536388625122

mapa = folium.Map(
    location=[LAT, LNG],
    tiles="OpenStreetMap",
    zoom_start=16,
)

folium.Marker(
    [LAT, LNG],
    popup=(
        '<div style="font-family:sans-serif;font-size:12px;">'
        "<b>Guia AI</b><br>"
        "<i>Hub de Inovação & Proteção Financeira Sênior</i>"
        "</div>"
    ),
    tooltip="Ver detalhes da Sede do Guia AI",
).add_to(mapa)

mapa.save("mapa_guia_ai.html")
print("Mapa exportado: mapa_guia_ai.html")
