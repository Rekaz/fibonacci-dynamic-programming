def fibonacci (n):
    sequence = [0,1]
    if n <=1:
        return n
    i = 2
    extra = [0] * (n-1)
    sequence = sequence + extra
    print (sequence)
    while i <= n:
        sequence[i] = sequence[i-1] + sequence[i-2]
        i +=1
    print (sequence)
    print (sequence[n])
    return sequence[n]
print (fibonacci(5))