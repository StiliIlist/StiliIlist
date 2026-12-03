"""Independent synthetic operations analytics reference models (stdlib only)."""
import math, random, statistics as st

def moving_average(series,n):
    if not 1<=n<=len(series): raise ValueError("invalid window")
    return st.mean(series[-n:])

def exponential_smoothing(series,alpha):
    if not series or not 0<=alpha<=1: raise ValueError("invalid input")
    f=series[0]
    for a in series[1:]: f=alpha*a+(1-alpha)*f
    return f

def regression(x,y):
    if len(x)!=len(y) or len(x)<2 or st.variance(x)==0: raise ValueError("invalid regression")
    slope=st.covariance(x,y)/st.variance(x)
    return st.mean(y)-slope*st.mean(x),slope

def monte_carlo(seed=98765,n=10000):
    if n<=0: raise ValueError("invalid trial count")
    rng=random.Random(seed)
    # Discrete daily demand: 80,100,120 with equal probabilities, capacity 100.
    shortage=[max(0,rng.choice([80,100,120])-100) for _ in range(n)]
    return st.mean(shortage),sum(v>0 for v in shortage)/n

def transport_2x2(s1,s2,d1,d2,c):
    # Balanced continuous 2x2 transportation LP; evaluate both feasible endpoints.
    if min(s1,s2,d1,d2)<0 or s1+s2!=d1+d2: raise ValueError("balanced nonnegative quantities required")
    lo=max(0,d1-s2); hi=min(s1,d1)
    candidates=[(x,s1-x,d1-x,s2-d1+x) for x in (lo,hi)]
    return min((sum(a*b for a,b in zip(q,c)),q) for q in candidates)

def inventory(d,s,h,mean,sd,lead,z=1.645):
    if min(d,s,h,lead)<=0 or min(mean,sd,z)<0: raise ValueError("invalid input")
    return math.sqrt(2*d*s/h),math.ceil(mean*lead+z*sd*math.sqrt(lead))

def bullwhip(demand,orders):
    if len(demand)!=len(orders) or len(demand)<2 or st.variance(demand)==0: raise ValueError("invalid series")
    return st.variance(orders)/st.variance(demand)

def xbar_limits(grand_mean,rbar,a2):
    if min(rbar,a2)<0: raise ValueError("invalid input")
    return grand_mean-a2*rbar,grand_mean+a2*rbar

def availability(mtbf,mttr):
    if mtbf<=0 or mttr<0: raise ValueError("invalid input")
    return mtbf/(mtbf+mttr)

def capacity(demand,station_rates):
    if demand<0 or not station_rates or min(station_rates)<=0: raise ValueError("invalid input")
    bottleneck=min(station_rates)
    return bottleneck,demand/bottleneck

def scenario_profit(volume,price,variable,fixed):
    if min(volume,price,variable,fixed)<0: raise ValueError("invalid input")
    return volume*(price-variable)-fixed

def main():
    assert moving_average([10,20,30],2)==25
    assert exponential_smoothing([10,20,30],0.5)==22.5
    assert regression([1,2,3],[3,5,7])==(1,2)
    short,prob=monte_carlo()
    assert 6<short<7.4 and 0.30<prob<0.37
    cost,allocation=transport_2x2(30,20,20,30,[2,5,6,1])
    assert cost==110 and allocation==(20,10,0,20)
    q,rop=inventory(5200,50,5,100,20,2)
    assert round(q,2)==322.49 and rop==247
    assert bullwhip([10,20,30],[20,40,60])==4
    assert xbar_limits(10,2,0.5)==(9,11)
    assert math.isclose(availability(100,2),100/102)
    assert capacity(90,[120,100,110])==(100,0.9)
    assert scenario_profit(100,15,8,500)==200
    print("PASS: 11 analytical reference checks (10 topic areas)")
    print("Seeded simulation:",short,prob)
if __name__=="__main__": main()
