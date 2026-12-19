def scacco(mat):
    if mat == []:
        return None
    # Inserisci qui la tua implementazione
    re =[]
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            if mat[i][j] == "K":
                re = [i, j]
    
    contatore = 0
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            match mat[i][j]:
                case "R":#TORRE
                    for r in range(i+1, len(mat)):
                        if mat[r][j] == "K":
                            contatore += 1
                            break
                        elif mat[r][j] != "F":
                            break
                    for r in range(j+1, len(mat[i])):
                        if mat[i][r] == "K":
                            contatore += 1
                            break
                        elif mat[i][r] != "F":
                            break
                    for r in range(i-1, -1, -1):
                        if mat[r][j] == "K":
                            contatore += 1
                            break
                        elif mat[r][j] != "F":
                            break
                    for r in range(j-1, -1, -1):
                        if mat[i][r] == "K":
                            contatore += 1
                            break
                        elif mat[i][r] != "F":
                            break
                    
                    
                case "B":#ALFIERE
                    k = j + 1
                    for r in range(i-1, -1, -1):
                        if k < len(mat[i]):
                            if mat[r][k] == "K":
                                contatore += 1
                                break
                            elif mat[r][k] != "F":
                                break
                            k +=1
                        else:
                            break
                    k = j + 1
                    for r in range(i+1, len(mat)):
                        if k < len(mat[i]):
                            if mat[r][k] == "K":
                                contatore += 1
                                break
                            elif mat[r][k] != "F":
                                break
                            k += 1
                        else:
                            break
                        
                    #DIAGONALI SINISTRA SU SINISTRA GIU
                    k = j - 1
                    for r in range(i-1, -1, -1):
                        if k >= 0:
                            if mat[r][k] == "K":
                                contatore += 1
                                break
                            elif mat[r][k] != "F":
                                break
                            k -= 1
                        else:
                            break
                        
                    k = j - 1
                    for r in range(i+1, len(mat)):
                        if k >= 0:
                            if mat[r][k] == "K":
                                contatore += 1
                                break
                            elif mat[r][k] != "F":
                                break
                            k -= 1
                            
                        else:
                            break
    return contatore


mat = [
    ["R", "F", "F", "B", "F"],
    ["F", "B", "F", "F", "R"],
    ["F", "F", "K", "F", "F"],
    ["R", "F", "F", "B", "F"],
    ["F", "B", "R", "F", "F"]
]

print(scacco(mat))