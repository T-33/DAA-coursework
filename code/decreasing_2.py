def test(n):
    if n > 0: # - 1
        for i in range(n):
            print(i) # n times
        test(n - 1) # Test(n-1) times