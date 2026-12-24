import math

def analyze(h, values, order=None):
    if len(h)!=len(values) or len(h)<3: raise ValueError('need at least three paired levels')
    if any(not math.isfinite(x) or x<=0 for x in h): raise ValueError('spacings must be finite and positive')
    if any(not math.isfinite(x) for x in values): raise ValueError('values must be finite')
    pairs=sorted(zip(h,values), reverse=True)
    if any(pairs[i][0]<=pairs[i+1][0] for i in range(len(pairs)-1)): raise ValueError('spacings must be unique')
    ratios=[pairs[i][0]/pairs[i+1][0] for i in range(len(pairs)-1)]
    if max(ratios)-min(ratios)>1e-8: raise ValueError('uniform refinement ratio required')
    r=ratios[0]
    if r<=1: raise ValueError('refinement ratio must exceed one')
    hs,ys=zip(*pairs); diffs=[ys[i]-ys[i+1] for i in range(len(ys)-1)]
    if order is None:
        if len(diffs)<2 or diffs[0]*diffs[1]<=0: raise ValueError('cannot infer order from nonmonotone differences')
        order=math.log(abs(diffs[0]/diffs[1]))/math.log(r)
    if not math.isfinite(order) or order<=0: raise ValueError('order must be positive')
    estimate=ys[-1]+(ys[-1]-ys[-2])/(r**order-1)
    return {'ratio':r,'observed_order':math.log(abs(diffs[0]/diffs[1]))/math.log(r) if len(diffs)>1 and diffs[0]*diffs[1]>0 else None,'assumed_order':order,'extrapolated_limit':estimate,'levels':len(hs)}
