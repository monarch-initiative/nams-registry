#!/usr/bin/env python3
"""Write a NAM record for each NAM in the NAMs.network catalogue.

Reads the public catalogue that scripts/fetch_namsnetwork.py writes
(``nams.json``) and writes one NAMRecord (see
src/nams_registry/schema/nam_records.yaml) per NAM into namo_records/. Each record
holds only what the public catalogue gives, on its namsnetwork source
record, which sets source_holds_more_details, because a NAM's full record on
NAMs.network needs a logged-in account.

NAMs.network lists some NAMs more than once, once per endpoint; records whose
names match, ignoring case, spaces and punctuation, are merged into one
record. The script owns only the records it writes: a record in namo_records/ that
holds anything more (a description, species, another source, ...) has been
curated, and is left alone, and no record is written for its NAMs.network
pages. The script's own records are rewritten on each run, and those of NAMs
no longer listed, or now named by a curated record, are removed.

The model's NAMO class comes from the first of these that gives one:

1. NAMO_CLASS, a reviewed table by NAMs.network id. NAMs.network files cell
   cultures, cell-free tests and excised tissue alike under "in vitro", so
   for most methods the method type does not give the class. Each entry was
   chosen from the NAM's name, method type, cell lines and test guideline,
   without opening its NAMs.network page. Where CAMERA describes the same
   method, the class is the one write_camera.py gives it.
2. CLASS_PATTERNS, words in the name that make the class clear, by method
   type, e.g. "co-culture" in an in vitro NAM's name.
3. InSilicoModel for any other in silico NAM.

Otherwise the model has no type, and the run lists it. NOT_ONE_MODEL lists the
in silico NAMs that are not a single model, so rule 3 does not take them.

    uv run python scripts/fetch_namsnetwork.py
    uv run python scripts/write_namsnetwork.py
    uv run python scripts/write_namsnetwork.py --catalogue tmp/namsnetwork/nams.json --accessed-on 2026-11-09
"""

import argparse
import datetime
import json
import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RESOURCE = "namsnetwork"
PAGE = "https://nams.network/details/{}"
MAX_ID_LENGTH = 60

# Name patterns that make the NAMO class clear, by method type, checked in
# order: the first match wins.
CLASS_PATTERNS = {
    "in vitro": [
        ("Organoid", r"organoid|bronchosphere|alveolosphere|tracheosphere"),
        ("OrganOnChip", r"on[- ]a[- ]chip|organ[- ]on|lung[- ]on|\bchip\b"),
        (
            "CoCulture",
            r"co-?culture|bi-culture|tri-culture|triple|tetra-culture|quadruple",
        ),
        ("ThreeDCellCulture", r"\b3d\b|spheroid|reconstructed human"),
        # "Air-liquid interface" alone is not enough: some of those names are of
        # an exposure device, with no cells given. NAMO's own class for these
        # cultures is neither 2D nor 3D (namo#159); a co-culture stays CoCulture.
        ("AirLiquidInterfaceCulture", r"air[- ]liquid interface.*mono-?culture"),
        ("TwoDCellCulture", r"mono-?culture"),
    ],
    # NAMs.network files organoids grown from tissue under ex vivo.
    "ex vivo": [
        ("Organoid", r"^organoid"),
        ("PrecisionCutTissueSlice", r"precision[- ]cut .*slice"),
    ],
    "in silico": [
        ("QSARModel", r"q?sar\b|qspr|structural alert|toxtree|derek"),
        ("PBPKModel", r"\bpb[p]?k\b"),
        ("MLModel", r"machine learning|deep learning|neural network|random forest"),
    ],
}

