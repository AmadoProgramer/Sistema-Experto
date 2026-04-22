Facts = {"Artista","Influencer","Content Creator","Marca", "Tienda Virtual", "Modelo"} 
#Reglas
Reglas = [
    {"Si": "Artista", "Entonces": "Puede ser un Influencer"},
    {"Si": "Influencer", "Entonces": "Puede ser un Content Creator"},
    {"Si": "Content Creator", "Entonces": "Puede ser una Marca"},
    {"Si": "Marca", "Entonces": "Puede ser una Tienda Virtual"},
    {"Si": "Tienda Virtual", "Entonces": "Puede ser un Modelo"},
    {"Si": "Modelo", "Entonces": "Puede ser un Artista"}
]