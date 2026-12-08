#!/usr/bin/env python3
"""Fetch every test method in CAMERA through its public GraphQL API.

CAMERA, the Collection of Alternative Methods for Regulatory Application
(https://camera.od.nih.gov/explore), is a single-page app. Its data comes
from one GraphQL endpoint, https://camera.od.nih.gov/api/graphql, which needs
no key or login. Schema introspection is switched off there, so the queries
below are the ones the site's own script sends, with the same field names.
If CAMERA renames a field, the query fails with a GraphQL error naming it.

Three queries are used:

- ``getTestMethodSearchData`` lists the test methods, paged. Each row has the
  method's ``camid``, names, type, predicted endpoint, measured effects, organ,
  related key events, cell line and species, validating and approving
  organisations, guidance, and linked AOP-Wiki AOPs and Key Events.
- ``getTestMethodByCamid`` returns one method's full record: the list fields
  plus its performance values, supporting documents, associated test methods
  (the parts of a defined approach) and image captions.
- ``getAllReferenceChemicalsByCamid`` returns one method's reference
  chemicals, with each chemical's DTXSID and CASRN.

``getTestMethodFilters`` gives the Explore page's filter facets and counts.

Writes, into the output directory:

- ``filters.json``: the facets as the API returns them.
- ``test_methods_list.json``: the list rows.
- ``methods/<camid>.json``: one full record per method.
- ``reference_chemicals/<camid>.json``: one method's reference chemicals
  (about 12,600 rows and 14 MB in all; ``--no-chemicals`` skips them).
- ``manifest.json``: the fetch time, the counts, and any query that failed.

Image files are not fetched: the API serves them through short-lived signed
links, so only each image's file name and caption are kept.

The output directory always holds one fetch and nothing else. A run writes
into a ``.partial`` folder inside it and, once every query has been tried,
replaces the files listed above with the new ones, so no file from an earlier
fetch is left beside a newer manifest: a method CAMERA has delisted, or one
whose query failed this time, has no file afterwards. With ``--no-chemicals``
that includes the reference chemicals of an earlier fetch. If the filters or
the list cannot be fetched, the run stops and the earlier fetch is left as it
was.

A query that fails (after retries, for a timeout, a dropped connection, a
server error or an answer that is not JSON) is recorded in the manifest's
``failed_queries`` and the run exits 1. scripts/write_camera.py refuses to
write from a fetch that is missing any method.

Requests are made one at a time with a pause between them. A full run is
about 140 requests (the 2026-12-07 fetch: 67 methods), under two minutes at
the default pause.

    uv run python scripts/fetch_camera.py
    uv run python scripts/fetch_camera.py --output tmp/camera --pause 1.0
    uv run python scripts/fetch_camera.py --no-chemicals
"""

import argparse
import datetime
import http.client
import json
import shutil
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

SITE = "https://camera.od.nih.gov/explore"
API = "https://camera.od.nih.gov/api/graphql"
USER_AGENT = "nams-registry (https://github.com/monarch-initiative/nams-registry)"

AOP_WIKI_ENTRY = "aopWikiEntry { id entryType aopWikiId aopWikiTitle }"

GUIDANCE = """guidanceGuideline {
  id organization organizationCenter guidanceGuidelineIdentifier
  guidanceGuidelineName guidanceGuidelineDate guidanceGuidelineLink
  guidanceGuidelineText organizationContactInfo disclaimerText
  createdDate modifiedDate
}"""

PERFORMANCE = """testMethodPerformance {
  id labId validationSubtype referenceSpeciesCommon referenceSpeciesLatin
  referenceSpeciesNcbi classificationScheme referenceLevel
  referenceLevelModThreshold performanceMetric performanceValue
  performanceUnit numberChemicals numberReplicates labNominal labNumber
  dose doseUnit doseStandard locationInDatasource notes
  modifiedDate createdDate
}"""

