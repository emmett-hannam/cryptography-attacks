import uva_rsa 
import secrets
import time
import random

########################################################### 
# Problem 1: 6-bit Prefix
# Recover the first 6 bits of the secret key
########################################################### 
def problem1(pub_e, pub_n, oracle):
    sk_6bit = 0x00
    #
    # Write your solution here.
    # Call oracle.run_6bits(...) with same or different inputs,
    # and then use the consumed time to recover the 6 bits.
    #
    ct = uva_rsa.rsa_enc(pub_e, pub_n, 0xABCD0123)
    reps = 10000
    start = time.process_time_ns()
    for i in range(reps):
        oracle.run_6bits(ct)
    end = time.process_time_ns()
    avg = int((end - start)/reps) ### print only for testing purpose, not needed in your submission  
    # print(avg)
    if avg < 700:
        return 0
    elif avg > 150000:
        return 0b111111
    sk_6bit = ball1(ct, pub_n, avg)
    return sk_6bit

def ball1(x, N, tim):
    exparr = []
    for i in range(64):
        #b = i << 2042
        reps = 1000
        start = time.process_time_ns()
        for j in range(reps):
            uva_rsa.mod_exp(x, i, N)
        end = time.process_time_ns()
        avg = int((end - start)/reps)
        exparr.append(abs(avg-tim))
    ind = exparr.index(min(exparr))
    # print(exparr)
    # print(ind)
    return ind

def findClosest(time, arr, nBits):
    nB = (2**nBits) - 1
    min_dif = arr[len(arr)-1] - arr[0]
    ind = 0
    for i in range(len(arr)):
        if min_dif > abs(arr[i] - time):
            ind = i
            min_dif = abs(arr[i] - time)
            # print(arr[i], " ", ind)
    return ind

########################################################### 
# Problem 2: 3-bit Prefix (continued)
# Recover the first 3 bits of the secret key
########################################################### 
def problem2(pub_e, pub_n, oracle):
    sk_3bit = 0x00
    #
    # Write your solution here.
    # Call oracle.run(...) with same or different inputs,
    # and then use the consumed time to recover the 3 bits.
    #
    ct = uva_rsa.rsa_enc(pub_e, pub_n, 0xABCD0123)
    reps = 200
    start = time.process_time_ns()
    for i in range(reps):
        oracle.run(ct)
    end = time.process_time_ns()
    avg = int((end - start)/reps)
    # print(avg)  
    #ind = createDs(ct, pub_n, avg)
    ind = ball2(avg, ct, pub_n, 3, 20)

    return ind

def ball2(avg, ct, n, nBits, iter):
    shiftToEnd = 2047
    index = 0
    izero = 0
    iones = 0

    for i in range(nBits):
        izero  = index             <<    (shiftToEnd - i)
        iones  = ((index*2) + 1)   <<    (shiftToEnd - i)
        temp = 0
        # print("0: ", bin(uva_rsa.prefix(izero, 6)))
        # print("1: ", bin(uva_rsa.prefix(iones, 6)))

        avgZeroDiff = 0
        avgOnesDiff = 0

        for l in range(iter):
            if 2**(2047-i-5) > 1:
                temp = random.randint(0, 2**(2047-i-5))
                izero += temp
                temp = random.randint(0, 2**(2047-i-5))
                iones += temp
            else:
                izero += 1
                iones += 0

            time0 = timeTake(ct, izero, n, iter)
            time1 = timeTake(ct, iones, n, iter)

            avgZeroDiff += int(abs(time0 - avg))
            avgOnesDiff += int(abs(time1 - avg))

        avgOnesDiff = int(avgOnesDiff/iter)
        avgZeroDiff = int(avgZeroDiff/iter)

        # print("T: ", bin(uva_rsa.prefix(temp, 6)))
        # print("T0: ", bin(uva_rsa.prefix(izero, 6)), "\t", time0, "\t", avgZeroDiff)
        # print("T1: ", bin(uva_rsa.prefix(iones, 6)), "\t", time1, "\t", avgOnesDiff)

        index  = (index << 1) if avgZeroDiff < avgOnesDiff else (index << 1) + 1

        # print(bin(index))
    return index

def timeTake(x, d, n, reps):
    start = time.process_time_ns()
    for j in range(reps):
        uva_rsa.mod_exp(x, d, n)
    end = time.process_time_ns()
    return int((end - start)/reps)


