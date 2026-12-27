"""Itinerary Optimizer - nearest neighbour + 2-opt route improvement."""
import math, itertools
PLACES={"Hotel":(0,0),"Museum":(2,3),"Fort":(6,1),"Market":(3,5),"Lake":(8,6),
        "Temple":(1,7),"Garden":(5,8),"Palace":(9,2)}
VISIT_MIN={"Museum":90,"Fort":120,"Market":60,"Lake":45,"Temple":40,"Garden":50,"Palace":100}

def dist(a,b):
    (x1,y1),(x2,y2)=PLACES[a],PLACES[b]; return math.hypot(x1-x2,y1-y2)

def tour_length(tour):
    return sum(dist(tour[i],tour[i+1]) for i in range(len(tour)-1))

def nearest_neighbour(start="Hotel"):
    remaining=set(PLACES)-{start}; tour=[start]
    while remaining:
        nxt=min(remaining,key=lambda p:dist(tour[-1],p)); tour.append(nxt); remaining.remove(nxt)
    return tour

def two_opt(tour):
    improved=True
    while improved:
        improved=False
        for i in range(1,len(tour)-2):
            for j in range(i+1,len(tour)):
                cand=tour[:i]+list(reversed(tour[i:j+1]))+tour[j+1:]
                if tour_length(cand)<tour_length(tour)-1e-9:
                    tour=cand; improved=True
    return tour

def schedule(tour, speed_kmh=25, start_hour=9):
    clock=start_hour*60; rows=[]
    for i,place in enumerate(tour):
        if i: clock+=dist(tour[i-1],place)/speed_kmh*60
        arrive=clock; clock+=VISIT_MIN.get(place,0)
        rows.append((place,f"{int(arrive//60):02d}:{int(arrive%60):02d}",VISIT_MIN.get(place,0)))
    return rows

def main():
    nn=nearest_neighbour(); opt=two_opt(nn[:])
    print("Itinerary Optimizer Demo")
    print(f"Nearest-neighbour: {' -> '.join(nn)}  ({tour_length(nn):.1f} km)")
    print(f"After 2-opt:       {' -> '.join(opt)}  ({tour_length(opt):.1f} km)")
    print("\nOptimised schedule:")
    for place,arrive,mins in schedule(opt):
        print(f"  {arrive}  {place:<8} visit {mins} min")

if __name__=="__main__": main()
