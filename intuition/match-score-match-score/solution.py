def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it

  

    return sum([taste[i] * movie[i] for i in range(len(taste))])
    pass