#DELETE AND RESTART
def createDs(x, N, tim):
    base = 0 
    base8 = []
    b8Avg = []
    for nBits in range(3):
        base8 = [base, base]
        
        base8[0] = (base << 2048 - nBits)
        base8[1] = (base << 2048 - nBits) + (1 << 2048 - nBits)
        for j in range(2048 - nBits - 1):
            temp = random.randint(0,1) << 2048 - nBits - j - 1
            base8[0] += temp
            base8[1] += temp

        reps = 20
        start = time.process_time_ns()
        for j in range(reps):
            uva_rsa.mod_exp(x, base8[0], N)
        end = time.process_time_ns()
        avg1 = int((end - start)/reps)

        start = time.process_time_ns()
        for j in range(reps):
            uva_rsa.mod_exp(x, base8[1], N)
        end = time.process_time_ns()
        avg2 = int((end - start)/reps)

        print((uva_rsa.prefix(base8[0], 8)), ": ", avg1)
        print((uva_rsa.prefix(base8[1], 8)), ": ", avg2)
        print()

        if abs(avg1 - tim) < abs(avg2 - tim):
            base = base8[0] >> 2048 - nBits - 2
            print("Base ", base)
        else:
            base = base8[1] >> 2048 - nBits - 2
            print("Base ", base)
    return base


    
        
########################################################### 
# Problem 3: The whole 2048 bits
# Recover the (roughly) 2048 bits of the secret key
########################################################### 
def problem3(pub_e, pub_n, oracle):
    sk = 0x00
    #
    # Write your solution here.
    # Call oracle.run(...) with same or different inputs,
    # and then use the consumed time to recover the secret key.
    #
    ct = uva_rsa.rsa_enc(pub_e, pub_n, 0xABCD0123)
    
    reps = 50
    start = time.process_time_ns()
    for i in range(reps):
        oracle.run(ct)
    end = time.process_time_ns()
    avg = (end - start)/reps ### print only for testing purpose, not needed in your submission  

    d =  ball2(avg,ct,pub_n, 2048, 1)

    while uva_rsa.rsa_dec(d, pub_n, ct) != 0xABCD0123:
        d =  ball2(avg,ct,pub_n, 2048, 1)

    return d

########################################################### 
# Some examples and test cases.
# You shall write your own tests, but you do not need to
# submit them (only the above three functions are graded).
########################################################### 
if __name__ == '__main__':
    # A sample key, 2048-bits
    key1 = {"e": 65537,
        "n": 26334846008439167556765994336545761339068098619101850421771908459419918602128141355234077943248935530058859245371916765929458717691408496374069803243864206525054456891054239459424634162712907872176687992073038190824711743119057398524481757063408686486317239808826593650469866307923539528308953119230902384306178943542441126686061578352279102334653866502920311536313397546287885026738627086034614799371467801646963827587890747711299932470791488642354928910842955461742067813873505900679667440625963269380243732319252322289624537679679000548719937080897079171234468074929759669376046003568677119493377927698383184444971,
        "d": 4150452954516788305322334373505934224092414147025341858259381425646659178605691706486212654370727684626846117494529293210823262969746501329504015330861438248564932422166878714870792714969678806278402238259157411843640134215067682273010431589510827287426792759999212883054785908980030403151122652491713875272966953950697706468122810899702465849201975767642644740088526762001961677935216877828845320587721250185528209814840248616253000685484141272453417580384407258920262649904440074465914446977660642607238586680208905768616792883391776390693711645020742189552372320510460581645319646313943217496379479242398240521369}
    # Random key generation, 2048-bits:
    # key = uva_rsa.rsa_gen()
    key = key1
    
    # # Problem 1
    # print("Problem 1:")
    # oracle = uva_rsa.DecryptOracleA(key["d"], key["n"])
    # if problem1(key["e"], key["n"], oracle) == uva_rsa.prefix(key["d"], 6):
    #     print("Problem 1 correct")

    # # Problem 2
    # print("Problem 2:")
    # # print(bin(uva_rsa.prefix(key["d"], 3)))
    # oracle = uva_rsa.DecryptOracleB(key["d"], key["n"])
    # if problem2(key["e"], key["n"], oracle) == uva_rsa.prefix(key["d"], 3):
    #     print("Problem 2 correct")

    # # Problem 3
    # print("Problem 3:")
    # oracle = uva_rsa.DecryptOracleB(key["d"], key["n"])
    # if problem3(key["e"], key["n"], oracle) == key["d"]:
    #     print("Problem 3 correct")
