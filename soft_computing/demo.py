import random 
pop=[random.randint(0,31) for _ in range(4)]
def fitness(x): return x**2

for _ in range(5):
    pop=sorted(pop,key=fitness,reverse=True)
    child=(pop[0]+pop[1])//2
    pop[-1]=child
print("\n10A Best GA Solution:",pop[0])