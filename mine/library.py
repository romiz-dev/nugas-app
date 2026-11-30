def ischar(object: str):
    if not isinstance(object, str):
        raise TypeError("[!] Title must be a string")
    if len(object) != 1:
        raise ValueError("[!] Decorator must contain exactly one character")
    return 0