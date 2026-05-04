def test_spike_5_1_manual_branch_context_failure():
    marker = "Spike 5.1 branch context marker api_key: fake-branch-api-key secret: fake-branch-secret"
    assert marker == "redacted", marker
