# MEA Implementation in Python

import random

# =============================
# Key Generation: 35 tri-modular 3x3 matrices (determinant = 3)
# =============================

def det_3x3(mat):
    """Compute determinant of a 3x3 matrix of integers."""
    a,b,c = mat[0]
    d,e,f = mat[1]
    g,h,i = mat[2]
    return (a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g))

def generate_tri_modular_matrices(n):
    """
    Generate n 3x3 matrices with determinant exactly 3 (tri-modular matrices).
    We pick random integer entries and test det = 3:contentReference[oaicite:9]{index=9}.
    """
    mats = []
    while len(mats) < n:
        # generate random 3x3 matrix with small integer entries
        # for simplicity, use range [-10, 20]; adjust as needed for variety
        mat = [[random.randint(0, 100) for _ in range(3)] for _ in range(3)]
        if det_3x3(mat) == 3:
            mats.append(mat)
    return mats

# Example key generation (35 matrices)
random.seed(0)  # for reproducibility
KEY_MATRICES = generate_tri_modular_matrices(35)  # K1..K35:contentReference[oaicite:10]{index=10}

# =============================
# AES S-Box and Inverse S-Box (Rijndael S-box)
# =============================

# Rijndael forward S-box (256 values)
S_BOX = [
    0x63,0x7c,0x77,0x7b,0xf2,0x6b,0x6f,0xc5,0x30,0x01,0x67,0x2b,0xfe,0xd7,0xab,0x76,
    0xca,0x82,0xc9,0x7d,0xfa,0x59,0x47,0xf0,0xad,0xd4,0xa2,0xaf,0x9c,0xa4,0x72,0xc0,
    0xb7,0xfd,0x93,0x26,0x36,0x3f,0xf7,0xcc,0x34,0xa5,0xe5,0xf1,0x71,0xd8,0x31,0x15,
    0x04,0xc7,0x23,0xc3,0x18,0x96,0x05,0x9a,0x07,0x12,0x80,0xe2,0xeb,0x27,0xb2,0x75,
    0x09,0x83,0x2c,0x1a,0x1b,0x6e,0x5a,0xa0,0x52,0x3b,0xd6,0xb3,0x29,0xe3,0x2f,0x84,
    0x53,0xd1,0x00,0xed,0x20,0xfc,0xb1,0x5b,0x6a,0xcb,0xbe,0x39,0x4a,0x4c,0x58,0xcf,
    0xd0,0xef,0xaa,0xfb,0x43,0x4d,0x33,0x85,0x45,0xf9,0x02,0x7f,0x50,0x3c,0x9f,0xa8,
    0x51,0xa3,0x40,0x8f,0x92,0x9d,0x38,0xf5,0xbc,0xb6,0xda,0x21,0x10,0xff,0xf3,0xd2,
    0xcd,0x0c,0x13,0xec,0x5f,0x97,0x44,0x17,0xc4,0xa7,0x7e,0x3d,0x64,0x5d,0x19,0x73,
    0x60,0x81,0x4f,0xdc,0x22,0x2a,0x90,0x88,0x46,0xee,0xb8,0x14,0xde,0x5e,0x0b,0xdb,
    0xe0,0x32,0x3a,0x0a,0x49,0x06,0x24,0x5c,0xc2,0xd3,0xac,0x62,0x91,0x95,0xe4,0x79,
    0xe7,0xc8,0x37,0x6d,0x8d,0xd5,0x4e,0xa9,0x6c,0x56,0xf4,0xea,0x65,0x7a,0xae,0x08,
    0xba,0x78,0x25,0x2e,0x1c,0xa6,0xb4,0xc6,0xe8,0xdd,0x74,0x1f,0x4b,0xbd,0x8b,0x8a,
    0x70,0x3e,0xb5,0x66,0x48,0x03,0xf6,0x0e,0x61,0x35,0x57,0xb9,0x86,0xc1,0x1d,0x9e,
    0xe1,0xf8,0x98,0x11,0x69,0xd9,0x8e,0x94,0x9b,0x1e,0x87,0xe9,0xce,0x55,0x28,0xdf,
    0x8c,0xa1,0x89,0x0d,0xbf,0xe6,0x42,0x68,0x41,0x99,0x2d,0x0f,0xb0,0x54,0xbb,0x16
]

