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

##Example

**Input**

     Enter a DNA sequence: ATGCGC
**Output**
    Valid DNA sequence.
    Length: 6
    Nucleotide counts: {'A':1, 'T':1,'G':2, 'C': 2} 
    GC content: 66.67%

## How GC content is calculated
GC content = (G+C)/total length x 100

## Author
Minhaj Kauser

## Sample Output
![Output](output.png)
