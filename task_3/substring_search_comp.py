import timeit

# ---------- Алгоритм Кнута-Морріса-Пратта ----------
def kmp_search(text, pattern):
    def build_lps(pattern):
        lps = [0] * len(pattern)
        length = 0
        i = 1
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps

    lps = build_lps(pattern)
    i = j = 0

    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == len(pattern):
            return True
        elif i < len(text) and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return False


# ---------- Алгоритм Боєра-Мура ----------
def boyer_moore_search(text, pattern):
    bad_char = {}
    for i in range(len(pattern)):
        bad_char[pattern[i]] = i

    shift = 0
    while shift <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1

        if j < 0:
            return True
        else:
            shift += max(1, j - bad_char.get(text[shift + j], -1))
    return False


# ---------- Алгоритм Рабіна-Карпа ----------
def rabin_karp_search(text, pattern, d=256, q=101):
    n = len(text)
    m = len(pattern)

    if m > n:
        return -1

    h = pow(d, m - 1) % q
    p = 0  # hash для pattern
    t = 0  # hash для text

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                return i

        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            t = (t + q) % q

    return -1


# ---------- Тексти статей ----------
def load_text(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()

text1 = load_text("article1.txt")
text2 = load_text("article2.txt")


# ---------- Підрядки ----------
existing_substring = "алгоритми"
fake_substring = "Ich schleiban austa be clair, es kumpent Madre Monstère Aus-be aus-can-be flaugen, begun be üske but-bair"



# ---------- Функція заміру ----------
def measure(func, text, pattern):
    return timeit.timeit(lambda: func(text, pattern), number=10)


# ---------- Запуск ----------
algorithms = {
    "KMP": kmp_search,
    "Boyer-Moore": boyer_moore_search,
    "Rabin-Karp": rabin_karp_search
}

for name, algo in algorithms.items():
    print(f"\n{name}")
    print("Стаття 1 (існуючий):", measure(algo, text1, existing_substring))
    print("Стаття 1 (вигаданий):", measure(algo, text1, fake_substring))
    print("Стаття 2 (існуючий):", measure(algo, text2, existing_substring))
    print("Стаття 2 (вигаданий):", measure(algo, text2, fake_substring))
