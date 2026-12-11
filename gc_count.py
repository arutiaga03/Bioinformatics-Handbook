def count_gc(sequence):
    gc_count = 0
    for base in sequence.upper().strip():
        if base == "G" or base == "C":
            gc_count = gc_count + 1
    return gc_count

dna = "atgccgta"

gc_count = count_gc(dna)
sequence_length = len(dna.strip())

print(f"total gc count : {gc_count}")
if sequence_length > 0:
    gc_percent = (gc_count / sequence_length) * 100
    print(f"GC content: {gc_percent:.1f}%")
else:
    print("GC content not identified")
