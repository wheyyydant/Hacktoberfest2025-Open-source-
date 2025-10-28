n = int(input())
ans = 0
final = 0
semi = 0
while n>0:
    ans = n%10
    if ans % 2 == 0:
        final = final + ans
    else:
        semi = semi + ans
    n //= 10
print(final, semi)
