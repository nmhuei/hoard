import time

def babai_cvp(B_mat, target):
    # Gram-Schmidt orthogonalization
    M = B_mat.LLL()
    # Babai nearest plane
    G, _ = M.gram_schmidt()
    t = vector(QQ, target)
    v = vector(QQ, [0]*len(target))
    for i in reversed(range(M.nrows())):
        c = (t * G[i]) / (G[i] * G[i])
        c = round(c)
        t -= c * M[i]
        v += c * M[i]
    return v

# Let's test this in our synthetic setup
