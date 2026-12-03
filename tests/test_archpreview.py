import pytest
import desktop.archpreview as mod

CASES = [
    ("arx_central_dir", (1,)),
    ("arx_filename_decode", (1,)),
    ("arx_path_guard", (1,)),
    ("arx_progress_bytes", (1,)),
    ("arx_partial_cleanup", (1,)),
    ("arx_lazy_list", (1,)),
    ("load_archpreview", (1,)),
    ("build_archpreview", (1,)),
    ("render_archpreview", (1,)),
    ("validate_archpreview", (1,)),
    ("metrics_archpreview", (1,)),
    ("audit_archpreview", (1,)),
    ("fallback_archpreview", (1,)),
    ("determinism_archpreview", (1,)),
    ("replay_archpreview", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
