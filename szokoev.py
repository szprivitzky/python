def is_szokoev(ev):
    if (ev % 4 == 0 and ev % 100 != 0) or (ev % 400 == 0):
        return True
    else:
        return False

if __name__ == "__main__":
    ev = int(input("Kerek egy ev szamot:"))
    if is_szokoev(ev):
        print("szokoev")
    else:
        print("simaev")
