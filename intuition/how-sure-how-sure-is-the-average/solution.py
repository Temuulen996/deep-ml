import math


def wobble_of_average(spread, n):
    # spread: how much one person's answer wobbles, in points (a standard deviation)
    # n: how many people the poll averages
    # return how much the poll's result wobbles
    """Санал асуулгын дундаж үр дүнгийн хэлбэлзлийг (стандарт алдаа / standard error) тооцно.

    Тайлбар:
        Нэг хүний хариултын стандарт хазайлт (spread) болон түүврийн хэмжээ (n)
        өгөгдсөн үед дундаж утгын хэлбэлзлийг spread / sqrt(n) томьёогоор олно.
        Хөвөгч цэгтэй тооцоололд хэт том/жижиг n үед overflow/underflow гарахаас
        сэргийлж math.sqrt() ашиглана.

    Параметрүүд:
        spread (float | int): Нэг хүний хариултын стандарт хазайлт (оноогоор).
        n (int): Дундажлаж буй хүний тоо (эерэг бүхэл тоо).

    Буцаах утга:
        float: Санал асуулгын дунджийн хэлбэлзэл (стандарт алдаа).
    """
    # Хамгаалалтын шалгалт: хүний тоо эерэг байх ёстой (0-д хуваах болон сөрөг n-ээс сэргийлэх).
    if n <= 0:
        raise ValueError("n нь 0-ээс их эерэг тоо байх ёстой (n > 0).")

    # Хамгаалалтын шалгалт: стандарт хазайлт (spread) сөрөг байж болохгүй.
    if spread < 0:
        raise ValueError("spread нь сөрөг байж боломгүй (spread >= 0).")

    # Тэг хэлбэлзлийн үед шууд 0.0 буцаана.
    if spread == 0:
        return 0.0

    # Дундажын стандарт алдаа (Standard Error): spread / sqrt(n)
    return spread / math.sqrt(n)