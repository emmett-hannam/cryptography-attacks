def hexprint(x):
    print(hex(x))

class UvaRandom:
    __t, __c = 0x4501, 0x2024
    __n = 624
    __m = 397
    __upper_mask = 0xFFFF0000
    __lower_mask = 0x0000FFFF

    def __init__(self, seed):
        self.__state = [0] * self.__n
        self.__index = self.__n
        self.__state[0] = seed & 0xFFFFFFFF
        for i in range(1, self.__n-1):
            self.__state[i] = (1812433253 * (self.__state[i - 1] ^ (self.__state[i - 1] >> 30)) + i) & 0xFFFFFFFF

    def rand(self):
        if self.__index >= self.__n:
            self.__twist()
        y = self.__state[self.__index]
        self.__index = self.__index + 1
        y = y * self.__t + self.__c
        return y & 0xFFFFFFFF

    def __twist(self):
        for i in range(self.__n):
            x = (self.__state[i] & self.__upper_mask) + (self.__state[(i + 1) % self.__n] & self.__lower_mask)
            xA = x >> 1
            if x % 2 != 0:
                xA = xA ^ 0x9908B0DF
            self.__state[i] = self.__state[(i + self.__m) % self.__n] ^ xA
        self.__index = 0

# Example usage:
if __name__ == '__main__':
    rng = UvaRandom(20240201)  # Seed the generator (this is clearly a bad seed)
    random_number = rng.rand()
    hexprint(random_number)
