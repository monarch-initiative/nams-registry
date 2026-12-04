"""Which DisMech the scripts read, and what that costs.

A local checkout is read in place: anyone working in this registry is likely to
have DisMech cloned already, and for them nothing should be downloaded, cached
or copied. Only with no checkout at all is GitHub read, and then a named entry
is one file of a few hundred kilobytes rather than the 401 MB repository.

The tests below hold that order, and hold each step to fetching nothing it does
not need: the network calls are replaced with ones that fail the test if they
are reached. They run offline.
"""

import pytest

from nams_registry import dismech_models

CROSSWALK = {"checked_against": "f15378361f6"}


@pytest.fixture
def checkout(tmp_path):
    """A directory shaped like a DisMech checkout, holding one entry."""
    for directory in dismech_models.KB_DIRS:
        (tmp_path / directory).mkdir(parents=True)
    (tmp_path / "kb/disorders/Contact_Dermatitis.yaml").write_text("name: x\n")
    return tmp_path


@pytest.fixture
def no_network(monkeypatch):
    """Make any attempt to reach GitHub fail the test."""

    def refuse(*args, **kwargs):
        raise AssertionError("reached GitHub when a local checkout was available")

    monkeypatch.setattr(dismech_models, "fetch_entry", refuse)
    monkeypatch.setattr(dismech_models, "download_dismech", refuse)


def test_a_local_checkout_is_read_in_place(monkeypatch, checkout, no_network):
    monkeypatch.setattr(dismech_models, "local_dismech", lambda: checkout)
    monkeypatch.setattr(dismech_models, "head_of", lambda root: "f15378361f6abc")
    files, provenance = dismech_files_for(["Contact_Dermatitis"])
    assert files == [checkout / "kb/disorders/Contact_Dermatitis.yaml"]
    assert str(checkout) in provenance
    assert "local checkout" in provenance


def test_a_checkout_at_another_commit_is_read_with_a_warning(
    monkeypatch, checkout, no_network, capsys
):
    """Read it anyway: a newer entry is the point, an unseen enum is the risk."""
    monkeypatch.setattr(dismech_models, "local_dismech", lambda: checkout)
    monkeypatch.setattr(dismech_models, "head_of", lambda root: "0123456789abcdef")
    files, _ = dismech_files_for(["Contact_Dermatitis"])
    assert len(files) == 1
    warning = capsys.readouterr().err
    assert "0123456" in warning
    assert "f153783" in warning


def test_without_a_checkout_a_named_entry_does_not_download_the_repository(
    monkeypatch, tmp_path
):
    """The whole point of fetching by name: kilobytes, not 401 MB."""
    entry = tmp_path / "Contact_Dermatitis.yaml"
    entry.write_text("name: x\n")
    monkeypatch.setattr(dismech_models, "local_dismech", lambda: None)
    monkeypatch.setattr(dismech_models, "pinned_ref", lambda: "e23ed98")
    monkeypatch.setattr(dismech_models, "fetch_entry", lambda ref, name: entry)
    monkeypatch.setattr(
        dismech_models,
        "download_dismech",
        lambda ref: pytest.fail("downloaded the repository for one named entry"),
    )
    files, provenance = dismech_files_for(["Contact_Dermatitis"])
    assert files == [entry]
    assert "fetched by name" in provenance


def test_a_name_github_does_not_serve_falls_back_to_the_whole_base(
    monkeypatch, checkout, capsys
):
    """A name spelled differently must not be reported as a missing entry."""
    monkeypatch.setattr(dismech_models, "local_dismech", lambda: None)
    monkeypatch.setattr(dismech_models, "pinned_ref", lambda: "e23ed98")
    monkeypatch.setattr(dismech_models, "fetch_entry", lambda ref, name: None)
    monkeypatch.setattr(dismech_models, "download_dismech", lambda ref: checkout)
    files, provenance = dismech_files_for(["contact dermatitis"])
    assert files == [checkout / "kb/disorders/Contact_Dermatitis.yaml"]
    assert "tarball" in provenance
    assert "not served by that name" in capsys.readouterr().err


