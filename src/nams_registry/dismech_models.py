"""Read the models DisMech curates, as candidate NAM records for this registry.

The parts two scripts need: finding a DisMech knowledge base, reading its model
slots, grouping instances into candidate NAMs, matching those against the
records already in ``namo_records/``, and deriving a candidate's NAMO class through
conf/dismech_model_crosswalk.yaml.

scripts/fetch_dismech_models.py reports what is here as an inventory, and
scripts/write_dismech_models.py drafts records from it. Neither decides what
the crosswalk marks as needing a curator.

DisMech curates a model because a paper used it to establish something about a
disease mechanism, so the same model is curated again in every entry that uses
it: a model instance is not yet a NAM, and grouping instances is the first thing
that has to happen. See
https://github.com/monarch-initiative/nams-registry/issues/150.

Terms, as docs/importing-models-from-dismech.md defines them:

- A *model instance* is one item in one of a DisMech entry's model lists
  (experimental_models, computational_models or animal_models), in a disease
  entry or a mechanism module. It is a model as curated in one place,
  identified as entry:slot:index. A model curated under three diseases is three
  instances.
- A *candidate NAM*, or *candidate*, is the instances this module judges to be
  one model. It is what would become one NAM record in namo_records/, and a proposal
  rather than a confirmed NAM: what could not be settled about it is raised as
  questions.

Two instances are one model only when their whole names are equal under
normalise(); a model with no name is a candidate on its own. group() makes
that judgement. Weaker resemblances are never merged; variant_overlaps() finds
them and questions_for() raises them for a curator.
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
from collections import defaultdict, namedtuple
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
CROSSWALK = REPO / "conf/dismech_model_crosswalk.yaml"
CACHE = REPO / "cache/dismech"
KB_DIRS = ("kb/disorders", "kb/modules")

# Inside cache/dismech/<ref>/: entries fetched one by one, the full unpack, and
# the marker that says the unpack finished. The two must not share a tree; see
# download_dismech.
BY_NAME = "by-name"
FULL = "full"
COMPLETE = ".complete"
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


def reusable(ref):
    """Whether what was cached for ref can be trusted to still be ref.

    A commit is immutable, so its cache never goes stale. A branch or tag name
    moves, and a cache keyed on the name would be read for ever as though it
    were the commit it held the day it was written. DISMECH_REF accepts either,
    so anything that is not commit-shaped is fetched again every time.
    """
    return bool(re.fullmatch(r"[0-9a-fA-F]{7,40}", ref))


def fetch_entry(ref, name):
    """Return a cached path for one named DisMech entry at ref, or None.

    One entry is one file of a few tens of kilobytes, which GitHub serves
    directly, so a named entry never needs the repository. Which of the model
    slots' directories holds it is not known from the name, so both are tried.

    None means "ask for the whole knowledge base", and the caller falls back to
    it rather than reporting the entry as missing. That covers a name GitHub
    cannot serve as a filename at all: a name is only tried here when it is a
    plain filename stem, because a space makes urlopen raise InvalidURL and a
    non-ASCII character makes it raise UnicodeEncodeError, neither of which is
    an HTTPError, so `just dismech-model-inventory "contact dermatitis"` used
    to die in a traceback instead of falling back. The same check keeps "/" and
    ".." out of the URL and out of the cache path.
    """
    stem = name.removesuffix(".yaml")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", stem) or stem.startswith("."):
        return None
    paths = [
        CACHE / ref / BY_NAME / directory / f"{stem}.yaml" for directory in KB_DIRS
    ]
    if reusable(ref):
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

    Files fetched one by one live apart from this unpack, under BY_NAME, and
    completion is a marker file written last rather than the directories being
    present. Sharing one tree did something worse than waste a download: a
    by-name fetch left ``kb/disorders/`` holding a single entry, which this
    function read as "already unpacked", so the next ``--all`` reported the
    whole registry's worth of candidates from one file and said nothing.
    """
    root = CACHE / ref / FULL
    if (root / COMPLETE).is_file() and reusable(ref):
        return root
    if root.exists():
        shutil.rmtree(root)
    CACHE.mkdir(parents=True, exist_ok=True)
    archive = CACHE / f"{ref}.tar.gz"
    print(f"DisMech: downloading {ref[:7]} from GitHub", file=sys.stderr)
    urllib.request.urlretrieve(TARBALL.format(ref=ref), archive)
    unpacked = CACHE / f".unpack-{ref}"
    try:
        with tarfile.open(archive) as tar:
            prefix = tar.getnames()[0].split("/")[0]
            wanted = tuple(f"{prefix}/{directory}/" for directory in KB_DIRS)
            members = [m for m in tar.getmembers() if m.name.startswith(wanted)]
            tar.extractall(unpacked, members=members, filter="data")
        for directory in KB_DIRS:
            target = root / directory
            target.parent.mkdir(parents=True, exist_ok=True)
            (unpacked / prefix / directory).rename(target)
        (root / COMPLETE).write_text(f"{ref}\n")
    finally:
        shutil.rmtree(unpacked, ignore_errors=True)
        archive.unlink(missing_ok=True)
    return root


