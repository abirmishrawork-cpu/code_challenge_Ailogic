def charReplacer(s, k):
    count = [0] * 26
    left = 0
    max_freq = 0
    res = 0

    for right in range(len(s)):
        idx = ord(s[right]) - ord('A')
        count[idx] += 1
        max_freq = max(max_freq, count[idx])

        while (right - left + 1) - max_freq > k:
            count[ord(s[left]) - ord('A')] -= 1
            left += 1

        res = max(res, right - left + 1)

    return res

# print(charReplacer("ABAB", 2))
# print(charReplacer("AABABBA", 1))
# print(charReplacer("BBCCAADDA", 4))

if __name__ == "__main__":
    s = input().strip()
    k = int(input().strip())
    print(charReplacer(s, k))