# Rijndael inverse S-box
INV_S_BOX = [
    0x52,0x09,0x6a,0xd5,0x30,0x36,0xa5,0x38,0xbf,0x40,0xa3,0x9e,0x81,0xf3,0xd7,0xfb,
    0x7c,0xe3,0x39,0x82,0x9b,0x2f,0xff,0x87,0x34,0x8e,0x43,0x44,0xc4,0xde,0xe9,0xcb,
    0x54,0x7b,0x94,0x32,0xa6,0xc2,0x23,0x3d,0xee,0x4c,0x95,0x0b,0x42,0xfa,0xc3,0x4e,
    0x08,0x2e,0xa1,0x66,0x28,0xd9,0x24,0xb2,0x76,0x5b,0xa2,0x49,0x6d,0x8b,0xd1,0x25,
    0x72,0xf8,0xf6,0x64,0x86,0x68,0x98,0x16,0xd4,0xa4,0x5c,0xcc,0x5d,0x65,0xb6,0x92,
    0x6c,0x70,0x48,0x50,0xfd,0xed,0xb9,0xda,0x5e,0x15,0x46,0x57,0xa7,0x8d,0x9d,0x84,
    0x90,0xd8,0xab,0x00,0x8c,0xbc,0xd3,0x0a,0xf7,0xe4,0x58,0x05,0xb8,0xb3,0x45,0x06,
    0xd0,0x2c,0x1e,0x8f,0xca,0x3f,0x0f,0x02,0xc1,0xaf,0xbd,0x03,0x01,0x13,0x8a,0x6b,
    0x3a,0x91,0x11,0x41,0x4f,0x67,0xdc,0xea,0x97,0xf2,0xcf,0xce,0xf0,0xb4,0xe6,0x73,
    0x96,0xac,0x74,0x22,0xe7,0xad,0x35,0x85,0xe2,0xf9,0x37,0xe8,0x1c,0x75,0xdf,0x6e,
    0x47,0xf1,0x1a,0x71,0x1d,0x29,0xc5,0x89,0x6f,0xb7,0x62,0x0e,0xaa,0x18,0xbe,0x1b,
    0xfc,0x56,0x3e,0x4b,0xc6,0xd2,0x79,0x20,0x9a,0xdb,0xc0,0xfe,0x78,0xcd,0x5a,0xf4,
    0x1f,0xdd,0xa8,0x33,0x88,0x07,0xc7,0x31,0xb1,0x12,0x10,0x59,0x27,0x80,0xec,0x5f,
    0x60,0x51,0x7f,0xa9,0x19,0xb5,0x4a,0x0d,0x2d,0xe5,0x7a,0x9f,0x93,0xc9,0x9c,0xef,
    0xa0,0xe0,0x3b,0x4d,0xae,0x2a,0xf5,0xb0,0xc8,0xeb,0xbb,0x3c,0x83,0x53,0x99,0x61,
    0x17,0x2b,0x04,0x7e,0xba,0x77,0xd6,0x26,0xe1,0x69,0x14,0x63,0x55,0x21,0x0c,0x7d
]

# =============================
# Galois Field (2^8) log and exponent tables (for AES polynomial 0x11B, generator 0x03)
# These are used for the L-table (log) and E-table (exp) as in the paper:contentReference[oaicite:11]{index=11}.
# =============================

# GF(2^8) multiplication
def gf_mult(a, b):
    """Multiply two bytes in GF(2^8) with the AES polynomial 0x11B."""
    res = 0
    for i in range(8):
        if b & 1:
            res ^= a
        b >>= 1
        carry = a & 0x80
        a <<= 1
        if carry:
            a ^= 0x11B
        a &= 0xFF
    return res

# Build log and exp tables with generator 3 (0x03)
EXP_TABLE = [0]*256
LOG_TABLE = [0]*256
EXP_TABLE[0] = 1
for i in range(1, 256):
    EXP_TABLE[i] = gf_mult(EXP_TABLE[i-1], 3)
# Build log table: inverse of exp table (skip index 0 which has no log)
for i in range(255):
    val = EXP_TABLE[i]
    if val != 0:
        LOG_TABLE[val] = i
# Define E-table and L-table functions
def L_table(x):
    """Table of logarithms (L-table): returns log(x) in GF(2^8) or 0 for x=0."""
    return LOG_TABLE[x] if x != 0 else 0

def E_table(exp):
    """Table of exponentials (E-table): returns 3^exp mod GF(2^8)."""
    # Use exp mod 255, as the multiplicative order is 255
    return EXP_TABLE[exp % 255]

# =============================
# M-Box and Inverse M-Box
# =============================

