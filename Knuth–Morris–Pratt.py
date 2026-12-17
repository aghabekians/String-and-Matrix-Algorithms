def make_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1

        elif length > 0:
            length = lps[length - 1]

        else:
            i += 1

    return lps


def kmp(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))

    lps = make_lps(pattern)
    result = []
    i = 0
    j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == len(pattern):
                result.append(i - j)
                j = lps[j - 1]

        elif j > 0:
            j = lps[j - 1]

        else:
            i += 1

    return result


text = "ababaabababa"
pattern = "aba"

print("LPS:", make_lps(pattern))
print("Positions:", kmp(text, pattern))