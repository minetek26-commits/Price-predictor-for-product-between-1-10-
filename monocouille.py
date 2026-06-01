import math

Vi = [2.80, 3.10, 3.20, 4.50, 3.550, 5.20, 3.90, 2.70, 4.20, 2.50, 6.80, 3.20, 2.70, 6.10, 3.80]
Vp = [55, 67.7, 20, 53, 15.49, 44.2, 23, 7.3, 32, 36, 32.2, 42, 66.67, 38.98, 47.37]
Vf = [4.350, 5.20, 3.850, 6.90, 4.10, 7.50, 4.80, 2.950, 5.550, 3.40, 8.990, 4.550, 4.50, 8.450, 5.60]

lr = True
while lr:
    xf = float(input("Prix ? ->"))
    rnb = []
    encore = []
    
    if xf == 67:
        lr = False
    elif xf in Vi:
        idx = Vi.index(xf)
        football = Vp[idx]
        result = xf * (1 - (football / 100))
        print("prix reel -> " + str(result))
        print("reduction -> " + str(football))
    else:
        for vb1 in Vi:
            rnb.append(abs(xf - vb1))
        idx = min(range(len(rnb)), key=lambda i: rnb[i])
        football = Vp[idx]
        result = xf * (1 - (football / 100))
        print("prix reel -> " + str(result))
        print("reduction -> " + str(football))