import time
from uva_random import UvaRandom
import secrets

########################################################### 
# Problem 1: Bad seed
# Use the given input to fully recover the seed.
########################################################### 
def recover_seed(date_seeded, first_rand):
    seed = date_seeded
    
    png = UvaRandom(seed).rand()
    for i in range(86400): 
        if first_rand == png:
            return seed
        seed += 1
        png = UvaRandom(seed).rand()
    seed = date_seeded
    png = UvaRandom(seed).rand()
    for i in range(86400):
        if first_rand == png:
            return seed
        seed -= 1
        png = UvaRandom(seed).rand()

    return 0

########################################################### 
# Problem 2: Good prediction 
# Use the given input to fully recover the seed.
########################################################### 
def predict_next_rand(observed_rand):

    #Invert function
    t_minv =  3583556353
    d_rand = [0]*len(observed_rand)

    #Get array states
    for i in range(len(observed_rand)):
        d_rand[i] = ((observed_rand[i] - 0x2024)*t_minv) & 0xFFFFFFFF

    #Handle twisting to determine next value
    __upper_mask = 0xFFFF0000
    __lower_mask = 0x0000FFFF
    n = len(observed_rand) - 624
    x = (d_rand[n] & __upper_mask) + (d_rand[(n+1)%624] & __lower_mask)
    xA = x >> 1
    if x % 2 != 0:
        xA = xA ^ 0x9908B0DF
    #Determine next array state value 
    next_se = d_rand[(n + 397) % 624] ^ xA
    #Determine next random value from that state value
    next_rand = next_se*0x4501+0x2024&0xFFFFFFFF

    return next_rand

########################################################### 
# Some examples and test cases.
# You should write your own tests, but you do not need to
# submit them (only the above two functions are graded).
########################################################### 
if __name__ == '__main__':
    # Problem 1
    print("Problem 1:")
    date1 = 1706763600 # Feb 1, 2024, 12:00:00am
    seed1 = 1706809528 # some time in Feb 1, 2024
    rng1 = UvaRandom(seed1)
    r1 = rng1.rand()
    if recover_seed(date1, r1) == seed1:
        print("Sample 1.1 correct")

    # Problem 2
    print("Problem 2:")
    rng2 = UvaRandom(3495749209) # a bad (fixed) seed
    observed_rand = [0]*650
    for i in range(650):
        observed_rand[i] = rng2.rand()
    next_rand = rng2.rand()
    if predict_next_rand(observed_rand) == next_rand:
        print("Sample 2.1 correct")
    rng2 = UvaRandom(0x4501) # another bad (fixed) seed
    observed_rand = [0]*650
    for i in range(650):
        observed_rand[i] = rng2.rand()
    next_rand = rng2.rand()
    if predict_next_rand(observed_rand) == next_rand:
        print("Sample 2.2 correct")
    seed2 = secrets.randbits(32) # a secure seed
    rng2 = UvaRandom(seed2)
    observed_rand = [0]*650
    for i in range(650):
        observed_rand[i] = rng2.rand()
    next_rand = rng2.rand()
    if predict_next_rand(observed_rand) == next_rand:
        print("Another seed correct")

