import numpy as np

def divide_on_feature(X, feature_i, threshold):
    X = np.array(X)
    subset_true = []
    subset_false= []

    for row in X:
        if row[feature_i]>= threshold:
            subset_true.append(row)
        else:
            subset_false.append(row)
    n_cols = X.shape[1]
    
    subset_true = np.array(subset_true) if subset_true else np.empty((0, n_cols), dtype=X.dtype)
    subset_false = np.array(subset_false) if subset_false else np.empty((0, n_cols), dtype=X.dtype)

    return [subset_true, subset_false]
    pass