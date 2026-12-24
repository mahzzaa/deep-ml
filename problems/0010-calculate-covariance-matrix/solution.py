def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    m = len(vectors)
    n = len(vectors[0])

    means = [sum(row)/n for row in vectors]

    return[
            [
                sum(
                    (vectors[i][k] - means[i]) *  
                    (vectors[j][k] - means[j]) 
                    for k in range(n) 
                ) / (n-1)
                for j in range(m)
            ]
            for i in range(m)
    ]