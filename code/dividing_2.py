def test(n):
    if n > 1:
        for i in range(n): # - n calls
            print(i)
        test(n // 2) # T(n/2) calls