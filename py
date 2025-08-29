def max_product_in_number(num_str, k):
    max_prod = 0
    n = len(num_str)
    for i in range(n - k + 1):
        substring = num_str[i:i+k]
        if '0' in substring:
            continue
        prod = 1
        for d in substring:
            prod *= int(d)
        max_prod = max(max_prod, prod)
    return max_prod

t = int(input().strip())
for _ in range(t):
    n, k = map(int, input().split())
    num_str = input().strip()
    print(max_product_in_number(num_str, k))