def warn_if_not_checked_against(root, head, crosswalk):
    """Warn when the knowledge base is not the commit the crosswalk was read.

    Either abbreviation may be the shorter: DISMECH_REF can be given as a
    seven-character ref while `checked_against` is eleven, and asking only
    whether the ref starts with the expected commit then warned about two
    spellings of the same commit.
    """
    expected = crosswalk.get("checked_against") or ""
    agree = (
        head and expected and (head.startswith(expected) or expected.startswith(head))
    )
    if head and expected and not agree:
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
    warn_if_not_checked_against("GitHub", ref, crosswalk)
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


def informative_bracket(inner):
    """Whether a parenthesised fragment may be another name for the method.

    A parenthesis holds a second name often enough to be worth reading --
    "(h-CLAT)", and the registry's own "Interleukin-8 Reporter Gene Assay
    (IL-8 Luc assay)" -- and a qualifier shared by unrelated models just as
    often: the species, a guideline reference, a mouse strain, a Cre driver, a
    differentiation protocol.

    Nothing in the text separates the two reliably. "IL-8 Luc assay" is three
    words with capitals and a digit; so is "2D monolayer culture". Requiring a
    single capitalised word threw away the IL-8 Luc match and kept
    "(iPSC-derived)", so the filter only removes what is certainly not a name:
    a species, a guideline reference, a bare guideline number.

    **The safety is elsewhere, and has to be.** A fragment admitted here is
    never grouped on (see group()) and a registry match made through one is
    reported as a check, never as a name. Judging a fragment by its text is
    what failed; making the fragment unable to merge two models is what fixed
    it.
    """
    tokens = tokens_for(inner)
    if not tokens or tokens & GUIDELINE_WORDS:
        return False
    return any(
        token not in NOT_A_NAME and not re.fullmatch(r"\d+[a-z]?", token)
        for token in tokens
    )


def name_keys(name):
    """Return (whole, variants): the keys to match a model name on.

    Only the whole name is firm. Everything else -- the name with its
    parentheses stripped, and each parenthesised fragment that could be a name
    -- is a variant: good enough to find a record with and to raise a question
    with, never good enough to merge two models or to call a match settled.

    Both kinds of variant turned out to merge real models, in mirror-image
    ways. A bracketed fragment merged models that share a qualifier:
    "(Nothobranchius furzeri)" made nine killifish models one candidate.
    Stripping the brackets merged models that differ *only* in the bracket,
    where the bracket carries the whole distinction: "Cbg knockout mouse
    (Petersen 2006)" with "(Richard 2010)", "Cdh11 null mouse (calvaria)" with
    "(cardiac valves)", two Alpk3 lines distinguished by strain and laboratory.
    Measured on DisMech f153783, that key alone joined 45 of the 87
    multi-instance candidates it produced, every one of them wrongly.

    What is left is exact names, which is what DisMech produces when it curates
    the same model for a second disease: 47 candidates hold more than one
    instance on that basis.
    """
    whole = {k for k in {normalise(name)} if len(k) > 2}
    variants = set()
    if outside := normalise(re.sub(r"\([^)]*\)", "", name or "")):
        variants.add(outside)
    for inner in re.findall(r"\(([^)]*)\)", name or ""):
        if informative_bracket(inner) and (key := normalise(inner)):
            variants.add(key)
    return whole, {k for k in variants if len(k) > 2} - whole


def keys_for(name):
    """Return every comparison key for a model name, whole and variants."""
    whole, variants = name_keys(name)
    return whole | variants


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

