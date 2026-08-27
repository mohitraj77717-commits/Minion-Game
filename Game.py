#Approach 1 : Brute-Force (generate all substrings)
def Minion_game(s):
    n = len(s)
    KEVIN = []
    STUART = []
    k = ["A","E","I","O","U"]
    o = []
    for i in range(n):
        for l in range(n):
            f = s[i:l+1]
            if f == "":
                pass
            else:
                o.append(f)
    for r in o:
        if r[0] in k:
            KEVIN.append(r)
        else:
            STUART.append(r)
    if len(KEVIN) > len(STUART):
        print("Kevin", len(KEVIN))
    elif len(KEVIN) == len(STUART):
        print("Draw")
    else:
        print("Stuart", len(STUART))


#Approach 2 : Efficent (this version is faster for long strings )
def Minion_game_efficient(s):
    n = len(s)
    k = ["A","E","I","O","U"]
    KEVIN = 0
    STUART = 0
    for i in range(n):
        if s[i] in k:
            KEVIN += (n - i)
        else:
            STUART += (n - i)
    if KEVIN > STUART:
        print("Kevin", KEVIN)
    elif KEVIN == STUART:
        print("Draw")
    else:
        print("Stuart", STUART)


s = str(input().upper())
Minion_game_efficient(s)
Minion_game(s)