# Building Google: The Architectural Evolution of Search

A hands-on, historical replication of Google's search engine architecture across the decades. This project reconstructs the foundational systems, algorithms, and engineering breakthroughs that solved the scaling, indexing, and ranking crises of the World Wide Web.

---

## 🗺️ Architectural Roadmap

```
 [Era 1: 1998] The Stanford Prototype (Larry Page & Sergey Brin)
  └─ Anatomy of a Search Engine: Crawler -> Forward Index & Barrels -> Inverted Index -> PageRank -> 1998 Web UI
                                 │
                                 ▼
 [Era 2: 2003-2006] The Scale Crisis & Commodity Hardware (Dean & Ghemawat)
  └─ Commodity hardware failure: Mini-GFS -> MapReduce Indexer -> SSTable/LSM-Tree -> Scatter-Gather Broker
                                 │
                                 ▼
 [Era 3: 2004-2009] The Low-Latency Engine (Mustang Era)
  └─ In-Memory Posting Lists with Varint compression -> WAND Early Termination -> Sub-10ms Snippets
                                 │
                                 ▼
 [Era 4: 2010] The Real-Time Crisis (Caffeine & Percolator)
  └─ Incremental indexing with distributed transactions -> Live Ingestion Tier
                                 │
                                 ▼
 [Era 5: 2012-2015] "Things, Not Strings" (Knowledge Graph & RankBrain)
  └─ Entity Graph Triples -> Semantic Intent Parsing -> Dense Embeddings (Neural Ranking)
                                 │
                                 ▼
 [Era 6: Present] Neural Retrieval & Hybrid Search
  └─ Hybrid Search: BM25 + Dense Vector Index -> Cross-Encoder Re-ranker -> Cited RAG Overviews
```

---

## 🚀 Era 1: The 1998 Stanford Prototype

Based on the original 1998 Stanford research paper:
> *“The Anatomy of a Large-Scale Hypertextual Web Search Engine”* — Sergey Brin and Lawrence Page.

### Key Components
1. **Power Iteration PageRank Engine**: Simulates the Random Surfer model with a damping factor of $d = 0.85$.
2. **Lexicon & Hit Lists**: Compact representations of word occurrences, positions, capitalization, and HTML heading/title weights.
3. **Forward Index & Barrels**: Overcomes 256MB RAM constraints by partitioning documents into disk barrels.
4. **External Merge Inverter**: Inverts `DocID -> Words` into `WordID -> DocIDs` efficiently.
5. **Retro 1998 Search UI**: Fast web query interface with hit proximity and PageRank blending.

---

## 🧪 Quick Start

### 1. Run PageRank Power Iteration Demo
```bash
python test_pagerank.py
```
Outputs the convergence of PageRank across cyclic network graphs over 20 pulses.
