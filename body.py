import numpy as np

G = 1

class Body:
    def __init__(self, mass, position, velocity, id=None):
        self.mass = mass
        self.r = np.array(position, dtype=float)
        self.v = np.array(velocity, dtype=float)
        self.a = np.zeros_like(self.r)
        self.id = id
        
def acceleration(bodies, i):
    ri = bodies[i].r
    ai = np.zeros_like(ri)
    
    for j, body_j in enumerate(bodies):
        if j == i:
            continue
        
        r_ji = body_j.r - ri
        distance = np.linalg.norm(r_ji)
        
        ai += G * body_j.mass * r_ji / distance ** 3
        
    return ai

P = Body( # Sun
    100, 
    [0,0], 
    [0,0], 
    'P'
    )
Q = Body( # Earth
    5, 
    [10,0], 
    [0,0], 
    'Q'
    )
R = Body( # Moon
    1, 
    [12,2], 
    [0,0], 
    'R'
    )

bodies = [P, Q, R]

P.a = acceleration(bodies, bodies.index(P))
Q.a = acceleration(bodies, bodies.index(Q))
R.a = acceleration(bodies, bodies.index(R))

print(P.a, Q.a, R.a)
