## Analysis of functions using master theorem

### Decreasing functions
#### Function 1:
T(n) = T(n-1) + 1 = 1*T(n-1) + 1
1) a = 1
2) b = 1
3) f(n) = O(1)
4) In the code if we sum up all calls marked with the comments, we get T(n) = 1 + 1 + T(n-1)
T(n) = T(n-1) + 1 (we can omit one + 1 term, in the end it will all be constant)
5) Solving recurrences:
   - Using recursion tree method: All the work I laid out on the diagram.
    We get *O(n)* 
   - Using substitution method: 
        T(n) = T(n - 1) + 1          ----------------- (1) iteration
        T(n - 1) = T(n - 2) + 1
        Substitute ^^^ into (1)
        T(n) = [T(n - 2) + 1] + 1    ------------------ (2) iteration
        T(n-2) = T(n-3) + 1
        Substitute ^^^ into (2)
        T(n) = [T(n-3) + 1] + 1 + 1 = T(n-3) + 3 --------------- (3) iteration
        ......................................
        ......................................
        ......................................
        T(n) = T(n - k) + k ---------------------------------------- (k) iteration
        Assume that on k-th iteration n - k = 0, because that is the termination condition
        Hence, T(n) = T(0) + n = 1 + n = O(n)
   - Ans: O(n)
6) Recursion depth k = n, as we have shown in 5) and on the diagram using recursion tree method
7) Diagram
8) With a = 1, it will be case 1 -> O(n * f(n))
9) O(n * 1) = O(n)
10) My results are the same with theorems results



 #### Function 2:
T(n) = T(n-1) + n = 1*T(n-1) + n
1) a = 1
2) b = 1
3) f(n) = O(n)
4) In the code if we sum up all calls marked with the comments, we get T(n) = 1 + n + T(n-1)
T(n) = T(n-1) + n (we can omit one + 1 term, in the end it will all be O(n))
5) Solving recurrences:
   - Using recursion tree method: All the work I laid out on the diagram.
    We get *O(n^2)* 
   - Using substitution method: 
        T(n) = T(n - 1) + n          ----------------- (1) iteration
        T(n - 1) = T(n - 2) + (n - 1)
        Substitute ^^^ into (1)
        T(n) = [T(n - 2) + (n-1)] + n    ------------------ (2) iteration
        T(n-2) = T(n-3) + (n-2)
        Substitute ^^^ into (2)
        T(n) = [T(n-3) + n-2] + n-1 + n = T(n-3) + n-2 + n-1 + n--------------- (3) iteration
        ......................................
        ......................................
        ......................................
        T(n) = T(n - k) + n + (n - 1) + (n - 2) + ...... + (n-(k-1)) ---------------------------------------- (k) iteration
        Assume that on k-th iteration n - k = 0, because that is the termination condition
        Hence, T(n) = T(0) + n(n+1) / 2 = O(n^2) 
   - Ans: O(n^2)
6) Recursion depth k = n, as we have shown in , because we stop the recursion when n-k = 0 -> k = n like in5) and on the diagram using recursion tree method
7) Diagram images/decreasing_2.png
8) With a = 1, it will be case 1 -> O(n * f(n))
9) O(n * n) = O(n^2)
10) My results are the same with theorems results
 


 #### Function 3:
T(n) = T(n-1) + log n = 1*T(n-1) + log n
1) a = 1
2) b = 1
3) f(n) = O(log n)
4) In the code if we sum up all calls marked with the comments, we get T(n) = 1 + log n + T(n-1)
T(n) = T(n-1) + log n (we can omit one + 1 term, in the end it will all be O(n))
5) Solving recurrences:
   - Using recursion tree method: All the work I laid out on the diagram.
    We get *O(n^log(n))* 
   - Using substitution method: 
        T(n) = T(n - 1) + log(n)          ----------------- (1) iteration
        T(n - 1) = T(n - 2) + log(n - 1)
        Substitute ^^^ into (1)
        T(n) = [T(n - 2) + log(n-1)] + log n    ------------------ (2) iteration
        T(n-2) = T(n-3) + log(n-2)
        Substitute ^^^ into (2)
        T(n) = [T(n-3) + log(n-2)] + log(n-1) + log(n) = T(n-3) + log(n-2) + log(n-1) + log(n)--------------- (3) iteration
        ......................................
        ......................................
        ......................................
        T(n) = T(n - k) + log(n) + log(n-1) + log(n-2)+ ...... + log(n-(k-1)) ---------------------------------------- (k) iteration
        Assume that on k-th iteration n - k = 0, because that is the termination condition
        Hence, T(n) = T(1) + log(n) + log(n-1) + log(n-2)+ ...... + log(1)
        T(n) = 1 + log(n!) = O(nlog(n)) (Using Sterlings approximation)
   - Ans: O(n*log(n))
