def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    means = []
    rows = len(matrix)
    columns = len(matrix[0])

    if mode == "row":
        for i in range(rows):
            row=matrix[i]

            row_sum = sum(row)
            row_mean = row_sum/len(row)
        
            means.append(row_mean)

    elif mode == "column":
        for j in range(columns):
            column = []

            for i in range(rows):
                column.append(matrix[i][j])
                col_sum = sum(column)
                col_mean = col_sum/len(column)

            means.append(col_mean)


    return means