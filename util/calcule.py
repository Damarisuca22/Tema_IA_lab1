def distanta_manhattan_manual(X, Y):
    """
    Calculează distanța Manhattan între doi vectori în mod manual.
    Formula: suma diferențelor absolute dintre componente[cite: 158, 160].

    Args:
        X (list): Primul vector.
        Y (list): Al doilea vector.

    Returns:
        float: Distanța Manhattan.
    """
    return sum(abs(a - b) for a, b in zip(X, Y))