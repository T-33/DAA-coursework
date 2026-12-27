def test(n):
    if n > 1:
        print(n) # - 1
        test(n // 2) # - Test(n/2) times