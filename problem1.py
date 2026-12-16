from collections import defaultdict



def sliding_window(arr):
    left = 0
    window_state = defaultdict(int)
    right = 0
    best_result = 0

    for right in range(len(arr)):
        window_state[arr[right]] += 1

        while window_state[arr[right]]>1:
            window_state[arr[left]] -= 1
            if(window_state[arr[left]]==0):
                del window_state[arr[left]]

            left += 1

        best_result = max(best_result, right-left+1)

    return best_result