# The NAMO class of NAMs whose method type and name pattern do not give it, by
# NAMs.network id. A record merged from several ids is listed by its first.
NAMO_CLASS = {
    # No cells, and no closer class.
    "334": "CellFreeSystem",  # Corroxites® (in vitro membrane barrier test method)
    "365": "CellFreeSystem",  # Endotoxin contamination testing I
    "366": "CellFreeSystem",  # Endotoxin contamination testing II
    "68": "CellFreeSystem",  # Fluorescence Quenching of Food Proteins by NPs
    "419": "CellFreeSystem",  # Interaction between nanoparticles and food proteins (albumin, casein, ...
    "228": "CellFreeSystem",  # Lung surfactant changes by constrained drop surfactometry
    "326": "CellFreeSystem",  # Ocular Irritection
    # A defined protein: receptor or carrier binding, or enzyme activity.
    "413": "BiochemicalAssay",  # The Freyberger-Wilson (FW) In Vitro Estrogen Receptor (ER) Binding ...
    "189": "BiochemicalAssay",  # Thyroid hormone disruption: Deiodinase 1 activity based on ...
    "404": "BiochemicalAssay",  # Thyroid hormone disruption: Inhibition of thyroid hormone sulfation ...
    "412": "BiochemicalAssay",  # Thyroid hormone disruption: Thyroperoxidase (TPO) inhibition assay ...
    "351": "BiochemicalAssay",  # Thyroid hormone disruption: Thyroxine-binding prealbumin (TTR) / ...
    "402": "BiochemicalAssay",  # Thyroid hormone disruption: Thyroxine-binding prealbumin (TTR) binding ...
    "277": "BiochemicalAssay",  # Thyroid hormone disruption: Tyrosine iodination measured using liquid ...
    # Digestion, dissolution or stability in simulated body fluids.
    "426": "SimulatedFluidSystem",  # Dynamic Nanoparticle Digestion Simulator (DNDS)
    "80": "SimulatedFluidSystem",  # In vitro simulated gastrointestinal digestion system in either a ...
    "420": "SimulatedFluidSystem",  # In vitro simulated human digestive system I
    "421": "SimulatedFluidSystem",  # In vitro simulated human digestive system II
    "79": "SimulatedFluidSystem",  # In vitro simulated human digestive system III
    "422": "SimulatedFluidSystem",  # In vitro simulated human digestive system IV
    "423": "SimulatedFluidSystem",  # In vitro simulated human digestive system V
    "429": "SimulatedFluidSystem",  # Nanomaterial pre-treatment in vitro with simulant fluids to mimic oral ...
    "407": "SimulatedFluidSystem",  # Stability in lysosomal fluid
    "424": "SimulatedFluidSystem",  # The in vitro dynamic gastrointestinal simulator (simgi®)
    "425": "SimulatedFluidSystem",  # The integrated methodology for dissolution of NPs along the ...
    "382": "SimulatedFluidSystem",  # Use and application of acellular in vitro tests and methodologies to ...
    # A property of the substance itself.
    "344": "PhysicochemicalAssay",  # Reactive Oxygen Species Assay for Photoreactivity
    "250": "PhysicochemicalAssay",  # Ultraviolet (UV)-induced nicotine adenine dinucleotide hydrogen (NADH) ...
    "406": "PhysicochemicalAssay",  # Water Solubility
    # Excised tissue or a whole excised organ.
    "112": "ExplantSystem",  # Bovine Corneal Opacity and Permeability (BCOP OP-KIT) test method
    "115": "ExplantSystem",  # Isolated Chicken Eye (ICE) test
    "328": "ExplantSystem",  # Isolated Rabbit Eye (IRE) model
    "335": "ExplantSystem",  # Rat Skin Transcutaneous Electrical Resistance (TER)
    "391": "ExplantSystem",  # Skin Absorption: In Vitro Method
    # Named as 2D; a method CAMERA describes as a cell line in conventional
    # culture; or cells on a flat recording surface (patch clamp by hand,
    # microelectrode arrays).
    "363": "TwoDCellCulture",  # 2D epithelial tissue in-vitro model of in situ detection of ENM ...
    "113": "TwoDCellCulture",  # Genomic Allergen Rapid Detection for assessment of skin sensitisers ...
    "418": "TwoDCellCulture",  # H295R Steroidogenesis Assay
    "510": "TwoDCellCulture",  # Human Cell Line Activation (h-CLAT) Test
    "349": "TwoDCellCulture",  # Human Estrogen Receptor-α Transactivation Assay (ERα-HeLa-9903 cell ...
    "143": "TwoDCellCulture",  # Interleukin-8 Reporter Gene Assay (IL-8 Luc assay)
    "288": "TwoDCellCulture",  # KeratinoSens™ test method
    "286": "TwoDCellCulture",  # LuSens™ test method
    "499": "TwoDCellCulture",  # Manual patch-clamp: cardiac ion channels
    "46": "TwoDCellCulture",  # Micro Electrode Array: human induced pluripotent stem cell ...
    "51": "TwoDCellCulture",  # Micro Electrode Array: human induced pluripotent stem cell neuronal ...
    "318": "TwoDCellCulture",  # Short Time Exposure In Vitro Test Method for Identifying i) Chemicals ...
    "284": "TwoDCellCulture",  # U937 cell line activation (U-SENS™) Test
    # Reconstructed human airway epithelium at the air-liquid interface.
    "292": "AirLiquidInterfaceCulture",  # Air Liquid Interface: MucilAir™ Reconstituted primary human airway ...
    # Reconstructed human epidermis or cornea-like epithelium. Also grown at the
    # air-liquid interface; 3D until namo#159 settles whether they are typed so.
    "333": "ThreeDCellCulture",  # epiCS (previously named EST-1000) Skin Corrosion Test
    "336": "ThreeDCellCulture",  # epiCS (previously named EST-1000) Skin Irritation Test
    "302": "ThreeDCellCulture",  # EpiDERM TM Skin Irritation Test (SIT)
    "331": "ThreeDCellCulture",  # EpiDermTM Skin Corrosion Test
    "279": "ThreeDCellCulture",  # EpiOcular™ Eye Irritation Test
    "301": "ThreeDCellCulture",  # EpiSkinTM Skin Corrosion Test
    "337": "ThreeDCellCulture",  # EpiSkinTM Skin Irritation Test
    "275": "ThreeDCellCulture",  # LabCyte CORNEA-MODEL 24 Eye Irritation Test
    "332": "ThreeDCellCulture",  # LabCyte EPI-MODEL24 Skin Corrosion Test
    "338": "ThreeDCellCulture",  # LabCyte EPI-MODEL24 Skin Irritation Test
    "299": "ThreeDCellCulture",  # SkinEthicTM Human Corneal Epithelium model
    "298": "ThreeDCellCulture",  # SkinEthic™ Human Corneal Epithelium Eye Irritation Test
    "255": "ThreeDCellCulture",  # The Vitrigel-Eye Irritancy Test (Vitrigel EIT)
    # More than one cell type together. EpiAlveolar is typed as its bi-culture
    # entry is.
    "266": "CoCulture",  # Air Liquid Interface: EpiAlveolar cytotoxicity model (Mattek™)
    "155": "CoCulture",  # Bioprinting lung human (Print lung A549/EA.hy 926-human)
    "159": "CoCulture",  # Bioprinting lung human (Print lung A549/EA.hy 926/MRC-5-human)
    "160": "CoCulture",  # Bioprinting lung human (Print ...
    "401": "CoCulture",  # Thyroid hormone disruption: In vitro human adipose stromal cell—human ...
    # A microvessel in a microfluidic device.
    "373": "TissueOnChip",  # Endothelialized microfluidic device to probe nanoparticle translocation ...
    # Cells, with no culture format given. NAMO places whole blood and blood
    # cells here, not with explants.
    "387": "CellularSystem",  # 3T3 Neutral Red Uptake cytotoxicity assay to estimate starting doses ...
    "167": "CellularSystem",  # An in vitro alveolar macrophage assay for predicting the short‑term ...
    "296": "CellularSystem",  # Atherosclerosis in vitro model caused by serum amyloid A response in ...
    "19": "CellularSystem",  # Automated patch-clamp: cardiac ion channels
    "20": "CellularSystem",  # Automated patch-clamp: seizure ion channels
    "442": "CellularSystem",  # Bacterial Reverse Mutation Test
    "25": "CellularSystem",  # Biomarkers of lung fibrosis in human lung fibroblasts
    "73": "CellularSystem",  # Blood-Brain Barrier: static or flow microfluidic model: bEnd.3 cells
    "95": "CellularSystem",  # CD59 gene loci mutation assay in vitro
    "131": "CellularSystem",  # Cell Transformation Assay in vitro on Syrian hamster embryonic (SHE) ...
    "389": "CellularSystem",  # Cell Transformation Assay in vitro on the Bhas 42 cells
    "390": "CellularSystem",  # Cell Transformation Assay in vitro using Syrian hamster embryonic (SHE) ...
    "427": "CellularSystem",  # Colony Forming Unit-Granulocyte Macrophage (CFU-GM) assay
    "380": "CellularSystem",  # Complement activation in human whole blood
    "378": "CellularSystem",  # Complement activation in pig whole blood
    "127": "CellularSystem",  # Cytochrome P450 (CYP) enzyme induction in vitro on human HepaRG™ cells
    "308": "CellularSystem",  # Cytosensor Microphysiometer
    "165": "CellularSystem",  # Embryonic Stem Cell Test (EST) - an In Vitro Test for Embryotoxicity
    "428": "CellularSystem",  # Endocytosis and phagocytosis assay I
    "431": "CellularSystem",  # Endocytosis and phagocytosis assay II
    "309": "CellularSystem",  # Estrogen Receptor Transactivation Assay (ERalpha-CALUX)
    "439": "CellularSystem",  # FE1 MutaTM Mouse Lung Epithelial Cell Line gene mutation assay
    "55": "CellularSystem",  # Fibroblast proliferation and expression of pro-fibrotic biomarkers
    "285": "CellularSystem",  # Fluorescein leakage (FL) assay
    "274": "CellularSystem",  # GC-1 cells stably transfected with low expression piR-mmu-32362259 ...
    "27": "CellularSystem",  # Hemolysis test in vitro I
    "204": "CellularSystem",  # Hemolysis test in vitro II
    "98": "CellularSystem",  # High content imaging of DNA double strain breaks DSBs (phosphorylated ...
    "281": "CellularSystem",  # Immortalized human trophoblast cell line (HTR-8/SVneo)
    "117": "CellularSystem",  # In vitro 3T3 NRU phototoxicity test
    "444": "CellularSystem",  # In Vitro Mammalian Cell Gene Mutation Tests using the Hprt and xprt ...
    "435": "CellularSystem",  # In vitro mammalian cell micronucleus test
    "141": "CellularSystem",  # In Vitro Mammalian Chromosomal Aberration Test
    "93": "CellularSystem",  # In vitro MTS assay for measuring the cytotoxic effect of nanoparticles
    "4": "CellularSystem",  # In vitro ROS generation in RAW 264.7 macrophage cells
    "188": "CellularSystem",  # Increased production of TGF-1b by bronchial epithelial cells in vitro
    "369": "CellularSystem",  # Intestinal Transport: Follicle-associated epithelial model mimicking ...
    "85": "CellularSystem",  # Label-free cell impedance technology for toxicity assessment ...
    "83": "CellularSystem",  # Lymphocyte stimulation indices and cytokine profiling: peripheral blood ...
    "358": "CellularSystem",  # Macrophage differentiation from THP-1 cells
    "396": "CellularSystem",  # Micromass Test - an In Vitro Test for Embryotoxicity
    "311": "CellularSystem",  # Mono and multi-cellular models of the gastrointestinal system
    "137": "CellularSystem",  # Mouse lymphoma assay (MLA)
    "48": "CellularSystem",  # nanOxiMet “Cellular DCF-DA assay v1.0”
    "348": "CellularSystem",  # nanOxiMet “Cellular viability – WST-1 assay in NR8383 macrophages v1.0”
    "42": "CellularSystem",  # nanOxiMet “Cellular viability – WST-1 assay Protocol for adherent cells ...
    "393": "CellularSystem",  # Neuronal-like cells derived from human umibilical cord lining membranes ...
    "123": "CellularSystem",  # Neutral Red Release (NRR) test
    "26": "CellularSystem",  # NLRP3 inflammasome and pro-fibrotic markers induction in bronchial ...
    "31": "CellularSystem",  # Platelet aggregation using single cell counts
    "327": "CellularSystem",  # Red Blood Cell (RBC) test
    "120": "CellularSystem",  # Stably Transfected Human Androgen Receptor Transcriptional Activation ...
    "174": "CellularSystem",  # Stably Transfected Human Androgen Receptor Transcriptional Activation ...
    "414": "CellularSystem",  # Stably Transfected Human Androgen Receptor Transcriptional Activation ...
    "52": "CellularSystem",  # Stimulation of fibroblasts in vitro
    "75": "CellularSystem",  # Synthetic microvascular networks (SMNs): immortalized RBE4 cells
    "350": "CellularSystem",  # Thyroid hormone disruption: Activation of the sodium iodide symporter ...
    "411": "CellularSystem",  # Thyroid hormone disruption: Human thyroid hormone receptor alpha (TRα) ...
    "353": "CellularSystem",  # Thyroid hormone disruption: Human thyroid hormone receptor beta (TRβ) ...
    "183": "CellularSystem",  # Thyroid hormone disruption: Inhibition of monocarboxylate transporter 8 ...
    "352": "CellularSystem",  # Thyroid hormone disruption: Measurement of proliferation of rat ...
    "408": "CellularSystem",  # Thyroid hormone disruption: PATHHUNTER® BETA-ARRESTIN ...
    "354": "CellularSystem",  # Thyroid hormone disruption: Thyrotropin-stimulating hormone (TSH) ...
    "443": "CellularSystem",  # TK6 test using the thymidine kinase (TK) locus
    "199": "CellularSystem",  # Toll-like receptors (TLRs) activation by ENMs on monocytes
    "97": "CellularSystem",  # ToxTracker assay
    "45": "CellularSystem",  # V.I.G.O “Flow cytometric Annexin V/Propidium Iodide measurement in A549 ...
    "356": "CellularSystem",  # V.I.G.O. "MTS assay in THP-1 cells v1.1"
    "433": "CellularSystem",  # V.I.G.O. “Alkaline single cell gel electrophoresis in A549 cells v1.0”
    "92": "CellularSystem",  # V.I.G.O. “Alkaline single cell gel electrophoresis in THP-1 cells v1.0
    "50": "CellularSystem",  # V.I.G.O. “Detection of reactive oxygen species in A549 cells v1.1”
    "357": "CellularSystem",  # V.I.G.O. “Detection of reactive oxygen species in THP-1 cells v1.0”
    "355": "CellularSystem",  # V.I.G.O. “MTS assay in A549 cells v1.1”
    "317": "CellularSystem",  # VenaFluxTM Platform (Cellix Ltd): studying endothelial cells under ...
    "16": "CellularSystem",  # Whole human blood model for testing the dysregulation of fibrinolysis
    # Computational, though NAMs.network files it under in vitro.
    "312": "InSilicoModel",  # ToxCast estrogen receptor (ER) pathway mathematical model
}

