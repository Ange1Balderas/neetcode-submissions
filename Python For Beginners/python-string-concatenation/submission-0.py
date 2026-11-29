def concatenate(s1: str, s2: str) -> str:
    combine = len(s1 + s2)
    if combine > 10:
        return "Too long!"
    else:
        return s1 + s2


# do not modify below this line
print(concatenate("He", "llo"))
print(concatenate("Hello ", "world!"))
print(concatenate("Length", "of10"))
