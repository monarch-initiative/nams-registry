"""Read the models DisMech curates, as candidate NAM records for this registry.

The parts two scripts need: finding a DisMech knowledge base, reading its model
slots, grouping instances into candidate NAMs, matching those against the
records already in ``nams/``, and deriving a candidate's NAMO class through
conf/dismech_model_crosswalk.yaml.

scripts/fetch_dismech_models.py reports what is here as an inventory, and
scripts/write_dismech_models.py drafts records from it. Neither decides what
the crosswalk marks as needing a curator.

DisMech curates a model because a paper used it to establish something about a
disease mechanism, so the same model is curated again in every entry that uses
it: a model instance is not yet a NAM, and grouping instances is the first thing
that has to happen. See
https://github.com/monarch-initiative/nams-registry/issues/150.
"""

import os
import re
import shutil
import subprocess
import sys
import tarfile
import tomllib
import unicodedata
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
CROSSWALK = REPO / "conf/dismech_model_crosswalk.yaml"
CACHE = REPO / "cache/dismech"
KB_DIRS = ("kb/disorders", "kb/modules")
TARBALL = "https://codeload.github.com/monarch-initiative/dismech/tar.gz/{ref}"
RAW = "https://raw.githubusercontent.com/monarch-initiative/dismech/{ref}/{path}"

# Greek letters that appear in assay names (α-Sens), so that a candidate's key
# does not depend on whether a curator typed the letter or spelled it out.
GREEK = {"α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "μ": "mu"}

# Trademark marks are dropped before anything else. Unicode decomposition turns
# "™" into the letters "TM", so "U-SENS™" and "U-SENS" would otherwise be
# different methods: the registry record is named "U937 cell line activation
# (U-SENS™) Test" and DisMech writes "U-SENS".
MARKS = str.maketrans("", "", "™®©℠")

# The commit in the `dismech` requirement in pyproject.toml. See
# ref_from_requirement for why it is matched on the repository and not the host.
PIN = re.compile(r"monarch-initiative/dismech(?:\.git)?@([0-9a-fA-F]{7,40})\b")


# --------------------------------------------------------------------------
# Finding DisMech


def ref_from_requirement(entry):
    """Return the commit a ``dismech @ git+…`` requirement pins, or None.

    The requirement is written
    ``dismech @ git+https://github.com/monarch-initiative/dismech@<rev>``, so
    the rev follows the repository, after the last "@". Matching instead on a
    literal "@github.com/" found nothing, because what precedes the host is the
    scheme's "//": that left the tarball fallback dead whenever there was no
    local checkout, which is the CI case. The repository and the rev are
    matched together so that a requirement pointing elsewhere, or one pinning a
    tag rather than a commit, is not mistaken for the pin.
    """
    if not isinstance(entry, str) or not entry.startswith("dismech @"):
        return None
    found = PIN.search(entry)
    return found.group(1) if found else None


def pinned_ref():
    """Return the commit pinned for the dismech dependency in pyproject.toml.

    The pin is the single source of truth for which DisMech this registry is
    built against, so it is read rather than duplicated in a second setting.
    """
    with open(REPO / "pyproject.toml", "rb") as f:
        config = tomllib.load(f)
    for group in (config.get("dependency-groups") or {}).values():
        for entry in group:
            ref = ref_from_requirement(entry)
            if ref:
                return ref
    sys.exit("No dismech pin found in pyproject.toml; add one or set DISMECH_DIR")


def local_dismech():
    """Return a local DisMech checkout's root, or None."""
    if os.environ.get("DISMECH_DIR"):
        root = Path(os.environ["DISMECH_DIR"]).expanduser().resolve()
        if not (root / "kb").is_dir():
            sys.exit(f"DISMECH_DIR is set, but {root / 'kb'} does not exist")
        return root
    root = REPO.parent / "dismech"
    return root if (root / "kb").is_dir() else None


def head_of(root):
    """Return the checkout's HEAD commit, or None if it is not a git checkout."""
    try:
        return subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def fetch_entry(ref, name):
    """Return a cached path for one named DisMech entry at ref, or None.

    One entry is one file of a few tens of kilobytes, which GitHub serves
    directly, so a named entry never needs the repository. Which of the model
    slots' directories holds it is not known from the name, so both are tried;
    a name that is in neither -- spelled differently, or cased differently --
    returns None, and the caller falls back to the whole knowledge base rather
    than reporting the entry as missing.
    """
    stem = name.removesuffix(".yaml")
    paths = [CACHE / ref / directory / f"{stem}.yaml" for directory in KB_DIRS]
    for target in paths:
        if target.is_file():
            return target
    for directory, target in zip(KB_DIRS, paths, strict=True):
        url = RAW.format(ref=ref, path=f"{directory}/{stem}.yaml")
        try:
            with urllib.request.urlopen(url) as response:
                body = response.read()
        except urllib.error.HTTPError as error:
            if error.code == 404:
                continue
            raise
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body)
        print(f"DisMech: fetched {directory}/{stem}.yaml at {ref[:7]}", file=sys.stderr)
        return target
    return None


