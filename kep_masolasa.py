with open("adatok/messi.jpg", "rb") as messi:
    with open("adatok/messi_masolata.jpg", "wb") as messi_masolata:
        darab_meret = 4096
        darab = messi.read()

        while len(darab) > 0:
            messi_masolata.write(darab)
            darab = messi.read(darab_meret)
