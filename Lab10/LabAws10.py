with open ('InsulinData.txt', 'r') as f:
    data = f.read()

with open ('preproinsulin-seq-clean.txt', 'w') as f:
           f.write(data.replace(" ",""))

with open ('preproinsulin-seq-clean.txt', 'r') as f:
    data = f.read()

with open ('lsinsulin-seq-clean.txt', 'w') as f:
           f.write(data[0:24])
           print(data[0:24])
           print("The length of the lsinsulin sequence is: ", len(data[0:24]))

with open ('binsulin-seq-clean.txt', 'w') as f:
           f.write(data[24:54])
           print(data[24:54])
           print("The length of the binsulin sequence is: ", len(data[24:54]))

with open ('cinsulin-seq-clean.txt', 'w') as f:
           f.write(data[54:89])
           print(data[54:89])
           print("The length of the cinsulin sequence is: ", len(data[54:89]))

with open ('ainsulin-seq-clean.txt', 'w') as f:
           f.write(data[89:110])
           print(data[89:110])
           print("The length of the ainsulin sequence is: ", len(data[89:110]))