def download_dismech(ref):
    """Unpack the DisMech directories this registry reads, and return the root.

    The last resort, for ``--all`` or a name GitHub does not serve directly.
    Only the directories in KB_DIRS are unpacked: the whole of ``kb/`` is 401
    MB, of which ``kb/hypotheses`` alone is 95 MB that nothing here reads.
    """
    root = CACHE / ref
    if all((root / directory).is_dir() for directory in KB_DIRS):
        return root
    CACHE.mkdir(parents=True, exist_ok=True)
    archive = CACHE / f"{ref}.tar.gz"
    print(f"DisMech: downloading {ref[:7]} from GitHub", file=sys.stderr)
    urllib.request.urlretrieve(TARBALL.format(ref=ref), archive)
    unpacked = CACHE / f".unpack-{ref}"
    with tarfile.open(archive) as tar:
        prefix = tar.getnames()[0].split("/")[0]
        wanted = tuple(f"{prefix}/{directory}/" for directory in KB_DIRS)
        members = [m for m in tar.getmembers() if m.name.startswith(wanted)]
        tar.extractall(unpacked, members=members, filter="data")
    for directory in KB_DIRS:
        target = root / directory
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.is_dir():
            continue
        (unpacked / prefix / directory).rename(target)
    shutil.rmtree(unpacked)
    archive.unlink()
    return root


def warn_if_not_checked_against(root, head, crosswalk):
    """Warn when the knowledge base is not the commit the crosswalk was read."""
    expected = crosswalk.get("checked_against") or ""
    if head and expected and not head.startswith(expected):
        print(
            f"DisMech: warning: {root} is at {head[:7]}, but the crosswalk was "
            f"checked against {expected[:7]}. New model types will be reported "
            "as unmapped rather than mapped wrongly.",
            file=sys.stderr,
        )


def dismech_files(crosswalk, entries, want_all):
    """Return (files, provenance): the DisMech entry files to read.

    A local DisMech is read in place, and is how anyone with a checkout --
    which is most people working in this registry -- reads it: nothing is
    downloaded or cached. In order,

    1. ``DISMECH_DIR``, if it is set;
    2. ``../dismech``, beside this repository;
    3. GitHub, at the commit ``pyproject.toml`` pins, or ``DISMECH_REF``.

    Only the third caches anything, under ``cache/dismech/<commit>/``, which is
    not committed: named entries are fetched one file at a time, and the
    repository is downloaded only for ``--all``.
    """
    root = local_dismech()
    if root:
        head = head_of(root)
        warn_if_not_checked_against(root, head, crosswalk)
        provenance = f"local checkout {root} at {(head or 'unknown')[:7]}"
        return entry_files(root, entries, want_all), provenance
    ref = os.environ.get("DISMECH_REF") or pinned_ref()
    if not want_all:
        found = [(name, fetch_entry(ref, name)) for name in entries]
        missing = [name for name, path in found if path is None]
        if not missing:
            files = [path for _, path in found]
            return files, f"github at {ref[:7]}, {len(files)} file(s) fetched by name"
        print(
            f"DisMech: {', '.join(missing)} not served by that name; reading the "
            "whole knowledge base to match it",
            file=sys.stderr,
        )
    root = download_dismech(ref)
    return entry_files(root, entries, want_all), f"github tarball at {ref[:7]}"


