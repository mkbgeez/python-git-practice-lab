def my_sqrt(x):
    if x < 2:
        return x

    left, right = 1, x // 2
    ans = 0
    while left <= right:
        mid = (left + right) // 2
        square = mid * mid
        if square == x:
            return mid
        if square < x:
            ans = mid
            left = mid + 1
        else:
            right = mid - 1
    return ans

print(my_sqrt(4))  # 2
print(my_sqrt(8))  # 2