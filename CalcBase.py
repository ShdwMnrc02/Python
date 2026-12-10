try:
    base = int(input("inserire la base da 2 a 21\n"))
    if (base<2) | (base>21):
        raise ValueError("Base inserita non valida: ",base)
    NumeroDaConvertire = int(input("inserire la numero\n"))


    simbolibasi = [0,1,2,3,4,5,6,7,8,9,"A","B","C","D","E","F","G","H","I","L","M"]

    def ConvertiNumeroInBase(base,NumeroDaConvertire):
        del simbolibasi[base :]
        NumeroConvertito = ""
        for a in [30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0]:
            potenza=pow(base,a)
            if potenza<=NumeroDaConvertire:
                SimboloUtilizzato=NumeroDaConvertire//potenza
                NumeroConvertito += str(simbolibasi[SimboloUtilizzato])
                NumeroDaConvertire-=(potenza*SimboloUtilizzato)
            else: NumeroConvertito += "0"
        return NumeroConvertito

    print(NumeroDaConvertire,"in base:", base,"vale:")
    print(ConvertiNumeroInBase(base,NumeroDaConvertire).lstrip("0"))
except ValueError as e:
    print(e)



