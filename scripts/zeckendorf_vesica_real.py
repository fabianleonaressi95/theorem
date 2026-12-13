#!/usr/bin/env python3
"""Binary/Zeckendorf and vesica coordinates for arbitrary finite real datasets."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from math import acos, pi, sqrt

def _fraction(x):
    if isinstance(x, bool): raise TypeError("bool is not a numeric datum")
    if isinstance(x, Fraction): return x
    if isinstance(x, int): return Fraction(x)
    if isinstance(x, (str, Decimal)):
        try: return Fraction(x)
        except (ValueError, ZeroDivisionError): return None
    return None

def _decimal(x, precision=100):
    if isinstance(x, bool): raise TypeError("bool is not a numeric datum")
    with localcontext() as c:
        c.prec=precision
        if isinstance(x, Decimal): y=x
        elif isinstance(x, Fraction): y=Decimal(x.numerator)/Decimal(x.denominator)
        elif isinstance(x, int): y=Decimal(x)
        elif isinstance(x, float): y=Decimal(str(x))
        elif isinstance(x, str):
            y=Decimal(x) if "/" not in x else _decimal(Fraction(x), precision)
        else: raise TypeError(f"unsupported input type: {type(x).__name__}")
        if not y.is_finite(): raise ValueError("input must be finite")
        return +y

def fibonacci_weights(n):
    if n < 1: return []
    if n == 1: return [1]
    f=[1,2]
    while f[-1]+f[-2] <= n: f.append(f[-1]+f[-2])
    return f

def zeckendorf(n):
    if isinstance(n,bool) or not isinstance(n,int): raise TypeError("integer required")
    r=abs(n); out=[]
    for f in reversed(fibonacci_weights(r)):
        if f<=r: out.append(f); r-=f
    if r: raise ArithmeticError("greedy decomposition failed")
    return tuple(reversed(out))

def coordinate(x, precision=100):
    q=_fraction(x)
    if q is not None:
        s=-1 if q<0 else (1 if q>0 else 0)
        a=abs(q); t=a/(1+a)
        return s,t,t
    y=_decimal(x,precision); s=-1 if y<0 else (1 if y>0 else 0)
    with localcontext() as c:
        c.prec=precision
        t=abs(y)/(1+abs(y))
    return s,t,None

def binary_digits(t,n):
    if n<0 or not 0<=t<1: raise ValueError("need n>=0 and 0<=t<1")
    if isinstance(t,Fraction):
        r=t; out=[]
        for _ in range(n):
            r*=2; b=int(r); out.append(str(b)); r-=b
        return "".join(out)
    with localcontext() as c:
        c.prec=max(80,n+30); r=Decimal(t); out=[]
        for _ in range(n):
            r*=2; b=int(r); out.append(str(b)); r-=b
        return "".join(out)

def golden_digits(t,n):
    """Greedy fractional expansion in base phi; this is not integer Zeckendorf."""
    if n<0: raise ValueError("n must be nonnegative")
    with localcontext() as c:
        c.prec=max(100,n+50)
        r=Decimal(t.numerator)/Decimal(t.denominator) if isinstance(t,Fraction) else Decimal(t)
        if not 0<=r<1: raise ValueError("need 0<=t<1")
        phi=(1+Decimal(5).sqrt())/2; out=[]
        for _ in range(n):
            r*=phi; b=int(r)
            if b not in (0,1): raise ArithmeticError("invalid golden digit")
            out.append(str(b)); r-=b
        return "".join(out)

def vesica_measure(x,digits=32,precision=100):
    """For equal circles radius R, set center distance d=2R*|x|/(1+|x|)."""
    if digits<1: raise ValueError("digits must be positive")
    sign,t,exact=coordinate(x,precision)
    td=_decimal(t,precision)
    with localcontext() as c:
        c.prec=precision
        chord_sq=1-t*t if isinstance(t,Fraction) else 1-td*td
    u=float(td); chord=sqrt(max(0.0,1-u*u))
    area=2/pi*(acos(u)-u*chord)
    return {"input":str(x),"sign":sign,"t_exact":str(exact) if exact is not None else None,
            "t_decimal":str(td),"center_distance_over_2R":str(td),
            "chord_ratio_L_over_2R":chord,
            "chord_ratio_squared_exact":str(chord_sq) if exact is not None else None,
            "lens_area_over_piR2":area,"binary_fraction_prefix":binary_digits(t,digits),
            "golden_fraction_prefix":golden_digits(t,digits),
            "digit_count":digits,"precision_decimal_digits":precision}

def integer_data(n):
    z=zeckendorf(n)
    return {"integer":n,"binary_abs":format(abs(n),"b"),"sign":(n>0)-(n<0),
            "zeckendorf":z,"zeckendorf_weight":len(z),
            "fibonacci_number":bool(n and abs(n) in fibonacci_weights(abs(n)))}

def analyze_set(values,digits=32):
    """Finite arbitrary iterable; duplicates and input order are preserved."""
    xs=list(values)
    if not xs: return {"count":0,"rows":[],"integer_distribution":{}}
    rows=[]; weights=Counter(); signs=Counter(); fib=nf=0; areas=[]; chords=[]
    for x in xs:
        m=vesica_measure(x,digits); row={"vesica":m}; n=None
        if isinstance(x,int) and not isinstance(x,bool): n=x
        elif isinstance(x,Fraction) and x.denominator==1: n=x.numerator
        elif isinstance(x,str):
            try:
                q=Fraction(x)
                if q.denominator==1: n=q.numerator
            except (ValueError,ZeroDivisionError): pass
        if n is not None:
            z=integer_data(n); row["integer"]=z; weights[z["zeckendorf_weight"]]+=1
            if z["fibonacci_number"]: fib+=1
            else: nf+=1
        signs[m["sign"]]+=1; areas.append(m["lens_area_over_piR2"])
        chords.append(m["chord_ratio_L_over_2R"]); rows.append(row)
    return {"count":len(xs),"rows":rows,"integer_distribution":dict(sorted(weights.items())),
            "fibonacci_integer_count":fib,"non_fibonacci_integer_count":nf,
            "sign_distribution":dict(signs),"mean_vesica_area_ratio":sum(areas)/len(areas),
            "mean_chord_ratio":sum(chords)/len(chords),"digit_count":digits}

if __name__=="__main__":
    from fractions import Fraction
    sample=[0,7,8,11,13,22,34,55,64,100,144,200,Fraction(3,4),Fraction(-2,3),"1.4142135623730951"]
    for row in analyze_set(sample,24)["rows"]:
        v=row["vesica"]
        print(v["input"],v["t_decimal"],v["binary_fraction_prefix"],v["golden_fraction_prefix"],v["chord_ratio_L_over_2R"],v["lens_area_over_piR2"])
