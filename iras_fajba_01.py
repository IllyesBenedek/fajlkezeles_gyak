#  mode: r / w /a /a+ /x


with open("adatok/szamozott_sorok.txt", "r", encoding="UTF-8") as forrasfajl:
    with open("adatok/szamozott_sorok_.txt", "x", encoding="UTF-8") as celfajl:
        for sor in forrasfajl:
            print(sor.strip(), file=celfajl)
