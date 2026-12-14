import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        x=1
        m = a*b*c
        z = (
            m // a + m // b + m // c
            - m // math.lcm(a, b)
            - m // math.lcm(b, c)
            - m // math.lcm(a, c)
            + m // math.lcm(a, b, c)
        )
        f=1;l=n*min(a,b,c)
        while f<l:
            mid=(f+l)//2
            count = (
                mid // a + mid // b + mid // c
                - mid // math.lcm(a, b)
                - mid // math.lcm(b, c)
                - mid // math.lcm(a, c)
                + mid // math.lcm(a, b, c)
            )
            if count<n:
                f=mid+1
            else:
                l=mid
        return f
        


