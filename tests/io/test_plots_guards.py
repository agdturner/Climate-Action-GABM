"""Guard-path tests for plot helpers with incomplete result payloads."""

import os
import sys

import pandas as pd
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../src")))

from cag.io.plots import (
    plot_calibration_before_after,
    plot_network_before_after,
    plot_reach_qc,
    plot_targeting_mechanism,
)


@pytest.mark.parametrize(
    ("plot_fn", "results"),
    [
        (plot_network_before_after, {}),
        (plot_network_before_after, {"network_snapshot": {"nodes": []}}),
        (plot_targeting_mechanism, {}),
        (
            plot_targeting_mechanism,
            {
                "package_index_trajectories": pd.DataFrame(),
                "package_ground_truth": pd.DataFrame(),
                "agent_attributes": pd.DataFrame(),
            },
        ),
        (plot_reach_qc, {}),
        (plot_reach_qc, {"agent_attributes": pd.DataFrame([{"agent_id": 1}])}),
        (plot_calibration_before_after, {}),
        (
            plot_calibration_before_after,
            {
                "package_index_trajectories": pd.DataFrame(),
                "package_ground_truth": pd.DataFrame(),
            },
        ),
    ],
)
def test_plot_guards_return_none_and_do_not_write_files(plot_fn, results, tmp_path):
    output_path = tmp_path / f"{plot_fn.__name__}.png"
    out = plot_fn(results, output_path=output_path)
    assert out is None
    assert not output_path.exists()
