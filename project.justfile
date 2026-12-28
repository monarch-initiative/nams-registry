## Add your own just recipes here. This is imported by the main justfile.

# Overriding recipes from the root justfile by adding a recipe with the same
# name in this file is not possible until a known issue in just is fixed,
# https://github.com/casey/just/issues/2540

# Import KG-Registry resources in the nams collection into resources/
[group('data')]
import-kg-registry *args:
  uv run python -m nams_registry.import_kg_registry {{args}}

# Validate every resource file in resources/
[group('data')]
validate-resources:
  uv run linkml-validate -s {{source_schema_path}} -C Resource resources/*.yaml

# Validate every NAM file in namo_records/, the record and its NAMO model
[group('data')]
validate-nams:
  uv run pytest -q tests/test_resources.py -k nam_file_is_valid

# Link the NAMO schema from a local checkout (NAMO_DIR or ../namo), or download the ref in pyproject.toml
[group('model development')]
namo:
  uv run python scripts/link_namo.py

# Generate the NAM records schema docs, with the NAMO classes at the pinned commit, into docs/nam-records/
[group('model development')]
gen-doc-nam-records: namo
  -rm -rf docs/nam-records/*.md
  uv run gen-doc {{gen_doc_args}} -d docs/nam-records {{source_schema_dir}}/nam_records.yaml

# Build the registry browser (resources and NAM records), docs/resources/index.html
[group('data')]
build-table:
  uv run python -m nams_registry.build_table

# Open a GitHub review issue for each resource without one, and record its URL
[group('data')]
create-review-issues *args:
  uv run python -m nams_registry.create_review_issues {{args}}

# Check NAM records' ontology terms against their NAMO enums (looks up and caches new terms; commit cache/)
[group('data')]
validate-terms *files:
  uv run python -m nams_registry.check_records terms {{files}}

# Check each reference resolves and each title given is its own (fetches new ones; commit references_cache/)
[group('data')]
validate-references *files:
  uv run python -m nams_registry.check_records references {{files}}

# Fetch a reference into references_cache/ and show it, e.g. `just fetch-reference doi:10.1038/nm.3201`
[group('data')]
fetch-reference ref:
  uv run linkml-reference-validator lookup {{ref}} --config .linkml-reference-validator.yaml

# Inventory the models in DisMech entries as candidate NAM records, e.g. `just dismech-model-inventory Contact_Dermatitis`
# Read-only: it writes no records. Pass --all for every entry, or --format tsv.
# Or select by what the models model: --mechanism REGEX matches the mechanism
# nodes a model is linked to, --classification REGEX its entry's classification
# values; with either and no entries named, every entry is read.
# DisMech is read from DISMECH_DIR if set, else ../dismech, else GitHub at the
# commit pyproject.toml pins. A checkout is read in place; nothing is cached.
[group('data')]
[positional-arguments]
dismech-model-inventory *args:
  uv run --group research python scripts/fetch_dismech_models.py "$@"

# Check each quote in a NAM record is really in its cited reference (imports DisMech's snippet audit)
[group('research')]
[positional-arguments]
check-snippets *args:
  uv run --group research python -m nams_registry.check_snippets "$@"

# Run a deep-research provider on a paper, e.g. `just deep-research --provider mock "query"`
# [positional-arguments] keeps a quoted multi-word query as one argument; with
# just's plain `{{args}}` expansion the shell resplits it on spaces.
[group('research')]
[positional-arguments]
deep-research *args:
  uv run --group research python -m nams_registry.deep_research "$@"

# Search an ontology for a term, e.g. `just search-term sqlite:obo:cl "goblet cell"`
[group('data')]
search-term adapter query:
  uv run runoak -i {{adapter}} search "{{query}}"

# Show a term, e.g. `just term-info sqlite:obo:uberon UBERON:0002048`
[group('data')]
term-info adapter curie:
  uv run runoak -i {{adapter}} info {{curie}}

# Print the prompt `just nam-mining-registry` would send for one paper, and stop. Read it before paying for a run.
[group('research')]
nam-mining-registry-prompt slug:
  uv run --group research python scripts/nam_mining_registry_vars.py {{slug}} --format prompt

# Goes through `just deep-research`'s wrapper, so DisMech's provider policy applies.
# The spec is templates/nam_mining_registry/<slug>.yaml; the nam-mining-registry
# skill says how to write one. Writes research/<stem>-deep-research-<provider>.md
# and its _artifacts/, with every reference checked against references_cache/.
# Extra arguments go to the client, e.g. `--param max_iterations=8`.
#
# Refuses to run while the template, the spec or the vars script has uncommitted
# changes, so the report's frontmatter (template path and every variable) can be
# traced to a revision. Refuses to overwrite a report; change the spec's stem.
#
# Mine one paper for registry records, e.g. `just nam-mining-registry openscientist ringers_2026_3d_cell_painting`
[group('research')]
nam-mining-registry provider slug *args="": (_templated-research "NAM mining (registry)" "templates/nam_mining_registry.md" "templates/nam_mining_registry" "scripts/nam_mining_registry_vars.py" provider slug args)

# Print the prompt `just nam-method-survey` would send for one method, and stop. Read it before paying for a run.
[group('research')]
nam-method-survey-prompt slug:
  uv run --group research python scripts/nam_method_survey_vars.py {{slug}} --format prompt

# A broad overview of one method across its literature: variants, how it changed
# over time, who develops it, what it is used for, and which papers are worth
# mining one at a time with `just nam-mining-registry`. The spec is
# templates/nam_method_surveys/<slug>.yaml. Same wrapper, same refusals and same
# output location as `just nam-mining-registry`.
#
# Survey one method's literature, e.g. `just nam-method-survey openscientist cell_painting`
[group('research')]
nam-method-survey provider slug *args="": (_templated-research "NAM method survey" "templates/nam_method_survey.md" "templates/nam_method_surveys" "scripts/nam_method_survey_vars.py" provider slug args)

# Print the prompt `just model-kind-survey` would send, and stop. Read it before paying for a run.
[group('research')]
model-kind-survey-prompt slug: namo
  uv run --group research python scripts/model_kind_survey_vars.py {{slug}} --format prompt

# For each kind of model under one NAMO class: the primary sources that define
# it in a quotable sentence, its founding paper, its boundaries with
# neighbouring kinds, and the kinds NAMO lacks. The spec is
# templates/model_kind_surveys/<slug>.yaml; the kinds themselves are generated
# from the pinned NAMO. Same wrapper, same refusals and same output location as
# `just nam-mining-registry`.
#
# Survey the definitions of NAMO's model kinds, e.g. `just model-kind-survey openscientist in_silico_models`
[group('research')]
model-kind-survey provider slug *args="": namo (_templated-research "Model-kind survey" "templates/model_kind_survey.md" "templates/model_kind_surveys" "scripts/model_kind_survey_vars.py" provider slug args)

# The run shared by the templated research recipes above. `script` must accept
# `<slug> --format stem` and `<slug> --format null`, which it does by calling
# nams_registry.templated_research.run.
[private]
_templated-research label template specdir script provider slug args:
  #!/usr/bin/env bash
  set -euo pipefail
  template={{template}}
  spec={{specdir}}/{{slug}}.yaml
  dirty=$(git status --porcelain -- "$template" "$spec" {{script}} \
    src/nams_registry/templated_research.py)
  if [ -n "$dirty" ]; then
    echo "Commit these before a run, so the report can be traced to them:" >&2
    echo "$dirty" >&2
    exit 1
  fi
  stem=$(uv run python {{script}} {{slug}} --format stem)
  output="research/$stem-deep-research-{{provider}}.md"
  if [ -e "$output" ] || [ -e "research/$stem-deep-research-{{provider}}_artifacts" ]; then
    echo "$output already exists. Reports are never overwritten; give the spec a new stem." >&2
    exit 1
  fi
  # The values are multi-line, so they pass through a NUL-separated file:
  # command substitution would drop the separators.
  vars_file=$(mktemp)
  trap 'rm -f "$vars_file"' EXIT
  uv run python {{script}} {{slug}} --format null > "$vars_file"
  var_args=()
  while IFS= read -r -d '' record; do
    var_args+=(--var "$record")
  done < "$vars_file"
  echo "{{label}} {{slug}} ({{provider}}) -> $output"
  uv run --group research python -m nams_registry.deep_research \
    --template "$template" \
    "${var_args[@]}" \
    --provider {{provider}} \
    --output "$output" \
    --validate-references --validation-cache-dir references_cache \
    {{args}}

# The PDF is not committed: data/oecd_tg/MANIFEST.yaml pins the bytes each
# committed index was built from, so add or update its entry there too.
#
# Index the paragraphs of an OECD Test Guideline PDF, e.g. `just extract-oecd-tg 442D TG_442D.pdf`
[group('oecd test guidelines')]
extract-oecd-tg guideline pdf:
  uv run python scripts/extract_oecd_tg.py "{{pdf}}" --guideline "{{guideline}}" --out "data/oecd_tg/tg{{lowercase(guideline)}}-paragraphs.json"

# A quote that is really in its paragraph can still be cited for something it
# does not say, and that needs a reader. Defaults to the TG 442D index; without
# --records it only counts the paragraphs.
#
# Check extracted facts against the paragraphs they cite, e.g. `just check-tg-extraction --records data/oecd_tg/tg442d-methods.json`
[group('oecd test guidelines')]
[positional-arguments]
check-tg-extraction *args:
  uv run python scripts/check_tg_extraction.py "$@"

# Offline, from the committed indexes; commit what it writes.
#
# Render the guideline indexes into references_cache/OECDTG_*.md, so quotes can be checked against them
[group('oecd test guidelines')]
[positional-arguments]
oecd-tg-rebuild *args:
  uv run python scripts/render_oecd_tg.py "$@"

# List the OECD Test Guidelines that can be quoted
[group('oecd test guidelines')]
oecd-tg-list:
  uv run python scripts/render_oecd_tg.py --list
