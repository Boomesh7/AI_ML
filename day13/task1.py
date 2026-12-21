#Write `solve(x)` returning `x` if `x > 0` else `0` (ReLU activation).
def solve(x):
    if x > 0:
        return x
    else:
        return 0

x = int(input("Enter a number: "))
print(solve(x))