def test_all_without_a_checkout_uses_the_tarball(monkeypatch, checkout):
    monkeypatch.setattr(dismech_models, "local_dismech", lambda: None)
    monkeypatch.setattr(dismech_models, "pinned_ref", lambda: "e23ed98")
    monkeypatch.setattr(
        dismech_models,
        "fetch_entry",
        lambda ref, name: pytest.fail("fetched by name for --all"),
    )
    monkeypatch.setattr(dismech_models, "download_dismech", lambda ref: checkout)
    files, provenance = dismech_files_for([], want_all=True)
    assert files == [checkout / "kb/disorders/Contact_Dermatitis.yaml"]
    assert "tarball" in provenance


def test_a_name_github_cannot_serve_is_not_requested_at_all(monkeypatch):
    """A space makes urlopen raise InvalidURL, which is not an HTTPError.

    Only a 404 is caught, so `just dismech-model-inventory "contact
    dermatitis"` died in a traceback instead of falling back to the whole
    knowledge base. The same check keeps "/" and ".." out of the URL and out of
    the cache path.
    """
    monkeypatch.setattr(
        dismech_models.urllib.request,
        "urlopen",
        lambda *a, **k: pytest.fail("requested a name GitHub cannot serve"),
    )
    for name in ("contact dermatitis", "Atopische_Dermatitis_Überblick", "../etc"):
        assert dismech_models.fetch_entry("e23ed98", name) is None


def test_a_by_name_fetch_is_not_mistaken_for_the_whole_knowledge_base(
    monkeypatch, tmp_path
):
    """The cache collision that made --all report one file's worth, silently.

    Sharing one tree meant a by-name fetch left kb/disorders/ holding a single
    entry, which download_dismech read as "already unpacked".
    """
    monkeypatch.setattr(dismech_models, "CACHE", tmp_path)
    fetched = tmp_path / "e23ed98" / dismech_models.BY_NAME / "kb/disorders"
    fetched.mkdir(parents=True)
    (fetched / "Contact_Dermatitis.yaml").write_text("name: x\n")
    (tmp_path / "e23ed98" / dismech_models.BY_NAME / "kb/modules").mkdir()
    downloaded = []
    monkeypatch.setattr(
        dismech_models.urllib.request,
        "urlretrieve",
        lambda url, path: (
            downloaded.append(url)
            or (_ for _ in ()).throw(
                RuntimeError("stop after proving the download was attempted")
            )
        ),
    )
    with pytest.raises(RuntimeError):
        dismech_models.download_dismech("e23ed98")
    assert downloaded, "treated a by-name fetch as a finished unpack"


def test_an_unfinished_unpack_is_not_reused(monkeypatch, tmp_path):
    """Completion is a marker written last, not the directories existing."""
    monkeypatch.setattr(dismech_models, "CACHE", tmp_path)
    partial = tmp_path / "e23ed98" / dismech_models.FULL
    for directory in dismech_models.KB_DIRS:
        (partial / directory).mkdir(parents=True)
    monkeypatch.setattr(
        dismech_models.urllib.request,
        "urlretrieve",
        lambda url, path: (_ for _ in ()).throw(RuntimeError("downloaded again")),
    )
    with pytest.raises(RuntimeError):
        dismech_models.download_dismech("e23ed98")


def test_the_github_path_warns_when_it_is_not_the_crosswalks_commit(
    monkeypatch, tmp_path, capsys
):
    """The warning ran only for a local checkout, so CI never saw it."""
    entry = tmp_path / "Contact_Dermatitis.yaml"
    entry.write_text("name: x\n")
    monkeypatch.setattr(dismech_models, "local_dismech", lambda: None)
    monkeypatch.setattr(dismech_models, "pinned_ref", lambda: "0123456789abcdef")
    monkeypatch.setattr(dismech_models, "fetch_entry", lambda ref, name: entry)
    dismech_files_for(["Contact_Dermatitis"])
    warning = capsys.readouterr().err
    assert "0123456" in warning
    assert "f153783" in warning


def dismech_files_for(entries, want_all=False):
    return dismech_models.dismech_files(CROSSWALK, entries, want_all)
