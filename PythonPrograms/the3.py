import math
def forward_pass(Network, X):
    for z, i in enumerate(Network):
        if i[0][0] == 'r':
            a = 0
            while a < len(X):
                X[a] = max(0, X[a])
                a = a + 1

        elif i[0][0] == 's':
            b = 0
            while b < len(X):
                if X[b] < -700:
                    X[b] = 0
                elif X[b] > 700:
                    X[b] = 1
                elif X[b] > -700 and X[b] < 700:
                    X[b] = 1 / (1 + math.exp(-X[b]))
                b = b + 1

        elif i[0][0] == 'l':
            size1=len(Network[z][1])
            size2=len(Network[z][1][0])
            c = 0
            lst = []
            while c < size1:
                result = 0
                d = 0
                while d < size2:
                    result = result + X[d] * Network[z][1][c][d]
                    d = d + 1
                lst = lst + [result]
                c = c + 1
            X = lst
    return X