def test(n):
    if n > 0:
        for i in range(n): # - n calls
            print(i)
        test(n // 2) # - Test(n/2) calls
        test(n // 2) # - Test(n/2) calls
