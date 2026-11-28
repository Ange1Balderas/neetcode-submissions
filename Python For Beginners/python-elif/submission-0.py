def check_range(check: int) -> str:
    if check < 0:
        return("negative")
    elif check == 0:
        return("zero")
    elif check > 0 and check < 10:
        return("positive single digit")
    else:
        return("positive multi digit")




  
# don't modify code below this line
print(check_range(-10))
print(check_range(0))
print(check_range(9))
print(check_range(1000))
