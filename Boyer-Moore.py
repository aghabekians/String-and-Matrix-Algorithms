def make_good_suffix(pattern):
    m = len(pattern)

    shift = [0] * (m + 1)
    border = [0] * (m + 1)

    i = m
    j = m + 1
    border[i] = j

    while i > 0:
        while j <= m and pattern[i - 1] != pattern[j - 1]:

            if shift[j] == 0:
                shift[j] = j - i

            j = border[j]

        i -= 1
        j -= 1
        border[i] = j

    j = border[0]

    for i in range(m + 1):
        if shift[i] == 0:
            shift[i] = j

        if i == j:
            j = border[j]

    return shift


def boyer_moore(text, pattern):
    n = len(text)
    m = len(pattern)

    if m == 0:
        return list(range(n + 1))

    last = {}

    for i in range(m):
        last[pattern[i]] = i

    good = make_good_suffix(pattern)
    result = []
    pos = 0

    while pos <= n - m:
        j = m - 1

        while j >= 0 and pattern[j] == text[pos + j]:
            j -= 1

        if j < 0:
            result.append(pos)
            pos += good[0]

        else:
            bad = j - last.get(text[pos + j], -1)
            pos += max(1, bad, good[j + 1])

    return result


text = "ababaabababa"
pattern = "aba"

print("Positions:", boyer_moore(text, pattern))