# Fields shared by a list row and a full record.
METHOD_FIELDS = """id camid testMethodFullname testMethodShortname
  applicabilityDomain predictedEndpoint measuredEffect organ relatedKeyEvents
  testMethodType testMethodTypeDetails cellLineName cellSpeciesCommonName
  cellSpeciesLatinName cellNcbiTaxid transfectSpeciesCommonName
  transfectSpeciesLatinName transfectNcbiTaxid testMethodOverview
  validationOrgName validationOrgLink approvingOrgName approvingOrgLink
  createdDate modifiedDate"""

LIST_QUERY = f"""query GetTestMethodSearchData($page: Int!, $size: Int!) {{
  getTestMethodSearchData(page: $page, size: $size) {{
    edges {{ node {{
      {METHOD_FIELDS}
      aopWikiHyperlink chemicalHitCount
      {GUIDANCE}
      {AOP_WIKI_ENTRY}
    }} }}
    pageInfo {{ totalElements totalPages pageNumber pageSize hasNext }}
    totalCount
  }}
}}"""

METHOD_QUERY = f"""query GetTestMethodByCamid($camid: String!) {{
  getTestMethodByCamid(camid: $camid) {{
    {METHOD_FIELDS}
    associatedTestMethods oecdTestGuidelineNumber relatedAop
    associatedTestMethodData {{ id name }}
    {PERFORMANCE}
    {GUIDANCE}
    supportingDocument {{
      id title documentType author year doi url createdDate modifiedDate
    }}
    methodImage {{ id fileName mimeType caption createdAt }}
    {AOP_WIKI_ENTRY}
  }}
}}"""

CHEMICALS_QUERY = """query getAllReferenceChemicalsByCamid($camid: ID!) {
  getAllReferenceChemicalsByCamid(camid: $camid) {
    id chemicalName dtxsid compoundPurity labId experimentId physicalState
    transferability betweenLabReproducibility withinLabReproducibility
    predictiveCapacity referenceChemicalPositiveNegative
    referenceSpeciesCommon referenceSpeciesLatin referenceSpeciesNcbi
    referenceChemicalCall referenceTest locationInDatasource
    ghsHazardClassificationName ghsHazardClassificationLevel
    epaCategoryName epaCategoryLevel modifiedDate createdDate
    chemical { id dtxsid chemicalName casrn preferredName }
  }
}"""

FILTERS_QUERY = """query GetTestMethodFilters {
  getTestMethodFilters {
    testMethodType { name count }
    predictedEndpoint { name count }
    regulatoryBodies { name count }
    adverseOutcomePathway { name count }
    relatedKeyEvents { name count }
    measuredEffect { name count }
  }
}"""


# What a fetch writes into the output directory, and replaces there.
OUTPUT_NAMES = (
    "filters.json",
    "test_methods_list.json",
    "methods",
    "reference_chemicals",
    "manifest.json",
)


class FetchError(Exception):
    """A query got no usable answer."""


class GraphQLError(FetchError):
    """The API answered, but with errors instead of data."""


def graphql(query, variables=None, retries=3, pause=1.0):
    """POST a query to the API and return its ``data``."""
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    request = urllib.request.Request(
        API,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
    )
    problem = None
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                answer = json.load(response)
        except urllib.error.HTTPError as error:
            # Retry only what may pass on a later attempt: rate limiting (429)
            # and server errors (5xx).
            if error.code != 429 and error.code < 500:
                raise FetchError(f"HTTP {error.code} {error.reason}") from error
            problem = error
        except (OSError, http.client.HTTPException, ValueError) as error:
            # A timeout or refused or dropped connection (OSError, which
            # URLError is), a response cut short (HTTPException), or a body
            # that is not JSON, such as an HTML error page (ValueError).
            problem = error
        else:
            if not isinstance(answer, dict):
                raise FetchError("the answer is not a JSON object")
            if answer.get("errors"):
                raise GraphQLError(json.dumps(answer["errors"])[:600])
            if not isinstance(answer.get("data"), dict):
                raise FetchError("the answer has no data")
            return answer["data"]
        if attempt < retries:
            time.sleep(pause * 2**attempt)
    raise FetchError(f"{type(problem).__name__}: {problem}") from problem


