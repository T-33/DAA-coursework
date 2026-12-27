def test(n):
    if n > 0: # 1 - calls
        print(n) # 1
        test(n - 1) # T(n - 1) calls