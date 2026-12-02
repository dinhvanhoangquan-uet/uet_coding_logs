
def spbee(a, b, ds):
    a = a.lower()
    b = b.lower()
    total = 0
    for goc in ds:
        c = goc.lower()
        if b not in c or len(c) < 4:
            diem = 0
        elif len(c) == 4:
            diem = 1
        else:
            diem = len(c)
            if set(c) == tap_hop_a:
                diem += len(a)
        print(goc, diem)
        total += diem
    print(f"Total: {total}")
word = input().strip()
chubatbuoc = input().strip()
n = int(input())
ds = []
for i in range(n):
    ds.append(input().strip())
spbee(word, chubatbuoc, ds)