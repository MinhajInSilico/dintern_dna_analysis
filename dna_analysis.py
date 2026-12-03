#Analyse short DNA sequence using python
def clean_sequence(seq):
    """Remove any characters that are not A, T, C, or G from the DNA sequence."""
    return "".join(seq.split()).upper()

def is_valid_dna(seq):
    """Check if the DNA sequence is valid (contains only A, T, C, G)."""
    valid_nucleotides = {'A', 'T', 'C', 'G'}
    return len(seq) > 0 and all(nucleotide in valid_nucleotides for nucleotide in seq)

def count_nucleotides(seq):
    """Return a dictionary with the count of each nucleotide in the DNA sequence."""
    counts = {'A': 0, 'T': 0, 'C': 0, 'G': 0}
    for base in seq:
          counts[base] += 1
    return counts      

def gc_content(seq):
     counts = count_nucleotides(seq)
     return (counts['G'] + counts['C']) / len(seq) * 100 if len(seq) > 0 else 0

def analyze(label, seq):
    cleaned = clean_sequence(seq)
    print('='*40)
    print(f"{label}-{cleaned}")
    if is_valid_dna(cleaned):
        print("Valid DNA sequence.")
        print("Length:", len(cleaned))
        print("Nucleotide counts:", count_nucleotides(cleaned))
        print("GC content: {:.2f}%".format(gc_content(cleaned)))
    else:
        print("Invalid DNA sequence. Please ensure it contains only A, T, C, and G.")

if __name__ == "__main__":
    samples ={
        "Sample1": "ATCGATCGATCG",
        "Sample2": "GCGCGCGCGC",
        "Sample3": "ATCGATCGATCG"
    }
    for label, seq in samples.items():
        analyze(label, seq)

    name = input("Enter your name: ")
    user_seq = input("Enter a DNA sequence: ")
    analyze(name, user_seq)
