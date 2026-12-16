from collections import defaultdict

def longest_substring_K(s:str, k:int)->int:
    left = 0
    window_state = defaultdict(int)
    right = 0
    replacements_needed = 0
    best_result = 0

    for right in range(len(s)):
        window_state[s[right]] += 1


        while right-left+1 - max(window_state.values()) > k :
            window_state[s[left]] -= 1
            if window_state[s[left]]==0:
                del window_state[s[left]]

            left += 1

        best_result = max(best_result, right-left+1)


    return best_result
