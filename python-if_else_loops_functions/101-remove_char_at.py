#!/usr/bin/python3
def remove_char_at(s, n):
    l = ""
    for i in range(len(s)):
        if i == n:
            continue
        l += s[i]
    return l
