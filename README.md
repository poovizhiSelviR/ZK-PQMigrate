# ZK-PQMigrate

**A Partitioned Batch-Migration, Zero-Knowledge Ownership, and Real-Time Mempool Defense Framework for Post-Quantum Blockchain Upgrades**

*Author: Poovizhi selvi Ramachandran (Senior Data & Financial Systems Architect | Independent Researcher)*

## Quickstart & Reproducibility

```bash
pip install numpy pandas scikit-learn matplotlib pytest
pytest -v
```

## Key Experimental Benchmarks
- **99.99% Block-Space Reduction:** Compresses a 60,000,000-UTXO ML-DSA-65 upgrade from 189.34 GB (~9.6 years) to 14.65 MB (~6.5 hours) via 1,000-wallet 256-byte Merkle commitments.
- **Zero-False-Positive Mempool Defense:** Achieves 100.00% Precision, Recall, and F1-Score at sub-millisecond inference latency using 1-minute mempool microstructure Z-scores.
- **Zero-Loss Chaos & DLQ Recovery:** Reconciles 1,000 atomic Merkle batches (1,000,000 UTXOs) across benign 5x fee surges and active Replace-By-Fee (RBF) hijack bursts with `0.00000000 BTC` loss.