# In silico NAMs that are not one model: a defined approach (ITS), a decision
# support system for read-across, and a framework joining in vivo, in vitro
# and computational methods.
NOT_ONE_MODEL = {"341", "498", "544"}


# Misspellings in the NAMs.network catalogue, corrected in the records:
# whole words in any text, and whole values. Kept here, not in the record
# files, so they survive a rerun. Report new ones to NAMs.network as well.
WORD_CORRECTIONS = {
    "hormons": "hormone",
    "particlen": "particle",
    "relsease": "release",
    "stategy": "strategy",
}
VALUE_CORRECTIONS = {
    # Regulation (EU) 2015/2283 on novel foods, which the catalogue mostly
    # writes correctly; these spellings have no title or link in its records.
    "(EC) 2015/2283": "(EU) 2015/2283",
    "(EU) 2283/2015": "(EU) 2015/2283",
}
WORD_PATTERN = re.compile(r"\b(" + "|".join(WORD_CORRECTIONS) + r")\b")


def clean(text):
    """Collapse whitespace, including non-breaking spaces, and correct known misspellings."""
    if not text:
        return text
    text = WORD_PATTERN.sub(
        lambda m: WORD_CORRECTIONS[m.group(1)], " ".join(text.split())
    )
    return VALUE_CORRECTIONS.get(text, text)


