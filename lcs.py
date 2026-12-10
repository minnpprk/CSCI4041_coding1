def build_table(before, after):
    m = len(before)
    n = len(after)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if before[i - 1] == after[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    return dp


def find_lcs(before, after, dp):
    result = []

    i = len(before)
    j = len(after)

    while i > 0 and j > 0:
        if before[i - 1] == after[j - 1]:
            result.append(before[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    result.reverse()
    return result
