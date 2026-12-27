def test(n):
    if n > 0:
        i = 0 # 1
        while i < n: #log n
            print(i)
            i *= 2
        test(n - 1) # Test(n - 1) times