def merge_key(name):
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", name).lower())


def slug(name):
    # Trademark signs, including "TM" written out: EpiDermTM, EpiDerm TM.
    name = re.sub(r"[™®©]|(?<=[a-z])TM\b|\bTM\b", "", name)
    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-z0-9]+", "-", ascii_name.lower()).strip("-")
    if len(text) > MAX_ID_LENGTH:
        text = text[:MAX_ID_LENGTH].rsplit("-", 1)[0]
    return text


def propose_class(method_type, name, ids):
    """The NAMO class of a NAM, by the order in the module's docstring, or None."""
    for nam_id in ids:
        if nam_id in NAMO_CLASS:
            return NAMO_CLASS[nam_id]
    for namo_class, pattern in CLASS_PATTERNS.get(method_type, []):
        if re.search(pattern, name, re.I):
            return namo_class
    if method_type == "in silico" and not NOT_ONE_MODEL.intersection(ids):
        return "InSilicoModel"
    return None


def union(rows, get):
    """The values across rows, in first-seen order, without repeats."""
    seen = {}
    for row in rows:
        for value in get(row):
            value = clean(value)
            if value:
                seen.setdefault(value, None)
    return list(seen)


def single(rows, field):
    values = union(rows, lambda r: [r[field]])
    if len(values) > 1:
        raise ValueError(f"{rows[0]['name']!r}: records disagree on {field}: {values}")
    return values[0] if values else None


