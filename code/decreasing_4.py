def test(n):
    if n > 0:
        print(n) # - 1
        test(n - 1) # Test(n - 1) times
        test(n - 1)# Test(n - 1) times