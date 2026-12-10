# ==================================================
# CRYPTOGRAPHY SCAVENGER HUNT 
# Elliptic Curve Cryptography - Bitcoin secp256k1
# No external libraries required
# ==================================================

# --------------------------------------------------
# Bitcoin elliptic curve: y^2 = x^3 + 7 (mod p)
# --------------------------------------------------

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F

G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
)


# --------------------------------------------------
# Elliptic curve addition
# --------------------------------------------------

def add(P, Q):

    if P is None:
        return Q

    if Q is None:
        return P

    x1, y1 = P
    x2, y2 = Q

    if x1 == x2 and (y1 + y2) % p == 0:
        return None

    if P == Q:
        m = (3 * x1**2) * pow(2 * y1, -1, p)
    else:
        m = (y2 - y1) * pow(x2 - x1, -1, p)

    m = m % p

    x3 = (m**2 - x1 - x2) % p
    y3 = (m * (x1 - x3) - y1) % p

    return (x3, y3)


# --------------------------------------------------
# Elliptic curve multiplication (double and add)
# --------------------------------------------------

def multiply(k, G):

    Q = None

    while k > 0:

        if k % 2 == 1:
            Q = add(Q, G)

        G = add(G, G)
        k = k // 2

    return Q


# --------------------------------------------------
# Two public Keys

## Q1 = (?,?)

## Q2 = (?,?)



# --------------------------------------------------
# Interdimensional Transmission 
#
# Walk along the elliptic curve starting at G.
# Count the number of steps until reaching Q1 or Q2.
#
# G, 2G, 3G, 4G, 5G, ...Infinity Steps
# --------------------------------------------------

Q = G

steps = 100

for k in range(1, steps):

    if Q == Q1:
        print("AES key fragment:", k)

    if Q == Q2:
        print("Interdimensional WiFi password:", k)

    Q = add(Q, G)




# ==================================================
# ==================================================
#
# CLASSIFIED: INTERDIMENSIONAL TRANSMISSION
#
# Two secrets have been hidden along Bitcoin's
# elliptic curve.
#
# Q1: A fragment of the AES encryption key.
# Q2: The interdimensional WiFi password.
#
# Begin at the generator point G.
# Count your steps.
# Neither destination is a trillion steps away. Hopefully.
#
#
# ==================================================
