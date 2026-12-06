class Solution:
    def prime_numbers_till_N(self, n):
        primes=[]
        for i in range(2, n+1):
            count=0
            for j in range(1, int(i**0.5)+1):
                if i%j==0:
                    count+=1
                    if i//j!=j:
                        count+=1
            if count==2:
                primes.append(i)
        return primes

if __name__=="__main__":
    sol=Solution()
    n=15
    print(sol.prime_numbers_till_N(n))