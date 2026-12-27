def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    n_features = len(vectors)
    n_obs = len(vectors[0])

    means = [sum(feat) / n_obs for feat in vectors]

    centered = [
        [val - means[i] for val in vectors[i]] for i in range(n_features)
    ]
    cov = []
    for i in range(n_features):
        row = []
        for j in range(n_features):
            total = 0.0
            for k in range(n_obs):
                total += centered[i][k] * centered[j][k]
            row.append(total / (n_obs - 1))
        cov.append(row)
    return cov