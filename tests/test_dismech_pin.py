"""Reading which DisMech commit the inventory should read.

With no local DisMech checkout -- the CI case -- the scripts fall back to the
GitHub tarball at the commit `pyproject.toml` pins for the `dismech`
dependency. Nothing else records that commit, so a pin the parser cannot read
is not a wrong answer but no answer at all: the fallback dies. These run
offline.
"""

from nams_registry.dismech_models import pinned_ref, ref_from_requirement

REQUIREMENT = (
    "dismech @ git+https://github.com/monarch-initiative/dismech"
    "@e23ed9889fe8e2e621879db5830e660d98f3c28f"
)


def test_the_requirement_as_pyproject_writes_it():
    """The rev follows the repository, and the host is preceded by "//".

    This failed once: the parser partitioned on a literal
    "@github.com/monarch-initiative/dismech@", which never occurs, because what
    comes before the host is the scheme's "//". It found nothing and exited,
    so DisMech could only be read from a local checkout.
    """
    assert (
        ref_from_requirement(REQUIREMENT) == "e23ed9889fe8e2e621879db5830e660d98f3c28f"
    )


def test_a_short_commit_and_a_git_suffix_are_both_read():
    assert (
        ref_from_requirement(
            "dismech @ git+ssh://git@github.com/monarch-initiative/dismech.git@e23ed98"
        )
        == "e23ed98"
    )


def test_another_requirement_is_not_mistaken_for_the_pin():
    assert (
        ref_from_requirement("linkml @ git+https://github.com/linkml/linkml@abc1234")
        is None
    )
    assert ref_from_requirement("dismech>=0.1.0") is None
    assert ref_from_requirement(None) is None


def test_a_tag_is_not_a_commit():
    """A pin the scripts cannot resolve to a commit must not look resolved.

    The tarball URL takes a ref, so a tag would fetch -- but the provenance an
    imported record carries has to name the commit that was read.
    """
    assert (
        ref_from_requirement(
            "dismech @ git+https://github.com/monarch-initiative/dismech@v0.1.9"
        )
        is None
    )


def test_this_repository_has_a_readable_pin():
    """The real pyproject.toml, so a reworded requirement fails here."""
    ref = pinned_ref()
    assert len(ref) >= 7
    assert all(c in "0123456789abcdefABCDEF" for c in ref)
