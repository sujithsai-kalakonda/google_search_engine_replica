"""
A tiny demonstration of how PageRank calculates scores across a cyclic graph
using Power Iteration (simultaneous pulses).
"""

# 1. Define the web graph: who links to whom?
# A links to B and C
# B links to C
# C links to A
# D links to C (D is an obscure page linking to C)
links = {
    'A': ['B', 'C'],
    'B': ['C'],
    'C': ['A'],
    'D': ['C']
}

pages = list(links.keys())
N = len(pages)
d = 0.85  # Damping factor (85% follow link, 15% random teleport)

# Step 1: Start with equal score for everyone
rank = {p: 1.0 / N for p in pages}

print("Starting scores (Tick 0):")
for p, s in rank.items():
    print(f"  Page {p}: {s:.4f}")

# Step 2: Pulse 20 times (Power Iteration)
for tick in range(1, 21):
    new_rank = {}
    
    for p in pages:
        # 15% chance to teleport to any random page
        incoming_score = (1.0 - d) / N
        
        # 85% chance: sum up points from pages that link to 'p'
        for source_page, destinations in links.items():
            if p in destinations:
                out_degree = len(destinations)
                incoming_score += d * (rank[source_page] / out_degree)
                
        new_rank[p] = incoming_score
        
    rank = new_rank
    
    if tick in [1, 2, 5, 20]:
        print(f"\nAfter Tick {tick}:")
        for p, s in rank.items():
            print(f"  Page {p}: {s:.4f}")

print("\nFinal Winners:")
for p in sorted(rank, key=rank.get, reverse=True):
    print(f"  #{p}: {rank[p]:.4f}")