# Words that can fill a parenthesis without naming the method: what the cells
# came from, and which guideline the method is run under. See
# informative_bracket.
NOT_A_NAME = {
    "human",
    "humans",
    "mouse",
    "mice",
    "murine",
    "rat",
    "rats",
    "rabbit",
    "guinea",
    "pig",
    "pigs",
    "porcine",
    "bovine",
    "canine",
    "dog",
    "monkey",
    "zebrafish",
    "primary",
    "donor",
    "donors",
    "patient",
    "patients",
    "healthy",
    "control",
    "controls",
}

GUIDELINE_WORDS = {
    "oecd",
    "oecdtg",
    "tg",
    "tgs",
    "iso",
    "astm",
    "guideline",
    "guidelines",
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


def classification_values(entry):
    """Return the classification values a DisMech entry is filed under.

    DisMech's ``classifications`` block holds one slot per scheme
    (``harrisons_chapter``, ``mechanistic_category`` and so on), each one
    assignment or a list of them, with the value in ``classification_value``.
    Only the values are returned: notes and evidence under an assignment are
    not a classification, and matching them would select an entry for a word
    in a curator's note. A ``classifications`` that is not a mapping, which
    DisMech's schema does not allow but a hand-edited entry could hold, yields
    no values rather than stopping the inventory.
    """
    block = entry.get("classifications")
    if not isinstance(block, dict):
        return []
    values = set()
    for assigned in block.values():
        for item in assigned if isinstance(assigned, list) else [assigned]:
            if isinstance(item, dict) and item.get("classification_value"):
                values.add(str(item["classification_value"]))
    return sorted(values)


def cited_references(model):
    """Return the references a DisMech model's evidence cites, at any depth.

    Evidence sits on the model, on each of its mechanism links and on each
    link's readouts, as items carrying a ``reference``. A model that names no
    ``publication`` often cites its paper only here.
    """
    found = set()

    def walk(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key == "reference" and isinstance(item, str):
                    found.add(item)
                else:
                    walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(model.get("evidence"))
    walk(model.get("modeled_mechanisms"))
    return sorted(found)


def select(candidates, mechanism=None, classification=None):
    """Return the candidates a mechanism or classification pattern selects.

    The pattern is tested against each model instance in a candidate, because
    mechanism links and the entry's classification belong to one curation of
    the model, not to the candidate as a whole.

    ``mechanism`` is a regular expression matched, ignoring case, against the
    targets of a model's mechanism links: the names of the mechanism nodes it
    is held to model. ``classification`` is matched against the classification
    values of the entry the model is curated in. A candidate is kept when any
    of its instances matches either pattern given; with neither, every
    candidate is kept.

    Candidates are selected whole, after grouping. A registry record is made
    for the candidate, so the curator needs every entry, paper and question it
    has, not only those of the instances that matched: a model curated in an
    endocrine entry and in one with no classification block is still one
    model.

    Both read what the model and its entry record. A model with no mechanism
    link is never selected by ``mechanism``, and a disease node that conforms
    to a module node is matched by its own name, not the module node's.
    """
    if not mechanism and not classification:
        return list(candidates)
    mech = re.compile(mechanism, re.IGNORECASE) if mechanism else None
    cls = re.compile(classification, re.IGNORECASE) if classification else None

    def matches(instance):
        return bool(
            (mech and any(mech.search(t) for t in instance["mechanism_targets"]))
            or (cls and any(cls.search(v) for v in instance["classifications"]))
        )

    return [c for c in candidates if any(matches(i) for i in c["instances"])]


def harvest(files, crosswalk):
    """Return (instances, unmapped_fields) read from the DisMech files.

    Each instance is one model instance: one item in one model slot of one
    entry, identified by its entry, slot and index. Nothing is grouped here, so
    a model curated in three entries comes back three times; group() turns
    instances into candidates.
    """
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
        classes = classification_values(entry)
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
                        "named": bool(model.get("name")),
                        "type_value": model.get(type_field) if type_field else None,
                        "namo_type": model.get(config.get("namo_type_field") or ""),
                        "publication": model.get("publication"),
                        "has_evidence": bool(model.get("evidence")),
                        "has_mechanism_link": bool(model.get("modeled_mechanisms")),
                        "mechanism_targets": [
                            str(link["target"])
                            for link in model.get("modeled_mechanisms") or []
                            if isinstance(link, dict) and link.get("target")
                        ],
                        "classifications": classes,
                        "cited_references": cited_references(model),
                        "description": (model.get("description") or "").strip(),
                    }
                )
    return instances, unmapped