6) Recursion depth k = n, as we have shown in diagram decreasing_3, because we stop the recursion when n-k = 0 -> k = n like in 5) and on the diagram using recursion tree method
7) Diagram images/decreasing_3.png
8) With a = 1, it will be case 1 -> O(n * f(n))
9) O(n * log(n)) = O(n*log(n))
10) My results are the same with theorems results
 



 #### Function 4:
T(n) = 2T(n-1) + 1 = 2*T(n-1) + 1
1) a = 2
2) b = 1
3) f(n) = O(1) = O(n^g) = O(n^0) (g=0)
4) In the code if we sum up all calls marked with the comments, we get T(n) = 1 + T(n-1) + T(n-1)
T(n) = 2*T(n-1) + 1 
5) Solving recurrences:
   - Using recursion tree method: All the work I laid out on the diagram.
    We get *O(2^n)* 
   - Using substitution method: 
        T(n) = 2T(n - 1) + 1        ----------------- (1) iteration
        T(n - 1) = 2T(n - 2) + 1
        Substitute ^^^ into (1)
        T(n) = 2[2T(n - 2) + 1] + 1 ------------------ (2) iteration
        T(n) = 4T(n-2) + 2 + 1
        T(n-2) = 2T(n-3) + 1
        Substitute ^^^ into (2)
        T(n) = 4[2T(n-3) + 1]+ 2 + 1 = 8T(n-3) + 4 + 2 + 1 --------------- (3) iteration
        ......................................
        ......................................
        ......................................
        T(n) = 2^k * T(n - k) + 1 + 2 + 4 + .... + 2^k-1 ---------------------------------------- (k) iteration
        Assume that on k-th iteration n - k = 0, because that is the termination condition
        Hence, T(n) = 2^n * T(0) + 2^n - 1 (using the geometric series formula)
        T(n) = 2^n + 2^n + 1 = O(2^n)
   - Ans: O(2^n)
6) Recursion depth k = n, as we have shown in diagram decreasing_3, because we stop the recursion when n-k = 0 -> k = n like in 5) and on the diagram using recursion tree method
7) Diagram images/decreasing_4.png
8) With a = 2 > 1, it will be case 2 -> O(n^g * a^(n/b)) ---> O(n^0 * 2^(n/1)) ---> O(2^n)
9) Time complexity: O(2^n)
10) My results are the same with theorems results


### Dividing Functions
#### Function 1:
T(n) = T(n/2) + 1 = 1*T(n/2) + 1
1) a = 1
2) b = 2
3) f(n) = O(1) = O(n^g * log(n)^(p)) = O(n^0 * log(n)^0) ----> g = 0, and p = 0
4) In the code if we sum up all calls marked with the comments, we get T(n) = 1 + T(n/2)
T(n) = T(n/2) + 1 
5) Solving recurrences:
   - Using recursion tree method: All the work I laid out on the diagram.
    We get *O(log(n))* 
   - Using substitution method: 
        T(n) = T(n/2) + 1          ----------------- (1) iteration
        T(n/2) = T(n/4) + 1
        Substitute ^^^ into (1)
        T(n) = [T(n/4) + 1] + 1    ------------------ (2) iteration
        T(n/4) = T(n/8) + 1
        Substitute ^^^ into (2)
        T(n) = [T(n/8) + 1] + 1 + 1 = T(n/8) + 3 --------------- (3) iteration
        ......................................
        ......................................
        ......................................
        T(n) = T(n/2^k) + k ---------------------------------------- (k) iteration
        Assume that on k-th iteration n/2^k = 1, because that is the termination condition
        k = log(n)
        Hence, T(n) = T(1) + log(n) = 1 + log(n) = O(log(n))
   - Ans: O(log(n))
