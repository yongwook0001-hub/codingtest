def solution(arr1, arr2):
    answer = []

    # arr1의 i번째 행과 arr2의 j번째 열의 곱
    # arr1은 행 i 고정 + 가로로 k 이동 -> arr1[i][k]
    # arr2는 열 j 고정 + 세로로 k 이동 -> arr2[k][j]
    def multi(i, j):
        result = 0
        for k in range(len(arr1[i])):
            result += arr1[i][k] * arr2[k][j]
        return result

    # 결과 크기 = arr1의 행 수 x arr2의 열 수
    for i in range(len(arr1)):
        row = []                        # 결과의 i번째 줄
        for j in range(len(arr2[0])):
            row.append(multi(i, j))
        answer.append(row)              # 줄 단위로 넣어서 2차원 유지

    return answer