def group(instances):
    """Group model instances into candidate NAMs, one per distinct model.

    This is where instances are judged to be the same model. Two instances are
    one candidate only when their whole names are equal under normalise(),
    which drops case, punctuation, accents and trademark marks and spells out
    Greek letters; nothing else about them is compared. A model with no name is
    a candidate on its own.

    Instances are grouped on the whole name they share. Grouping by name alone
    can be wrong in both directions, so each candidate records the publications
    and slots of its instances, and a candidate that spans several of either is
    a question for a curator rather than an answer.

    **Only the whole name is grouped on.** A variant key -- the name with its
    brackets stripped, or a bracketed fragment -- is kept for matching against
    the registry, where a hit through one is reported as a check, and for
    raising a question where two candidates share it. Neither kind may merge
    two models, because both kinds did: a fragment merged models sharing a
    qualifier, and stripping the brackets merged models whose brackets were the
    only thing telling them apart. A question is visible and a curator can act
    on it; a merge is invisible, and the model it swallows is never imported.

    Where an instance's keys reach two candidates, those candidates are merged,
    so the grouping does not depend on the order the instances arrive in.
    """
    candidates, by_key = [], {}
    for instance in sorted(instances, key=lambda i: (i["name"], i["entry"])):
        if instance["named"]:
            whole, variants = name_keys(instance["name"])
            tokens = tokens_for(instance["name"])
        else:
            # A model DisMech gives no name is its own candidate. Grouping on
            # the "(unnamed)" placeholder made one key, so every nameless model
            # in the knowledge base became a single candidate spanning slots
            # and entries, which could then be matched against the registry as
            # though it were one NAM.
            whole = {f"{instance['entry']}:{instance['slot']}:{instance['index']}"}
            variants, tokens = set(), set()
        reached = []
        for key in sorted(whole):
            candidate = by_key.get(key)
            if candidate is not None and candidate not in reached:
                reached.append(candidate)
        found = reached[0] if reached else None
        if found is None:
            found = {
                "name": instance["name"],
                "keys": set(),
                "whole": set(),
                "variants": set(),
                "tokens": set(),
                "instances": [],
                "publications": set(),
                "cited_references": set(),
                "slots": set(),
            }
            candidates.append(found)
        for other in reached[1:]:
            for field in (
                "keys",
                "whole",
                "variants",
                "tokens",
                "publications",
                "cited_references",
                "slots",
            ):
                found[field] |= other[field]
            found["instances"].extend(other["instances"])
            candidates.remove(other)
        found["whole"] |= whole
        found["variants"] |= variants
        found["keys"] |= whole | variants
        found["tokens"] |= tokens
        found["instances"].append(instance)
        found["slots"].add(instance["slot"])
        if instance["publication"]:
            found["publications"].add(str(instance["publication"]))
        found["cited_references"] |= set(instance.get("cited_references") or [])
        for key in found["whole"]:
            by_key[key] = found
    return candidates


def variant_overlaps(candidates):
    """Return {candidate name: the other candidates sharing a variant key}.

    What grouping on variants used to do silently, offered as a question
    instead. Two candidates whose bracket-stripped names or bracketed fragments
    agree may be one model named two ways, or two models that share a species,
    a strain, a protocol, or a bracket that is the only thing between them: the
    key cannot tell those apart, and a curator can.

    Whole names are indexed alongside variants, because the pair most likely to
    be one model named twice is a bare name against its own bracketed form:
    "h-CLAT" with "Human Cell Line Activation Test (h-CLAT)", or "Zebrafish"
    with "Zebrafish (CRISPR knockout)". A bare name has no variant of its own --
    stripping brackets it does not have returns the whole name, which
    ``name_keys`` then drops -- so comparing variants with variants alone left
    exactly that pair with no question. A key is worth asking about only where
    at least one side holds it as a variant: two candidates cannot share a
    whole name, because sharing one is what grouping has already acted on.
    """
    holders = defaultdict(list)
    for candidate in candidates:
        for key in candidate["variants"]:
            holders[key].append((candidate, True))
        for key in candidate["whole"]:
            holders[key].append((candidate, False))
    overlaps = defaultdict(set)
    for key, sharing in holders.items():
        if len(sharing) < 2 or not any(as_variant for _, as_variant in sharing):
            continue
        for candidate, _ in sharing:
            others = [c["name"] for c, _ in sharing if c is not candidate]
            overlaps[candidate["name"]] |= {f"{name} (on `{key}`)" for name in others}
    return overlaps


