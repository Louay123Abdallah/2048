def ln(x):
    F=x-1
    L=1
    B=F/L
    while not(abs(F/L)<=0.000001):
        A=B
        F*=-(x-1)
        L+=1
        B=A+F/L
    return B
def log2(x):
    ln2=0.693147180
    if 0<x<=2:
        return ln(x)/ln2
    else:
        return 1+log2(x/2)