def armstrong(n):
    s = 0
    temp = n

    while temp > 0:
        r = temp % 10
        s = s + r ** 3
        temp = temp // 10

    if s == n:
        return True
    else:
        return False

