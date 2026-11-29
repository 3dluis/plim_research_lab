import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "vlp", Path(__file__).parents[1] / "scripts" / "validate_linkedin_posts.py"
)
vlp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vlp)

TAGS = "#Uno #Dos #Tres #Cuatro #Cinco"
LINK = "github.com/3dluis/plim_research_lab"


def test_valid_post_passes_with_target_warning_only():
    errors, warnings, stats = vlp.check_text(f"Texto corto. {LINK}\n{TAGS}")
    assert errors == [] and warnings and stats["hashtags"] == 5


def test_limits_enforced():
    long = "a" * 2600 + f" {LINK} {TAGS}"
    assert any("characters" in e for e in vlp.check_text(long)[0])
    assert any("hashtags" in e for e in vlp.check_text(f"{LINK} #a #b")[0])
    assert any("repository" in e for e in vlp.check_text(f"texto {TAGS}")[0])


def test_hashtag_count_ignores_urls_and_numbers():
    text = f"Ver {LINK}#readme y la sección 3. {TAGS}"
    assert vlp.check_text(text)[2]["hashtags"] == 5


def test_series_drafts_respect_limits():
    assert vlp.main([]) == 0
