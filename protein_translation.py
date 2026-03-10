dna= 'ATGGAACTTUAA'

for i in range(0,len(dna),3) :
    codon= dna[i:i+3]
    codon_table={
    "ATG": "Met",
    "TTT": "Phe",
    "TTC": "Phe",
    "GAA": "Glu",
    "GAG": "Glu",
    "UAA": "STOP",
    "CTT": "Leu"
}

    amino_acid=codon_table.get(codon)
    print(amino_acid)

#range(start,stop,step)
#string[start:end]
#dictionary lookup
#.get instd of []=incase codon is not in codon table