# --------------------------------------------------------------------------
# What the registry already holds

RegistryIndex = namedtuple("RegistryIndex", "keys variants token_sets references")


def registry_index(directory=None):
    """Return (keys, tokens, references) indexes of the NAM records in namo_records/.

    The directory is an argument so that the index can be built over a few
    records in a test; it defaults to this repository's ``namo_records/``.

    keys maps a record's whole name, synonym or id to its file, for equality
    matching, and variants does the same for the weaker keys: the name with its
    parentheses stripped, and each bracketed fragment. The two are kept apart
    because a record is named "U937 cell line activation (U-SENS) Test", and
    because another is named "Primary keratinocytes" where DisMech writes
    "Primary keratinocytes (mouse)". Both are worth reporting and neither is
    the firm match a whole name would be -- a distinction that is only honest
    if it holds on the registry's side of the comparison as well as DisMech's.

    tokens pairs each record's distinguishing words with its file, for
    word-level matching. references maps a reference CURIE to the files citing
    it, which catches a model the registry holds under a quite different name.
    """
    keys, variants, token_sets, references = {}, {}, [], defaultdict(set)
    for path in sorted(Path(directory or REPO / "namo_records").glob("*.yaml")):
        try:
            record = yaml.safe_load(path.read_text())
        except yaml.YAMLError:
            continue
        if not isinstance(record, dict):
            continue
        model = record.get("model") or {}
        names = [model.get("id"), model.get("name"), *(record.get("synonyms") or [])]
        for name in filter(None, names):
            whole_set, variant_set = name_keys(str(name))
            for key in whole_set:
                keys.setdefault(key, path.name)
            for key in variant_set:
                variants.setdefault(key, path.name)
            if words := tokens_for(str(name)):
                token_sets.append((words, path.name))
        for reference in model.get("references") or []:
            if isinstance(reference, dict) and reference.get("id"):
                references[str(reference["id"]).lower()].add(path.name)
        for statement in (record.get("applications") or []) + (
            record.get("limitations") or []
        ):
            # A record is read here before the schema has validated it, so a
            # string or a null where a statement belongs must not abort an
            # inventory of every other record.
            if not isinstance(statement, dict):
                continue
            for reference in statement.get("supporting_references") or []:
                references[str(reference).lower()].add(path.name)
    return RegistryIndex(keys, variants, token_sets, references)