# --------------------------------------------------------------------------
# Reading the models


def normalise(text):
    """Return a comparison key: lowercase, de-accented, alphanumerics only.

    Used for grouping instances and for finding an existing registry record. It
    is deliberately an equality key and never a substring test: a search for
    "SARA" finds a tumour organoid record, and one for "lymph node" finds a
    hyaluronan organoid record, so substring matching invents duplicates.
    """
    text = "".join(GREEK.get(c, c) for c in (text or "").translate(MARKS))
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def keys_for(name):
    """Return the comparison keys a model name should be matched on.

    A DisMech name often carries its own acronym, as in "Human Cell Line
    Activation Test (h-CLAT)". Both the full name and each parenthesised
    fragment are keys, because the registry may hold either form.
    """
    keys = {normalise(name)}
    for inner in re.findall(r"\(([^)]*)\)", name or ""):
        if key := normalise(inner):
            keys.add(key)
    outside = normalise(re.sub(r"\([^)]*\)", "", name or ""))
    if outside:
        keys.add(outside)
    return {k for k in keys if len(k) > 2}


# Words that say what kind of thing a method is rather than which method it is.
# A registry record may be "KeratinoSens test method" where DisMech writes
# "KeratinoSens", and the two are the same NAM.
GENERIC = {
    "test",
    "tests",
    "method",
    "methods",
    "assay",
    "assays",
    "model",
    "models",
    "system",
    "systems",
    "the",
    "a",
    "an",
    "of",
    "for",
    "and",
    "with",
    "in",
    "vitro",
    "vivo",
    "chemico",
    "silico",
}


def tokens_for(name):
    """Return the distinguishing words of a name, for word-level matching.

    Matching on whole normalised strings misses "KeratinoSens" against
    "KeratinoSens test method"; matching on character substrings invents
    duplicates, because "SARA" occurs inside unrelated text. Words are the
    level that works: a name's distinguishing words, with the kind-of-thing
    words dropped.
    """
    text = "".join(GREEK.get(c, c) for c in (name or "").translate(MARKS))
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    words = re.split(r"[^a-z0-9]+", text.lower())
    return {w for w in words if w and w not in GENERIC}


def token_match(left, right):
    """Return "exact", "partial" or None for two token sets.

    A partial match is one set contained in the other, which is how a record
    that names the same method more specifically is found. It is reported for a
    curator to confirm, never treated as settled: the contained set must carry a
    word distinctive enough to be worth showing.
    """
    if not left or not right:
        return None
    if left == right:
        return "exact"
    # Whichever set is contained in the other, tested explicitly. Picking the
    # smaller by length is wrong: for two sets of equal size, min and max both
    # return the first argument, so every same-size pair compares equal to
    # itself and matches. That bug made "Buehler occluded patch test" match
    # "3D in vitro HepG2 spheroid model".
    if left < right:
        smaller = left
    elif right < left:
        smaller = right
    else:
        return None
    if any(len(word) >= 4 for word in smaller):
        return "partial"
    return None