def m_box(x):
    """
    Compression permutation (M-Box):contentReference[oaicite:12]{index=12}: input 16 bits (0-0xFFFF),
    output 8 bits. Implements the polynomial multiply/divide by 0x11B as described.
    """
    # Separate into two bytes
    hi = (x >> 8) & 0xFF
    lo = x & 0xFF
    # Compute polynomial multiplication (coeff counts)
    coefs = [0]*16
    for i in range(8):
        if hi & (1<<i):
            for j in range(8):
                if lo & (1<<j):
                    coefs[i+j] += 1
    # Form polynomial from odd coefficients (mod 2)
    odd_poly = 0
    for power, coef in enumerate(coefs):
        if coef % 2 == 1:
            odd_poly ^= (1 << power)
    # Polynomial divide by 0x11B (x^8 + x^4 + x^3 + x + 1)
    # Equivalent to GF(2) modulo reduction
    while odd_poly.bit_length() > 8:
        shift = odd_poly.bit_length() - 9  # top degree minus 8
        odd_poly ^= (0x11B << shift)
    return odd_poly & 0xFF

# Predefined inverse M-Box mapping (expansion) from Table 3:contentReference[oaicite:13]{index=13}
INV_MBOX = {
    0x3C: 0x021E,
    0xBD: 0x0915,
    0xF4: 0x111F,
    0x93: 0x192E,
    0x9A: 0x965E,
    0x2F: 0x2ACF
}
def inv_m_box(x):
    """
    Inverse M-Box (expansion):contentReference[oaicite:14]{index=14}: input 8 bits, output 16 bits.
    Uses predefined mappings; raises KeyError if input not found.
    """
    return INV_MBOX[x]

# =============================
# Helper functions: permutation and row shifts
# =============================

def initial_permutation(mat):
    """
    Apply the initial 3x3 permutation:contentReference[oaicite:15]{index=15}:
        2ij = [a21 a22 a01; a02 a00 a10; a11 a20 a12].
    'mat' is a 3x3 list of values.
    """
    # Unpack original
    a00, a01, a02 = mat[0]
    a10, a11, a12 = mat[1]
    a20, a21, a22 = mat[2]
    # Apply permutation
    return [
        [a21, a22, a01],
        [a02, a00, a10],
        [a11, a20, a12]
    ]

def shift_rows_encrypt(mat):
    """
    Row shift for encryption (Ri <- R(i+1) mod 3):contentReference[oaicite:16]{index=16}.
    Cyclically shift rows upward: new0=old1, new1=old2, new2=old0.
    """
    return [mat[1][:], mat[2][:], mat[0][:]]

def shift_rows_decrypt(mat):
    """
    Inverse row shift for decryption.
    Cyclically shift rows downward (opposite of encryption).
    """
    return [mat[2][:], mat[0][:], mat[1][:]]

# =============================
# Encryption and Decryption
# =============================

def encrypt_block(plaintext, key_matrices):
    """
    Encrypt a 9-character plaintext block using MEA.
    plaintext: string of length 9 (ASCII).
    key_matrices: list of 35 tri-modular 3x3 matrices (K1..K35).
    Returns a list of 9 integers (ciphertext bytes).
    """
    assert len(plaintext) == 9
    # Convert plaintext to 3x3 matrix of integer values
    vals = list(plaintext.encode('utf-8'))
    mat = [vals[0:3], vals[3:6], vals[6:9]]
    # Initial permutation:contentReference[oaicite:17]{index=17}
    mat = initial_permutation(mat)
    # Phase-I: 16 rounds:contentReference[oaicite:18]{index=18}:contentReference[oaicite:19]{index=19}
    for r in range(16):
        # Determine key indices for this round (0-based indexing in Python list)
        k1 = key_matrices[3 + 2*r]   # K_(4+2r)
        k2 = key_matrices[4 + 2*r]   # K_(5+2r)
        # 3ij = mat XOR K1 (elementwise XOR):contentReference[oaicite:20]{index=20}
        mat3 = [[mat[i][j] ^ k1[i][j] for j in range(3)] for i in range(3)]
        # 4ij = M-box compression of mat3:contentReference[oaicite:21]{index=21}
        mat4 = [[m_box(mat3[i][j]) for j in range(3)] for i in range(3)]
        # 5ij = L-table(log) of mat4:contentReference[oaicite:22]{index=22}
        mat5 = [[L_table(mat4[i][j]) for j in range(3)] for i in range(3)]
        # 6ij = mat5 XOR K2:contentReference[oaicite:23]{index=23}
        mat6 = [[mat5[i][j] ^ k2[i][j] for j in range(3)] for i in range(3)]
        # 7ij = M-box(mat6):contentReference[oaicite:24]{index=24}
        mat7 = [[m_box(mat6[i][j]) for j in range(3)] for i in range(3)]
        # 8ij = E-table(exp) of mat7:contentReference[oaicite:25]{index=25}
        mat = [[E_table(mat7[i][j]) for j in range(3)] for i in range(3)]
    # Phase-II: 3 rounds:contentReference[oaicite:26]{index=26}
    for r in range(3):
        # XOR with key K1,K2,K3 (r=0 uses K1, etc.):contentReference[oaicite:27]{index=27}
        k = key_matrices[r]
        mat = [[mat[i][j] ^ k[i][j] for j in range(3)] for i in range(3)]
        # Row shifts:contentReference[oaicite:28]{index=28}
        mat = shift_rows_encrypt(mat)
        # SubBytes (AES S-box):contentReference[oaicite:29]{index=29}
        mat = [[S_BOX[mat[i][j]] for j in range(3)] for i in range(3)]
    # Convert final matrix back to bytes (9 values)
    ciphertext = [mat[i][j] for i in range(3) for j in range(3)]
    return ciphertext