6) Recursion depth k = log(n), as we have shown in 5) and on the diagram using recursion tree method
7) Diagram dividing_4.png
8) With log b(a) = log2(1) = 0 = g, and p = 0 it will be case 2.1 -> O(n^g * log(n)^p+1) 
O(n^0 * logn) = O(log n)
9) Time complexity = O(log n)
10) My results are the same with theorems results




#### Function 2:
T(n) = T(n/2) + n = 1*T(n/2) + n
1) a = 1
2) b = 2
3) f(n) = O(n) = O(n^g * log(n)^(p)) = O(n^1 * log(n)^0) ----> g = 1, and p = 0
4) In the code if we sum up all calls marked with the comments, we get T(n) = 1 + T(n/2)
T(n) = T(n/2) + n 
5) Solving recurrences:
   - Using recursion tree method: All the work I laid out on the diagram.
    We get *O(n * log(n))* 
   - Using substitution method: 
        T(n) = T(n/2) + n          ----------------- (1) iteration
        T(n/2) = T(n/4) + n/2
        Substitute ^^^ into (1)
        T(n) = [T(n/4) + n/2] + n    ------------------ (2) iteration
        T(n/4) = T(n/8) + n/4
        Substitute ^^^ into (2)
        T(n) = [T(n/8) + n/4] + n/2 + n= T(n/8) + n/4 + n/2 + n --------------- (3) iteration
        ......................................
        ......................................
        ......................................
        T(n) = T(n/2^k) + n (1 + 1/2 + .... + 1/2^(k-1)) ---------------------------------------- (k) iteration
        Assume that on k-th iteration n/2^k = 1, because that is the termination condition
        k = log(n)
        Hence, T(n) = T(1) + n * (1 + 1/2 + .... + 1/2^(log(n) - 1)  = 1 + n = O(n)
   - Ans: O(n)
6) Recursion depth k = log(n), as we have shown in 5) and on the diagram using recursion tree method
7) Diagram dividing_2.png
8) With log b(a) = log2(1) = 0 < g=1, and p = 0 it will be case 3 -> O(n^g * log(n)^p) 
O(n^1 * log(n)^0) = O(n)
9) Time complexity = O(n)
10) My results are the same with theorems results



#### Function 3:
T(n) = 2T(n/2) + n = 2*T(n/2) + n
1) a = 2
2) b = 2
3) f(n) = O(n) = O(n^g * log(n)^(p)) = O(n^1 * log(n)^0) ----> g = 1, and p = 0
4) In the code if we sum up all calls marked with the comments, we get T(n) = n + T(n/2) + T(n/2)
T(n) = 2*T(n/2) + n
5) Solving recurrences:
   - Using recursion tree method: All the work I laid out on the diagram.
    We get *O(n * log(n))* 
   - Using substitution method: 
        T(n) = 2T(n/2) + n          ----------------- (1) iteration
        T(n/2) = 2T(n/4) + n/2
        Substitute ^^^ into (1)
        T(n) = 2[2T(n/4) + n/2] + n    ------------------ (2) iteration
        T(n) = 4T(n/4) + n + n
        T(n/4) = 2T(n/8) + n/4
        Substitute ^^^ into (2)
        T(n) = 4[2T(n/8) + n/4] + n + n= 8T(n/8) + n + n + n --------------- (3) iteration
        ......................................
        ......................................
        ......................................
        T(n) = 2^k*T(n/2^k) + n*k ---------------------------------------- (k) iteration
        Assume that on k-th iteration n/2^k = 1, because that is the termination condition
        k = log(n)
        Hence, T(n) = 2^log (n) * T(1) + n * log n  = n + n*logn = O(n * log(n))
   - Ans: O(n*log(n))
6) Recursion depth k = log(n), as we have shown in 5) and on the diagram using recursion tree method
7) Diagram dividing_3.png
8) With log b(a) = log2(2) = 1 < g=1, and p = 0 it will be case 3 -> O(n^g * log(n)^(p+1)) 
O(n^1 * log(n)^1) = O(n * log(n))
9) Time complexity = O(n * log(n))
10) My results are the same with theorems results