def entry_files(root, selectors, want_all):
    """Return the DisMech files to read, for --entry selectors or --all."""
    files = []
    for directory in KB_DIRS:
        files.extend(sorted((root / directory).glob("*.yaml")))
    if want_all:
        return files
    wanted = {normalise(s.replace(".yaml", "")) for s in selectors}
    chosen = [f for f in files if normalise(f.stem) in wanted]
    missing = wanted - {normalise(f.stem) for f in chosen}
    if missing:
        sys.exit(f"No DisMech entry or module matches: {', '.join(sorted(missing))}")
    return chosen


def harvest(files, crosswalk):
    """Return (instances, unmapped_fields) read from the DisMech files."""
    slots = crosswalk["slots"]
    mapped_fields = set(crosswalk["fields"])
    instances, unmapped = [], defaultdict(set)
    for path in files:
        try:
            entry = yaml.safe_load(path.read_text())
        except yaml.YAMLError as error:
            print(f"DisMech: cannot read {path.name}: {error}", file=sys.stderr)
            continue
        if not isinstance(entry, dict):
            continue
        for slot, config in slots.items():
            if not config.get("in_scope"):
                continue
            for index, model in enumerate(entry.get(slot) or []):
                if not isinstance(model, dict):
                    continue
                for field in model:
                    if field not in mapped_fields:
                        unmapped[field].add(f"{path.stem}:{slot}")
                type_field = config.get("type_field")
                instances.append(
                    {
                        "entry": path.stem,
                        "entry_name": entry.get("name") or path.stem,
                        "slot": slot,
                        "index": index,
                        "name": model.get("name") or "(unnamed)",
                        "type_value": model.get(type_field) if type_field else None,
                        "namo_type": model.get(config.get("namo_type_field") or ""),
                        "publication": model.get("publication"),
                        "has_evidence": bool(model.get("evidence")),
                        "has_mechanism_link": bool(model.get("modeled_mechanisms")),
                        "description": (model.get("description") or "").strip(),
                    }
                )
    return instances, unmapped


def group(instances):
    """Group model instances into candidate NAMs, one per distinct model.

    Instances are grouped on the normalised-name keys they share. Grouping by
    name alone can be wrong in both directions, so each candidate records the
    publications of its instances: one candidate citing several papers is a
    question for a curator, not an answer.
    """
    candidates, by_key = [], {}
    for instance in sorted(instances, key=lambda i: (i["name"], i["entry"])):
        keys = keys_for(instance["name"])
        found = next((by_key[k] for k in keys if k in by_key), None)
        if found is None:
            found = {
                "name": instance["name"],
                "keys": set(),
                "tokens": set(),
                "instances": [],
                "publications": set(),
                "slots": set(),
            }
            candidates.append(found)
        found["keys"] |= keys
        found["tokens"] |= tokens_for(instance["name"])
        found["instances"].append(instance)
        found["slots"].add(instance["slot"])
        if instance["publication"]:
            found["publications"].add(str(instance["publication"]))
        for key in found["keys"]:
            by_key[key] = found
    return candidates


# --------------------------------------------------------------------------
# What the registry already holds


def registry_index():
    """Return (keys, tokens, references) indexes of the NAM records in nams/.

    keys maps a normalised name, synonym or record id to the record's file, for
    equality matching. tokens pairs each record's distinguishing words with its
    file, for word-level matching. references maps a reference CURIE to the
    files citing it, which catches a model the registry holds under a quite
    different name.
    """
    keys, token_sets, references = {}, [], defaultdict(set)
    for path in sorted((REPO / "nams").glob("*.yaml")):
        try:
            record = yaml.safe_load(path.read_text())
        except yaml.YAMLError:
            continue
        if not isinstance(record, dict):
            continue
        model = record.get("model") or {}
        names = [model.get("id"), model.get("name"), *(record.get("synonyms") or [])]
        for name in filter(None, names):
            for key in keys_for(str(name)):
                keys.setdefault(key, path.name)
            if words := tokens_for(str(name)):
                token_sets.append((words, path.name))
        for reference in model.get("references") or []:
            if isinstance(reference, dict) and reference.get("id"):
                references[str(reference["id"]).lower()].add(path.name)
        for statement in (record.get("applications") or []) + (
            record.get("limitations") or []
        ):
            for reference in statement.get("supporting_references") or []:
                references[str(reference).lower()].add(path.name)
    return keys, token_sets, references


