#!/usr/bin/python3
def uppercase(x):
    s = ""
    for i in x:
        if ord(i) >= 97 and ord(i) <= 122:
            s += chr(ord(i) - 32)
        else:
            s += i
    return s
