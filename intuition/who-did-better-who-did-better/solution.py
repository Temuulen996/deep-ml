def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above

    # Ana: $80 - 70 = +10$ оноо илүү (гэхдээ ангийнх нь дүн маш их тархсан тул 80 гэдэг тийм ч содон биш байж болно).
    # Ben: $90 - 85 = +5$ оноо илүү (гэхдээ ангийнх нь бүх хүн хоорондоо маш ойрхон бөөгнөрсөн тул 5 оноо илүү гарах нь маш ховор, том амжилт).
    # z = (score - mean) / std_dev
    n = len(class_scores)
    mean = sum(class_scores) / n
    std_dev = (sum([(elem - mean) ** 2 for elem in class_scores]) / n) ** (1/2)
    z = (score - mean) / std_dev
    if std_dev == 0:
        return 0.0

    return z
    pass
