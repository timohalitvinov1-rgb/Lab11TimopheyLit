def f(s: str) -> tuple[int, str]:
    last_seen[c] 
    last_seen = {}          
    left = 0
    best_len = 0
    best_start = 0

    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right

        if right - left + 1 > best_len:
            best_len = right - left + 1
            best_start = left

    return best_len, s[best_start:best_start + best_len]