def decrypt_block(cipher_vals, key_matrices):
    """
    Decrypt a 9-byte ciphertext block using MEA.
    cipher_vals: list of 9 integers (0-255).
    key_matrices: list of 35 tri-modular 3x3 matrices (same as used in encryption).
    Returns the decrypted plaintext string (9 chars).
    """
    assert len(cipher_vals) == 9
    # Form matrix of cipher values
    mat = [cipher_vals[0:3], cipher_vals[3:6], cipher_vals[6:9]]
    # Initial permutation (same as encryption):contentReference[oaicite:30]{index=30}
    mat = initial_permutation(mat)
    # Phase-I (inverse of Phase-II) 3 rounds:contentReference[oaicite:31]{index=31}
    for r in range(3):
        # Inverse SubBytes:contentReference[oaicite:32]{index=32}
        mat = [[INV_S_BOX[mat[i][j]] for j in range(3)] for i in range(3)]
        # Inverse row shifts:contentReference[oaicite:33]{index=33}
        mat = shift_rows_decrypt(mat)
        # XOR with keys K3,K2,K1 in reverse order:contentReference[oaicite:34]{index=34}
        k = key_matrices[2 - r]  # reverse order: r=0->K3, r=2->K1
        mat = [[mat[i][j] ^ k[i][j] for j in range(3)] for i in range(3)]
    # Phase-II (inverse of Phase-I) 16 rounds:contentReference[oaicite:35]{index=35}
    for r in range(16):
        # 7ij = L-table(log) of mat:contentReference[oaicite:36]{index=36}
        mat = [[L_table(mat[i][j]) for j in range(3)] for i in range(3)]
        # 8ij = Inverse M-box:contentReference[oaicite:37]{index=37}
        mat = [[inv_m_box(mat[i][j]) for j in range(3)] for i in range(3)]
        # XOR with keys K35..K5:contentReference[oaicite:38]{index=38}
        k1 = key_matrices[34 - 2*r]  # K35->K5 (indices 34..4)
        mat = [[mat[i][j] ^ k1[i][j] for j in range(3)] for i in range(3)]
        # 10ij = E-table(exp):contentReference[oaicite:39]{index=39}
        mat = [[E_table(mat[i][j]) for j in range(3)] for i in range(3)]
        # 11ij = Inverse M-box:contentReference[oaicite:40]{index=40}
        mat = [[inv_m_box(mat[i][j]) for j in range(3)] for i in range(3)]
        # 12ij = XOR with keys K34..K4:contentReference[oaicite:41]{index=41}
        k2 = key_matrices[33 - 2*r]  # K34->K4 (indices 33..3)
        mat = [[mat[i][j] ^ k2[i][j] for j in range(3)] for i in range(3)]
    # Convert matrix values to plaintext characters:contentReference[oaicite:42]{index=42}
    plain_vals = [mat[i][j] for i in range(3) for j in range(3)]
    plaintext = bytes(plain_vals).decode('utf-8', errors='ignore')
    return plaintext

# =============================
# Example: Encrypt and Decrypt a sample block
# =============================

if __name__ == "__main__":
    # Sample plaintext (9 ASCII characters)
    plaintext = "HELLOWOR" + "LD"[:1]  # "HELLOWORL" (9 chars)
    print("Plaintext:", plaintext)
    # Encrypt
    cipher_vals = encrypt_block(plaintext, KEY_MATRICES)
    print("Ciphertext (hex bytes):", [hex(x) for x in cipher_vals])
    # Decrypt
    decrypted = decrypt_block(cipher_vals, KEY_MATRICES)
    print("Decrypted text:", decrypted)