# The keys a record this script writes can have. A record with any other key
# has been curated, and the script leaves it alone.
RECORD_KEYS = {"model", "source_resources"}
MODEL_KEYS = {"id", "type", "name"}
SOURCE_KEYS = {
    "resource",
    "source_urls",
    "accessed_on",
    "source_holds_more_details",
    "source_ids",
    "method_type",
    "development_status",
    "endpoints",
    "organs",
    "cell_lines",
    "guidelines",
    "regulations",
    "substances",
    "methods_biomarkers",
    "aops",
    "key_events",
}


def is_generated(record):
    """Whether a record in namo_records/ is one this script writes, not a curated one."""
    sources = record.get("source_resources") or []
    return (
        set(record) <= RECORD_KEYS
        and set(record.get("model") or {}) <= MODEL_KEYS
        and len(sources) == 1
        and sources[0].get("resource") == RESOURCE
        and set(sources[0]) <= SOURCE_KEYS
    )


def read_nams(nams_dir):
    """The records in namo_records/, split into this script's and curated ones, by path."""
    generated, curated = {}, {}
    for path in sorted(nams_dir.glob("*.yaml")):
        record = yaml.safe_load(path.read_text())
        (generated if is_generated(record) else curated)[path] = record
    return generated, curated


def recorded_pages(curated):
    """The NAMs.network pages that curated NAM records name."""
    pages = set()
    for record in curated.values():
        for source in record.get("source_resources", []):
            if source.get("resource") == RESOURCE:
                pages.update(source.get("source_urls", []))
    return pages