def existing(candidate, keys, token_sets, references):
    """Return (file_or_None, how) for a registry record already covering this.

    Three passes, strongest first, so a curator can see how firm the match is: a
    name the registry holds outright, a name whose distinguishing words contain
    or are contained by it, and failing both, a record citing the same paper.
    """
    for key in sorted(candidate["keys"]):
        if key in keys:
            return keys[key], "name"
    partials = set()
    for words, filename in token_sets:
        match = token_match(candidate["tokens"], words)
        if match == "exact":
            return filename, "name"
        if match == "partial":
            partials.add(filename)
    if partials:
        return ", ".join(sorted(partials)), "partial name, check"
    for publication in candidate["publications"]:
        if hits := references.get(publication.lower()):
            return ", ".join(sorted(hits)), "publication only, check"
    return None, ""


# --------------------------------------------------------------------------
# The NAMO class, and the questions


def classify(candidate, crosswalk):
    """Return (namo_type, source, question) for a candidate.

    DisMech's own namo_type wins where it is populated; otherwise the model type
    enums are mapped through the crosswalk. A type the crosswalk does not hold is
    never guessed: it comes back as a question.
    """
    questions = []
    declared = {i["namo_type"] for i in candidate["instances"] if i.get("namo_type")}
    if declared and crosswalk.get("prefer_namo_type"):
        if len(declared) > 1:
            questions.append(
                f"DisMech declares more than one namo_type: {', '.join(sorted(declared))}"
            )
        value = min(declared)
        return value.split(":")[-1], "dismech namo_type", questions

    types = crosswalk["types"]
    values = {i["type_value"] for i in candidate["instances"] if i.get("type_value")}
    for slot in candidate["slots"]:
        if note := (crosswalk["slots"][slot].get("needs_curator")):
            questions.append(f"{slot}: {note}")
    if not values:
        questions.append(
            "DisMech records no model type for this model, so the NAMO class has "
            "to come from the description."
        )
        return None, "none", questions
    if len(values) > 1:
        questions.append(
            f"Instances disagree on the DisMech type: {', '.join(sorted(values))}"
        )
    mapped, source = None, "unmapped"
    for value in sorted(values):
        rule = types.get(value)
        if rule is None:
            questions.append(
                f"The crosswalk has no rule for DisMech type {value}; add one to "
                "conf/dismech_model_crosswalk.yaml."
            )
            continue
        if rule.get("needs_curator"):
            questions.append(f"{value}: {rule['needs_curator']}")
        if rule.get("namo_type") and mapped is None:
            mapped, source = rule["namo_type"], f"crosswalk from {value}"
    return mapped, source, questions


def questions_for(candidate, crosswalk):
    """Return every question a candidate raises, class questions included."""
    namo_type, source, questions = classify(candidate, crosswalk)
    if len(candidate["publications"]) > 1:
        questions.append(
            "Instances cite different papers ("
            + ", ".join(sorted(candidate["publications"]))
            + "), so these may be different models sharing a name, or one model "
            "with several papers."
        )
    if not candidate["publications"]:
        questions.append("No DisMech instance names a publication.")
    if re.search(r"\bmodels\b", candidate["name"], re.IGNORECASE):
        questions.append(
            "The name is plural, so this may be a group of models rather than one "
            "NAM. One record per NAM: say which."
        )
    if any(i["has_mechanism_link"] for i in candidate["instances"]):
        questions.append(
            "Carries a ModelMechanismLink (mechanism, fidelity, scale, "
            "divergences) that no registry slot holds; see #110."
        )
    return namo_type, source, questions