def fetch_list(pause, size=50):
    """Return every list row and the count the API reports."""
    rows, page = [], 0
    while True:
        data = graphql(LIST_QUERY, {"page": page, "size": size}, pause=pause)
        data = data["getTestMethodSearchData"]
        rows.extend(edge["node"] for edge in data["edges"])
        if not data["pageInfo"]["hasNext"]:
            return rows, data["totalCount"]
        page += 1
        time.sleep(pause)


def write_json(path, value):
    path.write_text(json.dumps(value, indent=1, ensure_ascii=False))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("tmp/camera"),
        help="Directory to write into (default: tmp/camera, which git ignores)",
    )
    parser.add_argument(
        "--pause",
        type=float,
        default=0.5,
        help="Seconds to wait between requests (default: 0.5)",
    )
    parser.add_argument(
        "--no-chemicals",
        action="store_true",
        help="Skip each method's reference chemicals (and remove an earlier fetch's)",
    )
    args = parser.parse_args(argv)

    started = datetime.datetime.now(datetime.timezone.utc)
    per_method = [("methods", METHOD_QUERY, "getTestMethodByCamid")]
    if not args.no_chemicals:
        per_method.append(
            (
                "reference_chemicals",
                CHEMICALS_QUERY,
                "getAllReferenceChemicalsByCamid",
            )
        )
    # Everything is written into a folder of its own and moved into place at
    # the end, so the output directory never mixes two fetches.
    stage = args.output / ".partial"
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)
    for folder, _, _ in per_method:
        (stage / folder).mkdir()

    try:
        filters = graphql(FILTERS_QUERY, pause=args.pause)["getTestMethodFilters"]
        time.sleep(args.pause)
        rows, count = fetch_list(args.pause)
    except (FetchError, KeyError, TypeError) as error:
        shutil.rmtree(stage)
        print(
            f"error: could not fetch the filters and the list ({error!r}); "
            f"{args.output} is left as it was",
            file=sys.stderr,
        )
        return 1
    write_json(stage / "filters.json", filters)
    if len(rows) != count:
        print(
            f"warning: the list reports {count} methods but {len(rows)} rows were returned",
            file=sys.stderr,
        )
    rows.sort(key=lambda row: int(row["camid"]))
    write_json(stage / "test_methods_list.json", rows)
    print(f"{len(rows)} test methods listed", file=sys.stderr)

    failed = []
    fetched = {folder: 0 for folder, _, _ in per_method}
    chemical_rows = 0
    for n, row in enumerate(rows, 1):
        camid = row["camid"]
        for folder, query, field in per_method:
            time.sleep(args.pause)
            try:
                value = graphql(query, {"camid": camid}, pause=args.pause)[field]
                if value is None:
                    raise FetchError("the answer is empty")
            except (FetchError, KeyError) as error:
                failed.append({"camid": camid, "query": field, "error": str(error)})
                continue
            write_json(stage / folder / f"{camid}.json", value)
            fetched[folder] += 1
            if folder == "reference_chemicals":
                chemical_rows += len(value)
        print(f"methods: {n}/{len(rows)}", file=sys.stderr, end="\r")
    print(file=sys.stderr)

    types = {}
    for row in rows:
        types[row["testMethodType"]] = types.get(row["testMethodType"], 0) + 1
    manifest = {
        "source": SITE,
        "api": API,
        "fetched_at": started.isoformat(timespec="seconds"),
        "methods_reported": count,
        "methods_listed": len(rows),
        "methods_by_type": dict(sorted(types.items())),
        "records_fetched": fetched,
        "reference_chemical_rows": None if args.no_chemicals else chemical_rows,
        "latest_modified_date": max(
            (row["modifiedDate"] for row in rows if row.get("modifiedDate")),
            default=None,
        ),
        "failed_queries": failed,
    }
    write_json(stage / "manifest.json", manifest)

    for name in OUTPUT_NAMES:
        old, new = args.output / name, stage / name
        if old.is_dir():
            shutil.rmtree(old)
        elif old.exists():
            old.unlink()
        if new.exists():
            new.rename(old)
    stage.rmdir()
    print(json.dumps(manifest, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
