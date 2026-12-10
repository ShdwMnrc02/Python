
import sys


while (select != 4):
    select = int(input("-1 Convertire un numero decimale in una base da 2 a 21\n" \
    "-2 Convertire un numero in una base da 2 a 21 in base decimale\n" \
    "-3 Convertire un numero da una base da 2 a 21 in un'altra base da 2 a 21\n" \
    "-4 Termina il programma\n"))

    match select:
        case 1:
            base = int(input("inserire la base da 2 a 21 in cui vuoi convertire il numero decimale\n")) 
            NumeroDaConvertire = int(input("inserire il numero decimale da convertire\n"))
            print(f"il numero {NumeroDaConvertire} in base {base} è:")
            print(ConvertiNumeroInBase(base,NumeroDaConvertire).lstrip("0"))
        case 2:
            base = int(input("inserire la base da 2 a 21 in cui il numero è espresso\n"))
            NumeroDaConvertire = str(input("inserire il numero da convertire in base decimale\n")).upper()
            print(f"il numero {NumeroDaConvertire} in base {base}, in base decimale è:")
            print(ConvertiNumeroInBase10(base,NumeroDaConvertire))
        case 3:
            base1 = int(input("inserire la base da 2 a 21 in cui il numero è espresso\n"))
            NumeroDaConvertire = str(input("inserire il numero da convertire in un'altra base\n")).upper()
            base2 = int(input("inserire la base da 2 a 21 in cui vuoi convertire il numero\n"))
            print(f"il numero {NumeroDaConvertire} in base {base1}, in base {base2} è:")
            print(ConvertiNumeroInBase(base2,ConvertiNumeroInBase10(base1,NumeroDaConvertire)).lstrip("0"))
        case 4:
            sys.exit()
        case _:
            print("Selezionare un delle opzioni disponibili")

    simbolibasi1 = [0,1,2,3,4,5,6,7,8,9,"A","B","C","D","E","F","G","H","I","L","M"]
    simbolibasi2 = ["0","1","2","3","4","5","6","7","8","9","A","B","C","D","E","F","G","H","I","L","M"]
 
    def ConvertiNumeroInBase(base,NumeroDaConvertire):
        NumeroConvertito = ""
        for a in [30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0]:
            potenza=pow(base,a)
            if potenza<=NumeroDaConvertire:
                SimboloUtilizzato=NumeroDaConvertire//potenza
                NumeroConvertito += str(simbolibasi1[SimboloUtilizzato])
                NumeroDaConvertire-=(potenza*SimboloUtilizzato)
            else: NumeroConvertito += "0"
        return NumeroConvertito

    def ConvertiNumeroInBase10 (base,NumeroDaConvertire):
            NumeroConvertito = 0
            lunghezza=len(NumeroDaConvertire)-1
            for a in NumeroDaConvertire:
                n = (pow(base,lunghezza))*(simbolibasi2.index(a))
                NumeroConvertito += n
                lunghezza -= 1
            return NumeroConvertito

    print(ConvertiNumeroInBase().lstrip("0"))

   

    numero = str(input("inserire il numero da convertire in base 10\n")).upper()
    base = int(input("inserire la base in cui il numero è espresso\n"))

    print(ConvertiNumeroInBase10(base,numero))




