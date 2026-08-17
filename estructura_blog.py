perfil_autor = {
    "nombre": "Tiziano Morales",
    "bio": "Desarrollador de software con experiencia en Python y desarrollo web. Apasionado por la tecnología y la innovación.",
    "especialidades": "Python",
    "redes_sociales":["twitter : @tizianomorales", "linkedin : tizianomorales"]    
}
estados_post = ("borrador", "publicado", "archivado")
etiquetas_blog = {"Python", "Django", "Web", "Backend", "Python"}
posts = [
    {
        "id": 1,
        "titulo": "Primeros pasos con Python",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Qué es Django",
        "autor": perfil_autor,
        "tags": ["Python", "Django", "Web"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Organizando datos con diccionarios",
        "autor": perfil_autor,
        "tags": ["Python", "Diccionarios"],
        "estado": "archivado"
    }
]
print("Nombre del autor del segundo post:", posts[1]["autor"]["nombre"])
print(posts[1])