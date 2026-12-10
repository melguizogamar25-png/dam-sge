lista = [100, 200, 300, 400, 500]

def contador_likes(*likes_por_dia):
    if not likes_por_dia:
        return (0, 0, None)

    total = sum(likes_por_dia)
    media = total / len(likes_por_dia)
    maximo = likes_por_dia.index(max(likes_por_dia)) + 1

    return (total, media, maximo)
print(contador_likes(*lista))