def linked_labels(facet, row):
    """The labels of the facet values linked to a catalogue row."""
    return [v["label"] for v in row["linked"].get(facet, []) if v.get("label")]


def build_record(rows, accessed_on):
    rows = sorted(rows, key=lambda r: r["qsar_id"])
    name = clean(rows[0]["name"])
    method_type = single(rows, "nam_type")
    ids = [str(r["qsar_id"]) for r in rows]

    def linked(facet):
        return union(rows, lambda r: linked_labels(facet, r))

    model = {
        "id": None,  # set by the caller once ids are deduplicated
        "type": propose_class(method_type, name, ids),
        "name": name,
    }
    source = {
        "resource": RESOURCE,
        "source_urls": [PAGE.format(r["qsar_id"]) for r in rows],
        "accessed_on": accessed_on,
        "source_holds_more_details": True,
        "source_ids": ids,
        "method_type": method_type,
        "development_status": single(rows, "development_status"),
        "endpoints": union(rows, lambda r: [r["endpoint"]]),
        "organs": union(rows, lambda r: [r["organ"]]),
        "cell_lines": union(rows, lambda r: r["cell_types"]),
        "guidelines": union(rows, lambda r: [r["guideline_strategy"]]),
        "regulations": union(rows, lambda r: r["regulations"]),
        "substances": linked("substance_name"),
        "methods_biomarkers": linked("method_biomarker"),
        "aops": [f"aop:{v}" for v in linked("aop")],
        "key_events": [f"aop.events:{v}" for v in linked("key_event")],
    }
    return {
        "model": {k: v for k, v in model.items() if k == "id" or v is not None},
        "source_resources": [{k: v for k, v in source.items() if v not in (None, [])}],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--catalogue",
        type=Path,
        default=ROOT / "tmp/namsnetwork/nams.json",
        help="nams.json from fetch_namsnetwork.py (default: tmp/namsnetwork/nams.json)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "namo_records",
        help="Directory of NAM records to write into (default: nams)",
    )
    parser.add_argument(
        "--accessed-on",
        help="The date the catalogue was fetched (default: the fetched_at date in manifest.json beside the catalogue)",
    )
    args = parser.parse_args()

    accessed_on = args.accessed_on
    if not accessed_on:
        manifest = json.loads((args.catalogue.parent / "manifest.json").read_text())
        accessed_on = manifest["fetched_at"][:10]
    datetime.date.fromisoformat(accessed_on)

    groups = {}
    for row in json.loads(args.catalogue.read_text()):
        groups.setdefault(merge_key(row["name"]), []).append(row)

    args.output.mkdir(parents=True, exist_ok=True)
    generated, curated = read_nams(args.output)
    recorded = recorded_pages(curated)
    records, skipped = [], 0
    for rows in groups.values():
        record = build_record(rows, accessed_on)
        if recorded.intersection(record["source_resources"][0]["source_urls"]):
            skipped += 1
            continue
        records.append(record)

    # Ids from names; a name that slugs the same as another's, or as a
    # curated record's id, gets its first NAMs.network id appended.
    def first_id(record):
        return record["source_resources"][0]["source_ids"][0]

    records.sort(key=lambda r: int(first_id(r)))
    taken = {path.stem for path in curated}
    for record in records:
        record_id = slug(record["model"]["name"])
        if record_id in taken:
            record_id = f"{record_id}-{first_id(record)}"
        taken.add(record_id)
        record["model"]["id"] = record_id

    written = set()
    for record in records:
        path = args.output / f"{record['model']['id']}.yaml"
        path.write_text(
            yaml.safe_dump(record, sort_keys=False, allow_unicode=True, width=88)
        )
        written.add(path)
    removed = [path for path in generated if path not in written]
    for path in removed:
        path.unlink()

    classes = {}
    for record in records:
        key = record["model"].get(
            "type", f"none ({record['source_resources'][0]['method_type']})"
        )
        classes[key] = classes.get(key, 0) + 1
    print(
        json.dumps(
            {
                "records": len(records),
                "have_curated_record": skipped,
                "removed": len(removed),
                "namo_class": dict(sorted(classes.items(), key=lambda kv: -kv[1])),
                "without_type": [
                    r["model"]["id"] for r in records if "type" not in r["model"]
                ],
            },
            indent=1,
        ),
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
