from zk_pqmigrate import (
    compute_merkle_root,
    simulate_block_space_compression,
    evaluate_mempool_defense,
    run_chaos_dlq_benchmark,
)


def test_merkle_commitment_tamper_detection():
    leaves = [f"utxo_tx_{i}:pk_hash_{i}" for i in range(1000)]
    root_a = compute_merkle_root(leaves)
    tampered = leaves.copy()
    tampered[742] = "utxo_tx_742:attacker_pk_hash"
    root_b = compute_merkle_root(tampered)
    assert len(root_a) == 64
    assert root_a != root_b


def test_block_space_compression_99_99_percent():
    df = simulate_block_space_compression()
    row_60m = df[df["utxo_scale"] == 60_000_000].iloc[0]
    assert row_60m["reduction_pct"] >= 99.99
    assert row_60m["batched_days"] < 0.30


def test_mempool_ml_hijack_detector():
    metrics = evaluate_mempool_defense()
    assert metrics["precision"] == 100.0
    assert metrics["recall"] == 100.0
    assert metrics["f1_score"] == 100.0
    assert metrics["latency_per_bar_ms"] < 1.0


def test_chaos_dlq_zero_fund_loss():
    df = run_chaos_dlq_benchmark()
    assert df["batches"].sum() == 1000
    assert df["funds_lost_btc"].sum() == 0.0
    benign_surge = df[df["regime"].str.contains("Organic")].iloc[0]
    assert benign_surge["dlq_quarantined"] == 0