def existing(candidate, index):
    """Return (file_or_None, how) for a registry record already covering this.

    Passes in order of firmness, stopping at the first hit. Only a whole name
    on both sides, or equal distinguishing words, is firm. A match that needs a
    variant key -- brackets stripped, or a bracketed fragment -- on either side
    of the comparison is reported as a check, as is a containment or a shared
    publication.

    The asymmetry matters because the two ways of being wrong do not cost the
    same. A missed match duplicates a record, and a reviewer sees it. A wrong
    firm match hides a NAM that should have been imported, and nobody sees it.
    """
    for key in sorted(candidate["whole"]):
        if key in index.keys:
            return index.keys[key], "name"
    for key in sorted(candidate["whole"]):
        if key in index.variants:
            return index.variants[key], "matches name variant"
    for key in sorted(candidate["variants"]):
        if key in index.keys:
            return index.keys[key], "matches name variant"
        if key in index.variants:
            return index.variants[key], "matches name variant"
    partials = set()
    for words, filename in index.token_sets:
        match = token_match(candidate["tokens"], words)
        if match == "exact":
            return filename, "name"
        if match == "partial":
            partials.add(filename)
    if partials:
        return ", ".join(sorted(partials)), "partial name match"
    for publication in candidate["publications"]:
        if hits := index.references.get(publication.lower()):
            return ", ".join(sorted(hits)), "same publication only"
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
    # The slot questions first: a candidate grouped across experimental_models
    # and animal_models has to carry the animal-model question whether or not
    # DisMech states its NAMO class, and asking them after the namo_type return
    # dropped it for exactly the candidates that span both.
    for slot in sorted(candidate["slots"]):
        if note := (crosswalk["slots"][slot].get("needs_curator")):
            questions.append(f"{slot}: {note}")
    declared = {i["namo_type"] for i in candidate["instances"] if i.get("namo_type")}
    if declared and crosswalk.get("prefer_namo_type"):
        if len(declared) > 1:
            questions.append(
                f"DisMech declares more than one namo_type: {', '.join(sorted(declared))}"
            )
        value = min(declared)
        return value.split(":")[-1], "dismech namo_type", questions

    types = crosswalk["types"]
    # A slot whose type field is free text is not looked up in `types`.
    # animal_models carries `category`, which is not an enum at all: of 3,683
    # animal instances, 3,331 leave it empty and the rest spell it as they
    # like -- Knockout, KNOCKOUT, Genetic, Transgenic. Mapping it would have
    # asked a curator to add a crosswalk rule for each of 3,600-odd animal
    # candidates, for rules nobody intends to write. The slot's own question
    # is what that candidate needs.
    typed = [
        i
        for i in candidate["instances"]
        if crosswalk["slots"][i["slot"]].get("type_is_enum") is not False
    ]
    values = {i["type_value"] for i in typed if i.get("type_value")}
    if not values:
        # A slot may state the class for everything in it, whatever its type
        # field says: animal_models is AnimalModel whether DisMech wrote
        # "Knockout", "Transgenic" or nothing at all. Only where every instance
        # sits in slots that agree, so that a candidate spanning two slots is
        # not typed from one of them.
        from_slots = {
            crosswalk["slots"][slot].get("namo_type") for slot in candidate["slots"]
        }
        if len(from_slots) == 1 and (only := from_slots.pop()):
            return only, "crosswalk slot default", questions
        if typed:
            questions.append(
                "DisMech records no model type for this model, so the NAMO class "
                "has to come from the description."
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


def questions_for(candidate, crosswalk, overlaps_by_name=None):
    """Return every question a candidate raises, class questions included.

    overlaps_by_name comes from variant_overlaps() over the whole candidate
    list, since whether a bracketed fragment is shared cannot be seen from one
    candidate.
    """
    namo_type, source, questions = classify(candidate, crosswalk)
    overlaps = (overlaps_by_name or {}).get(candidate["name"]) or set()
    if len(candidate["publications"]) > 1:
        questions.append(
            "Instances cite different papers ("
            + ", ".join(sorted(candidate["publications"]))
            + "), so these may be different models sharing a name, or one model "
            "with several papers."
        )
    if not candidate["publications"]:
        cited = sorted(candidate.get("cited_references") or [])
        if cited:
            questions.append(
                "No DisMech instance names a publication; its evidence cites "
                + ", ".join(cited)
                + ". Check which of these is the paper the model comes from."
            )
        else:
            questions.append("No DisMech instance names a publication.")
    if not all(i["named"] for i in candidate["instances"]):
        questions.append(
            "DisMech records no name for this model, so it stands on its own "
            "rather than being grouped with anything. Name it from the "
            "description before writing a record."
        )
    if len(candidate["slots"]) > 1:
        questions.append(
            "One name, instances in "
            + " and ".join(sorted(candidate["slots"]))
            + ": either DisMech types the same model two ways, or these are two "
            "models sharing a name. Say which before writing a record."
        )
    if overlaps:
        questions.append(
            "Shares a name variant with "
            + "; ".join(sorted(overlaps))
            + ". Not grouped on it -- the same name without its brackets, or "
            "the same bracketed fragment, can mean one model named two ways or "
            "two models a bracket apart -- so say whether these are the same "
            "NAM."
        )
    if re.search(r"\bmodels\b", candidate["name"], re.IGNORECASE):
        questions.append(
            "The name is plural, so this may be a group of models rather than one "
            "NAM. One record per NAM: say which."
        )
    return namo_type, source, questions


def notes_for(candidate):
    """Return what a curator should know about a candidate but need not decide.

    Kept apart from questions_for() so that the decisions are not buried: the
    mechanism-link note alone sits on most candidates.
    """
    notes = []
    if any(i["has_mechanism_link"] for i in candidate["instances"]):
        notes.append(
            "Carries a ModelMechanismLink (mechanism, fidelity, scale, "
            "divergences) that no registry slot holds; see #110."
        )
    return notes
