def fizz_buzz(n):
    result = ""
    if n%3==0:
        result += "Fizz"
    if n%5==0:
        result += "Buzz"
    return result or str(n)