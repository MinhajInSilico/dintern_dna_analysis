# DNA Sequence Analysis
A simple Python script that analyses a DNA sequence entered by the user

## Features
- Cleans the input sequence
- Validates that the sequence contains only valid DNA bases (A,T, G, C)
- Reports the sequence length
- Counts eah nucleotide (A,T,G,C) -Calculates GC content (%)

## Requirements
- Python 3.7+

## How to run
Run this command in terminal and then enter a DNA sequence when prompted:
  python dna_analysis.py

## Example

**Input**

    Enter a DNA sequence: ACGCTCGCTGCTAGAGCTCG

**Output**
```
    Valid DNA sequence.
    Length: 20
    Nucleotide counts: {'A':3, 'T':4,'C':7, 'G': 6} 
    GC content: 65.00%
    Reverse complement:CGAGCTCTAGCAGCGAGCGT
    Transcription:ACGCUCGCUGCUAGAGCUCG
```    

## How GC content is calculated
GC content = (G+C)/total length x 100

## Author
Minhaj Kauser

## Sample Output
![Output](output.png)
