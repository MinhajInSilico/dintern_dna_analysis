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

if __name__ == "__main__":
    dna_sequence = input("Enter a DNA sequence: ")
    cleaned_sequence = clean_sequence(dna_sequence)
    
    if is_valid_dna(cleaned_sequence):
        print("Valid DNA sequence.")
        counts = count_nucleotides(cleaned_sequence)
        print("Length:", len(cleaned_sequence))
        print(f"Nucleotide counts: {counts}")
        gc_percentage = gc_content(cleaned_sequence)
        print(f"GC content: {gc_percentage:.2f}%")
    else:
        print("Invalid DNA sequence. Please enter a sequence containing only A, T, C, and G.")

def analyze(name, raw_seq):
    seq = clean_sequence(raw_seq)
    print("="*40)
    print(name, "-", seq)
    if not is_valid_dna(seq):
        print("Invalid DNA sequence. Please enter a sequence containing only A, T, C, and G.")
        return
    print("Length:", len(seq))
    print("Nucleotide counts:", count_nucleotides(seq))
    print("GC content: {:.2f}%".format(gc_content(seq)))

if __name__ == "__main__":
    analyze("Sample 1", "ATCGATCGATCG")    
    analyze("Sample 2", "ATCGXYZ")  # Invalid sequence
    analyze("Sample 3", "GCGCGCGC")  # Valid sequence

    user_name = input("Enter your name: ")
    sample_seq = input("Enter a DNA sequence: ")
    analyze(user_name, sample_seq)