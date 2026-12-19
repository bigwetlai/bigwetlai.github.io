amino = {"AUG": "Methionine", 
         "UUU": "Phenylalanine", 
         "UUC": "Phenylalanine", 
         "UUA": "Leucine",
         "UUG": "Leucine",
         "UCU": "Serine", 
         "UCC": "Serine",
         "UCA": "Serine", 
         "UCG": "Serine",
         "UAU": "Tyrosine",
         "UAC": "Tyrosine", 
         "UGU": "Cysteine",
         "UGC": "Cysteine",
         "UGG": "Tryptophan",
         "UAA": "STOP",
         "UAG": "STOP",
         "UGA": "STOP"
        }


def proteins(strand):
    protein = []
    for i in range(0, len(strand), 3):
        codon = strand[i:i+3]
        if amino[codon] == "STOP":
            break
        protein.append(amino[codon])
    return protein