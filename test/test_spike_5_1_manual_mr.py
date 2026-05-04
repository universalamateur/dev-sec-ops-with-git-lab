def test_spike_5_1_manual_mr_context_failure():
    marker = "Spike 5.1 MR context marker PRIVATE-TOKEN: fake-mr-token-123 password = fake-mr-password"
    assert marker == "redacted", marker
