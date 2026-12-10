try:
    base = int(input("inserire la base da 2 a 21 in cui vuoi convertire il numero decimale\n"))
    if (base<2) | (base>21):
        raise ValueError("Base inserita non valida: ",base)
    NumeroDaConvertire = int(input("inserire il numero decimale da convertire\n"))


    simbolibasi1 = [0,1,2,3,4,5,6,7,8,9,"A","B","C","D","E","F","G","H","I","L","M"]
    simbolibasi2 = ["0","1","2","3","4","5","6","7","8","9","A","B","C","D","E","F","G","H","I","L","M"]
    
    def ConvertiNumeroInBase(base,NumeroDaConvertire):
    #    del simbolibasi1[base :]
        NumeroConvertito = ""
        for a in [30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0]:
            potenza=pow(base,a)
            if potenza<=NumeroDaConvertire:
                SimboloUtilizzato=NumeroDaConvertire//potenza
                NumeroConvertito += str(simbolibasi1[SimboloUtilizzato])
                NumeroDaConvertire-=(potenza*SimboloUtilizzato)
            else: NumeroConvertito += "0"
        return NumeroConvertito

    print(NumeroDaConvertire,"in base:", base,"vale:")
    print(ConvertiNumeroInBase(base,NumeroDaConvertire).lstrip("0"))

    def ConvertiNumeroInBase10 (base,NumeroDaConvertire):
            NumeroConvertito = 0
            lunghezza=len(NumeroDaConvertire)-1
            for a in NumeroDaConvertire:
                n = (pow(base,lunghezza))*(simbolibasi2.index(a))
                NumeroConvertito += n
                lunghezza -= 1
            return NumeroConvertito

    numero = str(input("inserire il numero da convertire in base 10\n")).upper()
    base = int(input("inserire la base in cui il numero è espresso\n"))

    print(ConvertiNumeroInBase10(base,numero))
except ValueError as e:
    print(e)



