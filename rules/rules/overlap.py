"""Section 8: overlap detection, pure functions only (no DB/web code
crosses this boundary — Section 7's rule for this package). Two things
live here:

1. `resolve_institution` — Section 8.1 Stage 0, free-text -> candidate
   institutions, for future callers (bulk case import, a CPGRAMS feed)
   that don't have a structured institution_id to hand. Nothing in the
   application calls this yet (Phase 3's case registration already uses
   a structured institution picker) — see docs/limitations.md.
2. `score_pair` — Section 8.3 Stage 2, a deterministic, explainable,
   versioned score for a pair of cases already confirmed to be on the
   same institution (that hard gate is Stage 0/1's job, enforced by the
   caller, not here). Every point of score traces to a named signal in
   `reasons`; there is no single opaque number.

Deliberately NOT implemented here (Section 0 rule 2 — no invented data):
"same complainant" (HMAC blind index) and "same documents" (SHA-256)
signals from Section 8.3's table. Phase 3's case model never captures
complainant identity or document uploads, so there is nothing real to
hash — inventing those fields just to light up a signal would be
exactly the kind of fabrication Section 0 forbids. Both are listed as
deferred in docs/limitations.md, not silently dropped.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from rapidfuzz import fuzz

CONFIG_VERSION = "overlap-v1"

OverlapLevel = str  # "info" | "potential" | "high"

_STOPWORDS = {"the", "of", "and", "a", "an", "for"}
_ABBREVIATIONS = {
    "engg": "engineering",
    "inst": "institute",
    "tech": "technology",
    "univ": "university",
    "coll": "college",
    "govt": "government",
}


def normalize_institution_text(text: str) -> str:
    """Section 8.1 step 2: lowercase, strip punctuation/honorifics,
    NFKC-normalize, expand common abbreviations, drop stop-words.
    Transliteration of Devanagari/Tamil script is explicitly out of
    scope here — no verified, licensed transliteration library is wired
    in yet (Section 15 open item #9's embedding-quality question is
    adjacent but distinct); non-Latin input is matched as-is, not
    guessed at."""
    normalized = unicodedata.normalize("NFKC", text).lower()
    normalized = re.sub(r"[^\w\s]", " ", normalized)
    tokens = [t for t in normalized.split() if t]
    expanded = [_ABBREVIATIONS.get(t, t) for t in tokens]
    filtered = [t for t in expanded if t not in _STOPWORDS]
    return " ".join(filtered)


@dataclass(frozen=True)
class InstitutionCandidate:
    institution_id: str
    name: str
    permanent_id: str | None = None
    state: str | None = None
    district: str | None = None


@dataclass(frozen=True)
class ResolutionMatch:
    institution_id: str
    score: float  # 0..100
    reason: str


@dataclass(frozen=True)
class ResolutionResult:
    status: str  # "matched" | "unresolved"
    match: ResolutionMatch | None
    candidates: list[ResolutionMatch]


_PERMANENT_ID_RE = re.compile(r"^1-\d{6,12}$")


def resolve_institution(
    *,
    permanent_id: str | None,
    free_text_name: str | None,
    state: str | None,
    district: str | None,
    candidates: list[InstitutionCandidate],
    t_link: float = 90.0,
    delta: float = 8.0,
) -> ResolutionResult:
    """Section 8.1: never guess silently. An exact Permanent ID match
    always wins outright. Otherwise score every candidate by normalized
    token-set similarity, blocked by state/district when known (a
    candidate outside the known locality is not scored at all — this is
    what keeps the search bounded, not just more accurate), and
    auto-link only when the top score clears `t_link` AND beats the
    runner-up by at least `delta`. Anything short of that is
    `unresolved`: Section 8.1's "shown in an Unresolved institutions
    queue" is the caller's job, this function only refuses to guess."""
    if permanent_id and _PERMANENT_ID_RE.match(permanent_id):
        for c in candidates:
            if c.permanent_id == permanent_id:
                return ResolutionResult(
                    status="matched",
                    match=ResolutionMatch(c.institution_id, 100.0, "exact_permanent_id"),
                    candidates=[],
                )

    if not free_text_name:
        return ResolutionResult(status="unresolved", match=None, candidates=[])

    query = normalize_institution_text(free_text_name)
    blocked = [
        c
        for c in candidates
        if (not state or not c.state or c.state.lower() == state.lower())
        and (not district or not c.district or c.district.lower() == district.lower())
    ]
    scored = sorted(
        (
            ResolutionMatch(c.institution_id, fuzz.token_set_ratio(query, normalize_institution_text(c.name)), "name_similarity")
            for c in blocked
        ),
        key=lambda m: m.score,
        reverse=True,
    )
    if not scored:
        return ResolutionResult(status="unresolved", match=None, candidates=[])

    top = scored[0]
    runner_up_score = scored[1].score if len(scored) > 1 else 0.0
    if top.score >= t_link and (top.score - runner_up_score) >= delta:
        return ResolutionResult(status="matched", match=top, candidates=scored[:5])
    return ResolutionResult(status="unresolved", match=None, candidates=scored[:5])


# --- Stage 2: pair scoring --------------------------------------------

CATEGORY_FAMILIES: tuple[frozenset[str], ...] = (
    frozenset({"student_faculty_stakeholder_complaint", "ragging", "norm_violation"}),
    frozenset({"cpgrams_grievance", "student_faculty_stakeholder_complaint", "miscellaneous"}),
    frozenset({"court_case", "parliament_question", "rti"}),
)


def _categories_compatible(a: str, b: str) -> bool:
    if a == b:
        return True
    return any(a in family and b in family for family in CATEGORY_FAMILIES)


def is_category_compatible(a: str, b: str) -> bool:
    """Check whether two matter types belong to compatible categories."""
    return _categories_compatible(a, b)


def get_compatible_categories(category: str) -> set[str]:
    """Return set of all categories compatible with the given category (including itself)."""
    res = {category}
    for fam in CATEGORY_FAMILIES:
        if category in fam:
            res.update(fam)
    return res


def get_all_category_names() -> tuple[str, ...]:
    """Return all unique category names that participate in category compatibility families."""
    categories: set[str] = set()
    for fam in CATEGORY_FAMILIES:
        categories.update(fam)
    return tuple(sorted(categories))


def is_valid_matter_category(category: str) -> bool:
    """Return True if category is registered in any known category compatibility family."""
    return any(category in family for family in CATEGORY_FAMILIES)






@dataclass(frozen=True)
class OverlapWeights:
    different_bureau: int = 15
    category_compatible: int = 10
    shared_reference: int = 40
    text_similarity_max: int = 30
    time_proximity_max: int = 15


@dataclass(frozen=True)
class OverlapConfig:
    version: str = CONFIG_VERSION
    weights: OverlapWeights = field(default_factory=OverlapWeights)
    time_window_days: int = 90
    threshold_potential: int = 30
    threshold_high: int = 60
    text_similarity_notable: float = 0.55  # 0..1, ratio above which the reason is surfaced


DEFAULT_CONFIG = OverlapConfig()


def get_overlap_config_version(config: OverlapConfig = DEFAULT_CONFIG) -> str:
    """Return the configuration version string."""
    return config.version


def get_default_weights() -> OverlapWeights:
    """Return the default scoring weights configuration."""
    return DEFAULT_CONFIG.weights



@dataclass(frozen=True)
class CaseFacts:
    case_id: str
    bureau_id: str | None
    matter_type: str
    external_refs: tuple[str, ...]
    description: str | None
    received_at: datetime


@dataclass(frozen=True)
class OverlapReason:
    code: str
    text: str


@dataclass(frozen=True)
class OverlapResult:
    score: int
    level: OverlapLevel
    reasons: list[OverlapReason]
    signals: dict[str, Any]
    config_version: str


def score_pair(a: CaseFacts, b: CaseFacts, *, config: OverlapConfig = DEFAULT_CONFIG) -> OverlapResult:
    """Section 8.3: the caller has already confirmed `a` and `b` share an
    institution (Stage 0/1's hard gate) — this only scores how urgently
    that pair needs coordination. Every weighted contribution is also a
    structured, non-sensitive reason string (no raw complaint text is
    ever included in a reason — Section 4.3's T1/T2 boundary still
    applies to what this function's *caller* is allowed to surface on a
    broadly-visible banner, even though the function itself may be fed
    T2 content like `description` to compute the similarity signal)."""
    reasons: list[OverlapReason] = []
    signals: dict[str, Any] = {}
    score = 0
    w = config.weights

    different_bureau = bool(a.bureau_id and b.bureau_id and a.bureau_id != b.bureau_id)
    signals["different_bureau"] = different_bureau
    if different_bureau:
        score += w.different_bureau
        reasons.append(
            OverlapReason("different_bureau", "Different Bureaus/Cells are both handling this institution")
        )

    compatible = _categories_compatible(a.matter_type, b.matter_type)
    signals["category_compatible"] = compatible
    if compatible:
        score += w.category_compatible
        reasons.append(OverlapReason("category_compatible", "The two cases' categories are related"))

    shared_refs = sorted(set(a.external_refs) & set(b.external_refs))
    signals["shared_reference"] = bool(shared_refs)
    if shared_refs:
        score += w.shared_reference
        reasons.append(OverlapReason("shared_reference", "Both cases cite the same reference number"))

    text_sim = 0.0
    if a.description and b.description:
        text_sim = fuzz.token_set_ratio(a.description, b.description) / 100.0
    signals["text_similarity"] = round(text_sim, 3)
    if text_sim > 0:
        score += round(text_sim * w.text_similarity_max)
        if text_sim >= config.text_similarity_notable:
            reasons.append(OverlapReason("text_similarity", "Complaint descriptions are textually similar"))

    days_apart = abs((a.received_at - b.received_at).days)
    signals["days_apart"] = days_apart
    proximity = max(0.0, 1 - days_apart / config.time_window_days) if days_apart <= config.time_window_days else 0.0
    signals["time_proximity"] = round(proximity, 3)
    if proximity > 0:
        score += round(proximity * w.time_proximity_max)
        if proximity >= 0.5:
            reasons.append(OverlapReason("time_proximity", "Cases were received close together in time"))

    score = min(100, score)

    if shared_refs or score >= config.threshold_high:
        level: OverlapLevel = "high"
    elif score >= config.threshold_potential:
        level = "potential"
    else:
        level = "info"

    if not reasons:
        reasons.append(OverlapReason("same_institution", "Both cases concern the same institution"))

    return OverlapResult(score=score, level=level, reasons=reasons, signals=signals, config_version=config.version)


def is_high_overlap(result: OverlapResult) -> bool:
    """Return True if the overlap result is classified at high urgency."""
    return result.level == "high"


def is_potential_overlap(result: OverlapResult) -> bool:
    """Return True if the overlap result is classified as potential overlap."""
    return result.level == "potential"


def is_info_overlap(result: OverlapResult) -> bool:
    """Return True if the overlap result is classified at baseline info urgency."""
    return result.level == "info"



def get_overlap_reason_codes(result: OverlapResult) -> list[str]:
    """Return list of distinct reason codes from the overlap result."""
    return [r.code for r in result.reasons]


def has_overlap_reason(result: OverlapResult, code: str) -> bool:
    """Return True if the overlap result contains a specific reason code."""
    return any(r.code == code for r in result.reasons)


def get_known_abbreviations() -> dict[str, str]:
    """Return a copy of the canonical abbreviation expansion dictionary."""
    return dict(_ABBREVIATIONS)


def filter_candidates_by_min_score(
    candidates: list[ResolutionMatch], min_score: float
) -> list[ResolutionMatch]:
    """Filter candidate matches to those that meet or exceed min_score."""
    return [c for c in candidates if c.score >= min_score]


def is_resolution_matched(result: ResolutionResult) -> bool:
    """Return True if the resolution result successfully matched an institution."""
    return result.status == "matched" and result.match is not None


def get_top_candidate(result: ResolutionResult) -> ResolutionMatch | None:
    """Return the top candidate resolution match if available."""
    if result.match:
        return result.match
    return result.candidates[0] if result.candidates else None


def tokenize_normalized_text(text: str) -> list[str]:
    """Tokenize normalized text into cleaned lowercase tokens."""
    normalized = unicodedata.normalize("NFKC", text).lower()
    normalized = re.sub(r"[^\w\s]", " ", normalized)
    return [t for t in normalized.split() if t]


def calculate_token_jaccard(tokens_a: list[str], tokens_b: list[str]) -> float:
    """Calculate the Jaccard similarity coefficient between two token sequences."""
    set_a = set(tokens_a)
    set_b = set(tokens_b)
    if not set_a and not set_b:
        return 1.0
    union = set_a | set_b
    if not union:
        return 0.0
    return round(len(set_a & set_b) / len(union), 4)


def format_overlap_summary(result: OverlapResult) -> str:
    """Format a human-readable non-sensitive summary of the overlap result."""
    reasons_summary = "; ".join(r.text for r in result.reasons)
    return f"{result.level.upper()} ({result.score}/100): {reasons_summary}"


def calculate_time_proximity_score(
    received_a: datetime, received_b: datetime, window_days: int = 90
) -> float:
    """Calculate normalized time proximity score between two case receipt dates (0..1)."""
    days_apart = abs((received_a - received_b).days)
    if days_apart > window_days:
        return 0.0
    return round(max(0.0, 1.0 - (days_apart / window_days)), 3)


def get_shared_references(
    refs_a: tuple[str, ...] | list[str], refs_b: tuple[str, ...] | list[str]
) -> list[str]:
    """Return sorted list of common external references between two cases."""
    return sorted(set(refs_a) & set(refs_b))


def normalize_external_reference(ref: str) -> str:
    """Normalize an external reference string by stripping whitespace and uppercase transformation."""
    return ref.strip().upper()


def has_matching_permanent_id(
    cand_a: InstitutionCandidate, cand_b: InstitutionCandidate
) -> bool:
    """Check if both candidates share a valid non-empty permanent AICTE institution ID."""
    if not cand_a.permanent_id or not cand_b.permanent_id:
        return False
    return cand_a.permanent_id.strip() == cand_b.permanent_id.strip()


def has_matching_district_and_state(
    cand_a: InstitutionCandidate, cand_b: InstitutionCandidate
) -> bool:
    """Return True if both candidates have non-empty state and district that match case-insensitively."""
    if not cand_a.state or not cand_b.state or not cand_a.district or not cand_b.district:
        return False
    return (
        cand_a.state.strip().lower() == cand_b.state.strip().lower()
        and cand_a.district.strip().lower() == cand_b.district.strip().lower()
    )





def create_case_facts(
    case_id: str,
    *,
    bureau_id: str | None = None,
    matter_type: str = "student_faculty_stakeholder_complaint",
    external_refs: tuple[str, ...] | list[str] = (),
    description: str | None = None,
    received_at: datetime | None = None,
) -> CaseFacts:
    """Construct a CaseFacts instance with sensible defaults for callers and tests."""
    if received_at is None:
        received_at = datetime.now()
    return CaseFacts(
        case_id=case_id,
        bureau_id=bureau_id,
        matter_type=matter_type,
        external_refs=tuple(external_refs),
        description=description,
        received_at=received_at,
    )


def is_cross_bureau_pair(case_a: CaseFacts, case_b: CaseFacts) -> bool:
    """Return True if both cases have bureaus assigned and belong to different bureaus."""
    if not case_a.bureau_id or not case_b.bureau_id:
        return False
    return case_a.bureau_id != case_b.bureau_id


def is_recent_case(
    case: CaseFacts, days_threshold: int = 30, now: datetime | None = None
) -> bool:
    """Return True if case was received within days_threshold days from now."""
    if now is None:
        now = datetime.now(case.received_at.tzinfo) if case.received_at.tzinfo else datetime.now()
    return abs((now - case.received_at).days) <= days_threshold



def get_top_n_candidates(
    result: ResolutionResult, n: int = 3
) -> list[ResolutionMatch]:
    """Return top N candidate matches from a resolution result."""
    return result.candidates[:n]


def get_candidate_by_id(
    result: ResolutionResult, institution_id: str
) -> ResolutionMatch | None:
    """Find and return candidate with matching institution_id from resolution result, if present."""
    for cand in result.candidates:
        if cand.institution_id == institution_id:
            return cand
    return None


def format_case_reference_summary(case: CaseFacts) -> str:
    """Format a concise human-readable reference summary for a case."""
    bureau = case.bureau_id or "unassigned"
    return f"Case[{case.case_id}] (bureau: {bureau}, matter: {case.matter_type})"


def has_any_shared_external_reference(case_a: CaseFacts, case_b: CaseFacts) -> bool:
    """Return True if case_a and case_b have at least one common external reference."""
    return bool(set(case_a.external_refs) & set(case_b.external_refs))


def is_institution_candidate_active(candidate: InstitutionCandidate) -> bool:
    """Check if candidate has valid non-empty name and at least one identifier."""
    if not candidate.name or not candidate.name.strip():
        return False
    has_inst_id = bool(candidate.institution_id and candidate.institution_id.strip())
    has_perm_id = bool(candidate.permanent_id and candidate.permanent_id.strip())
    return has_inst_id or has_perm_id


def calculate_days_between_cases(case_a: CaseFacts, case_b: CaseFacts) -> int:
    """Calculate the absolute number of calendar days between receipt dates of two cases."""
    return abs((case_a.received_at - case_b.received_at).days)


def get_top_candidate_score(result: ResolutionResult) -> float | None:
    """Return score of the highest ranking candidate, or None if no candidates found."""
    if not result.candidates:
        return None
    return result.candidates[0].score


def is_valid_resolution_status(status: str) -> bool:
    """Return True if status conforms to ResolutionResult status values ('matched' or 'unresolved')."""
    return status in ("matched", "unresolved")


def count_shared_references(case_a: CaseFacts, case_b: CaseFacts) -> int:
    """Return the number of unique external references common to both cases."""
    return len(set(case_a.external_refs) & set(case_b.external_refs))


def is_same_bureau(case_a: CaseFacts, case_b: CaseFacts) -> bool:
    """Return True if both cases are assigned to the same bureau."""
    if not case_a.bureau_id or not case_b.bureau_id:
        return False
    return case_a.bureau_id == case_b.bureau_id


def get_matter_type(case: CaseFacts) -> str:
    """Return the grievance category/matter type identifier for a case."""
    return case.matter_type


def has_description(case: CaseFacts) -> bool:
    """Return True if case facts include a non-empty free-text description."""
    return bool(case.description and case.description.strip())


def get_external_references_count(case: CaseFacts) -> int:
    """Return the total number of external tracking references attached to a case."""
    return len(case.external_refs)


def get_unique_matter_types(
    cases: list[CaseFacts] | tuple[CaseFacts, ...]
) -> list[str]:
    """Return sorted unique matter type categories across a collection of cases."""
    return sorted({case.matter_type for case in cases})


def has_any_overlap_reasons(result: OverlapResult) -> bool:
    """Return True if overlap scoring produced at least one structured reason."""
    return bool(result.reasons)


def is_cross_state_institution_pair(
    cand_a: InstitutionCandidate, cand_b: InstitutionCandidate
) -> bool:
    """Return True if both institution candidates have non-empty states and they differ."""
    if not cand_a.state or not cand_b.state:
        return False
    return cand_a.state.strip().lower() != cand_b.state.strip().lower()


def filter_cases_by_matter_type(
    cases: list[CaseFacts] | tuple[CaseFacts, ...], matter_type: str
) -> list[CaseFacts]:
    """Filter a list of case facts to those matching the specified matter type."""
    return [c for c in cases if c.matter_type == matter_type]


def filter_cases_by_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...], bureau_id: str
) -> list[CaseFacts]:
    """Filter a collection of case facts to those registered under a given bureau."""
    return [c for c in cases if c.bureau_id == bureau_id]


def has_matching_receipt_year(case_a: CaseFacts, case_b: CaseFacts) -> bool:
    """Return True if both cases were received in the same calendar year."""
    return case_a.received_at.year == case_b.received_at.year


def is_same_receipt_month(case_a: CaseFacts, case_b: CaseFacts) -> bool:
    """Return True if both cases were received in the same year and calendar month."""
    return (
        case_a.received_at.year == case_b.received_at.year
        and case_a.received_at.month == case_b.received_at.month
    )


def get_candidate_institution_names(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...]
) -> list[str]:
    """Extract non-empty candidate institution names in order."""
    return [c.name for c in candidates if c.name and c.name.strip()]


def is_empty_or_whitespace(text: str | None) -> bool:
    """Return True if text is None, empty, or consists exclusively of whitespace."""
    return text is None or not text.strip()


def get_candidate_by_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    permanent_id: str,
) -> InstitutionCandidate | None:
    """Find and return candidate matching permanent ID, or None if not found."""
    clean_id = permanent_id.strip()
    for c in candidates:
        if c.permanent_id and c.permanent_id.strip() == clean_id:
            return c
    return None


def count_cases_by_matter_type(
    cases: list[CaseFacts] | tuple[CaseFacts, ...]
) -> dict[str, int]:
    """Count case frequency aggregated by matter type."""
    counts: dict[str, int] = {}
    for case in cases:
        counts[case.matter_type] = counts.get(case.matter_type, 0) + 1
    return counts


def filter_candidates_by_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    state: str,
) -> list[InstitutionCandidate]:
    """Filter candidate institutions by geographical state case-insensitively."""
    target_state = state.strip().lower()
    return [
        c
        for c in candidates
        if c.state and c.state.strip().lower() == target_state
    ]


def filter_candidates_by_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    district: str,
) -> list[InstitutionCandidate]:
    """Filter candidate institutions by geographical district case-insensitively."""
    target_district = district.strip().lower()
    return [
        c
        for c in candidates
        if c.district and c.district.strip().lower() == target_district
    ]


def is_case_within_window(
    case: CaseFacts, target_date: datetime, window_days: int = 90
) -> bool:
    """Return True if case was received within window_days of the target date."""
    days_apart = abs((case.received_at - target_date).days)
    return days_apart <= window_days


def has_distinct_bureau_pair(
    cases: list[CaseFacts] | tuple[CaseFacts, ...]
) -> bool:
    """Return True if the case list contains at least two distinct valid bureau IDs."""
    bureaus = {c.bureau_id for c in cases if c.bureau_id and c.bureau_id.strip()}
    return len(bureaus) >= 2


def get_candidate_permanent_ids(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...]
) -> list[str]:
    """Return sorted unique non-empty permanent IDs across candidate institutions."""
    return sorted({c.permanent_id.strip() for c in candidates if c.permanent_id and c.permanent_id.strip()})


def filter_cases_by_date_range(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    start_date: datetime,
    end_date: datetime,
) -> list[CaseFacts]:
    """Filter cases to those received within [start_date, end_date] inclusively."""
    return [c for c in cases if start_date <= c.received_at <= end_date]


def is_empty_external_references(case: CaseFacts) -> bool:
    """Return True if case contains no external references."""
    return len(case.external_refs) == 0


def get_highest_scoring_candidate(
    candidates: list[ResolutionMatch] | tuple[ResolutionMatch, ...]
) -> ResolutionMatch | None:
    """Return the candidate with the highest resolution score, or None if empty."""
    if not candidates:
        return None
    return max(candidates, key=lambda c: c.score)


def has_case_id(
    cases: list[CaseFacts] | tuple[CaseFacts, ...], case_id: str
) -> bool:
    """Return True if case_id exists in cases collection."""
    clean_id = case_id.strip()
    return any(c.case_id == clean_id for c in cases)


def filter_matches_by_min_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> list[ResolutionMatch]:
    """Filter resolution candidate matches to those meeting or exceeding minimum score."""
    return [m for m in matches if m.score >= min_score]


def is_exact_resolution_match(match: ResolutionMatch | None) -> bool:
    """Return True if match represents a 100% confidence resolution match."""
    return match is not None and match.score >= 100.0


def get_candidate_ids(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...]
) -> list[str]:
    """Return sorted unique list of institution identifiers across candidates."""
    return sorted({c.institution_id for c in candidates if c.institution_id})


def has_duplicate_case_ids(
    cases: list[CaseFacts] | tuple[CaseFacts, ...]
) -> bool:
    """Return True if collection contains two or more cases with identical case_id."""
    seen: set[str] = set()
    for c in cases:
        if c.case_id in seen:
            return True
        seen.add(c.case_id)
    return False


def get_resolution_score_range(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> tuple[float, float] | None:
    """Return (min_score, max_score) across resolution matches, or None if empty."""
    if not matches:
        return None
    scores = [m.score for m in matches]
    return (min(scores), max(scores))


def count_candidates_with_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Count institution candidates that have a non-empty permanent ID."""
    return sum(
        1 for c in candidates if c.permanent_id is not None and bool(c.permanent_id.strip())
    )


def count_cases_with_description(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count cases that include a non-empty description."""
    return sum(1 for c in cases if c.description is not None and bool(c.description.strip()))


def get_case_age_days(case: CaseFacts, reference_time: datetime) -> int:
    """Calculate non-negative age of a case in calendar days relative to reference_time."""
    return max(0, (reference_time - case.received_at).days)


def get_average_resolution_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> float | None:
    """Calculate mean resolution score across matches, or None if empty."""
    if not matches:
        return None
    return sum(m.score for m in matches) / len(matches)


def filter_cases_with_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Filter cases to those containing at least one external reference."""
    return [c for c in cases if bool(c.external_refs)]


def get_unique_bureau_ids(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Return sorted unique non-empty bureau IDs present across cases."""
    return tuple(sorted({c.bureau_id for c in cases if c.bureau_id}))


def count_total_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count total number of external references across all provided cases."""
    return sum(len(c.external_refs) for c in cases)


def filter_candidates_by_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    permanent_id: str,
) -> list[InstitutionCandidate]:
    """Filter institution candidates matching a given trimmed permanent ID."""
    target = permanent_id.strip()
    if not target:
        return []
    return [c for c in candidates if c.permanent_id is not None and c.permanent_id.strip() == target]


def get_latest_case_receipt_time(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> datetime | None:
    """Return most recent received_at timestamp across cases, or None if empty."""
    return max((c.received_at for c in cases), default=None)


def get_earliest_case_receipt_time(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> datetime | None:
    """Return earliest received_at timestamp across cases, or None if empty."""
    return min((c.received_at for c in cases), default=None)


def is_high_confidence_match(
    match: ResolutionMatch | None,
    threshold: float = 90.0,
) -> bool:
    """Return True if match exists and meets or exceeds the confidence threshold."""
    return match is not None and match.score >= threshold


def count_distinct_bureaus(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count unique non-empty bureau IDs represented in cases."""
    return len({c.bureau_id for c in cases if c.bureau_id})


def filter_candidates_with_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates to those carrying a non-empty permanent ID."""
    return [c for c in candidates if c.permanent_id is not None and bool(c.permanent_id.strip())]


def get_candidate_states(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> tuple[str, ...]:
    """Return sorted unique non-empty state names from institution candidates."""
    return tuple(sorted({c.state.strip() for c in candidates if c.state and c.state.strip()}))


def get_candidate_districts(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> tuple[str, ...]:
    """Return sorted unique non-empty district names from institution candidates."""
    return tuple(sorted({c.district.strip() for c in candidates if c.district and c.district.strip()}))


def has_any_high_confidence_match(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    threshold: float = 90.0,
) -> bool:
    """Return True if at least one match meets or exceeds the confidence threshold."""
    return any(m.score >= threshold for m in matches)


def count_matches_above_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> int:
    """Count resolution matches meeting or exceeding min_score."""
    return sum(1 for m in matches if m.score >= min_score)


def filter_cases_by_case_ids(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    case_ids: set[str] | list[str] | tuple[str, ...],
) -> list[CaseFacts]:
    """Filter cases to those whose case_id is in the provided collection."""
    id_set = set(case_ids)
    return [c for c in cases if c.case_id in id_set]


def sort_matches_by_score_desc(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> list[ResolutionMatch]:
    """Return resolution matches sorted by descending confidence score."""
    return sorted(matches, key=lambda m: m.score, reverse=True)


def get_distinct_matter_types_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count distinct normalized non-empty matter types across cases."""
    return len({c.matter_type.strip().lower() for c in cases if c.matter_type and c.matter_type.strip()})


def filter_candidates_without_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates missing a non-empty permanent ID."""
    return [c for c in candidates if c.permanent_id is None or not c.permanent_id.strip()]


def count_candidates_by_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    state: str,
) -> int:
    """Count institution candidates located in the specified state (case-insensitive)."""
    target = state.strip().lower()
    if not target:
        return 0
    return sum(1 for c in candidates if c.state and c.state.strip().lower() == target)


def count_candidates_by_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    district: str,
) -> int:
    """Count institution candidates located in the specified district (case-insensitive)."""
    target = district.strip().lower()
    if not target:
        return 0
    return sum(1 for c in candidates if c.district and c.district.strip().lower() == target)


def get_lowest_scoring_match(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> ResolutionMatch | None:
    """Return the resolution match with the lowest score, or None if empty."""
    return min(matches, key=lambda m: m.score, default=None)


def filter_cases_without_description(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Filter cases to those missing a non-empty description."""
    return [c for c in cases if c.description is None or not c.description.strip()]


def filter_cases_excluding_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_id: str,
) -> list[CaseFacts]:
    """Filter cases excluding those belonging to the specified bureau_id."""
    return [c for c in cases if c.bureau_id != bureau_id]


def sort_cases_by_received_at_desc(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Return cases sorted by most recent received_at timestamp first."""
    return sorted(cases, key=lambda c: c.received_at, reverse=True)


def sort_cases_by_received_at_asc(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Return cases sorted by earliest received_at timestamp first."""
    return sorted(cases, key=lambda c: c.received_at)


def get_case_ids(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Extract ordered tuple of case_id strings from cases."""
    return tuple(c.case_id for c in cases)


def filter_cases_with_description(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Filter cases to those containing a non-empty description."""
    return [c for c in cases if c.description is not None and bool(c.description.strip())]


def filter_matches_by_reason(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    reason: str,
) -> list[ResolutionMatch]:
    """Filter resolution matches to those matching the specified reason string."""
    return [m for m in matches if m.reason == reason]


def get_unique_match_reasons(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> tuple[str, ...]:
    """Return sorted unique non-empty match reason strings."""
    return tuple(sorted({m.reason for m in matches if m.reason}))


def count_cases_by_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_id: str,
) -> int:
    """Count cases belonging to the specified bureau_id."""
    return sum(1 for c in cases if c.bureau_id == bureau_id)


def has_candidate_with_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    permanent_id: str,
) -> bool:
    """Return True if any candidate carries the given trimmed permanent_id."""
    target = permanent_id.strip()
    if not target:
        return False
    return any(c.permanent_id is not None and c.permanent_id.strip() == target for c in candidates)


def get_median_resolution_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> float | None:
    """Return median resolution score across matches, or None if empty."""
    if not matches:
        return None
    scores = sorted(m.score for m in matches)
    mid = len(scores) // 2
    if len(scores) % 2 == 1:
        return float(scores[mid])
    return (scores[mid - 1] + scores[mid]) / 2.0


def filter_cases_by_bureau_ids(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_ids: set[str] | list[str] | tuple[str, ...],
) -> list[CaseFacts]:
    """Filter cases to those belonging to any bureau_id in the provided collection."""
    id_set = set(bureau_ids)
    return [c for c in cases if c.bureau_id in id_set]


def get_external_refs_by_case_id(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    case_id: str,
) -> tuple[str, ...]:
    """Return external_refs tuple for the matching case_id, or empty tuple if not found."""
    for c in cases:
        if c.case_id == case_id:
            return c.external_refs
    return ()


def filter_matches_below_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    max_score: float,
) -> list[ResolutionMatch]:
    """Filter resolution matches to those strictly below max_score."""
    return [m for m in matches if m.score < max_score]


def count_candidates_with_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Count institution candidates that specify a non-empty state."""
    return sum(1 for c in candidates if c.state is not None and bool(c.state.strip()))


def count_candidates_with_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Count institution candidates that specify a non-empty district."""
    return sum(1 for c in candidates if c.district is not None and bool(c.district.strip()))


def get_candidate_names_by_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    state: str,
) -> tuple[str, ...]:
    """Return institution names for candidates located in the specified state."""
    target = state.strip().lower()
    if not target:
        return ()
    return tuple(c.name for c in candidates if c.state and c.state.strip().lower() == target)


def has_case_with_matter_type(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    matter_type: str,
) -> bool:
    """Return True if any case matches the given matter_type (case-insensitive)."""
    target = matter_type.strip().lower()
    if not target:
        return False
    return any(c.matter_type.strip().lower() == target for c in cases if c.matter_type)


def get_case_date_span_days(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Return span in calendar days between earliest and latest case receipt timestamps."""
    if not cases:
        return 0
    times = [c.received_at for c in cases]
    return (max(times) - min(times)).days


def filter_cases_by_external_ref(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    ref: str,
) -> list[CaseFacts]:
    """Filter cases containing a normalized external reference matching ref."""
    target = normalize_external_reference(ref)
    if not target:
        return []
    return [
        c for c in cases
        if any(normalize_external_reference(r) == target for r in c.external_refs)
    ]


def get_all_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Return sorted unique non-empty external reference strings across cases."""
    return tuple(sorted({r for c in cases for r in c.external_refs if r}))


def count_cases_without_description(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count cases missing a non-empty description."""
    return sum(1 for c in cases if c.description is None or not c.description.strip())


def filter_candidates_by_institution_ids(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    institution_ids: set[str] | list[str] | tuple[str, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates whose institution_id is in institution_ids."""
    id_set = set(institution_ids)
    return [c for c in candidates if c.institution_id in id_set]


def get_top_n_matches(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    n: int,
) -> list[ResolutionMatch]:
    """Return top N resolution matches ordered by descending confidence score."""
    return sorted(matches, key=lambda m: m.score, reverse=True)[:max(0, n)]


def count_unique_institutions_in_matches(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> int:
    """Count distinct non-empty institution_id values across resolution matches."""
    return len({m.institution_id for m in matches if m.institution_id})


def has_case_with_external_ref(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    ref: str,
) -> bool:
    """Return True if any case contains a normalized external reference matching ref."""
    target = normalize_external_reference(ref)
    if not target:
        return False
    return any(
        normalize_external_reference(r) == target
        for c in cases
        for r in c.external_refs
    )


def sort_matches_by_score_asc(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> list[ResolutionMatch]:
    """Return resolution matches sorted by ascending confidence score."""
    return sorted(matches, key=lambda m: m.score)


def filter_cases_by_received_after(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    cutoff: datetime,
) -> list[CaseFacts]:
    """Filter cases received on or after the specified cutoff timestamp."""
    return [c for c in cases if c.received_at >= cutoff]


def filter_cases_by_received_before(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    cutoff: datetime,
) -> list[CaseFacts]:
    """Filter cases received on or before the specified cutoff timestamp."""
    return [c for c in cases if c.received_at <= cutoff]


def count_cases_with_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count cases that have at least one external reference."""
    return sum(1 for c in cases if bool(c.external_refs))


def get_candidate_institution_ids(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> tuple[str, ...]:
    """Extract ordered tuple of institution_id strings from candidates."""
    return tuple(c.institution_id for c in candidates)


def filter_matches_by_institution_id(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    institution_id: str,
) -> list[ResolutionMatch]:
    """Filter resolution matches to those referencing institution_id."""
    return [m for m in matches if m.institution_id == institution_id]


def get_match_scores(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> tuple[float, ...]:
    """Extract ordered tuple of confidence scores from resolution matches."""
    return tuple(m.score for m in matches)


def has_duplicate_institution_ids(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if any institution_id appears more than once in candidates."""
    seen: set[str] = set()
    for c in candidates:
        if c.institution_id in seen:
            return True
        seen.add(c.institution_id)
    return False


def get_total_description_length(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Return total trimmed character count across all non-empty case descriptions."""
    return sum(len(c.description.strip()) for c in cases if c.description)


def filter_cases_with_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Filter cases to those assigned to a non-empty bureau_id."""
    return [c for c in cases if c.bureau_id is not None and bool(c.bureau_id.strip())]


def filter_cases_without_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Filter cases missing a non-empty bureau_id."""
    return [c for c in cases if c.bureau_id is None or not c.bureau_id.strip()]


def count_cases_with_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count cases assigned to a non-empty bureau_id."""
    return sum(1 for c in cases if c.bureau_id is not None and bool(c.bureau_id.strip()))


def get_candidate_names_by_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    district: str,
) -> tuple[str, ...]:
    """Return institution names for candidates located in the specified district."""
    target = district.strip().lower()
    if not target:
        return ()
    return tuple(c.name for c in candidates if c.district and c.district.strip().lower() == target)


def filter_matches_above_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> list[ResolutionMatch]:
    """Filter resolution matches to those strictly above min_score."""
    return [m for m in matches if m.score > min_score]


def has_any_match_for_institution(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    institution_id: str,
) -> bool:
    """Return True if any resolution match references institution_id."""
    return any(m.institution_id == institution_id for m in matches)


def get_average_external_refs_per_case(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> float:
    """Return mean number of external references per case, or 0.0 if empty."""
    if not cases:
        return 0.0
    return sum(len(c.external_refs) for c in cases) / len(cases)


def has_duplicate_external_refs_in_case(case: CaseFacts) -> bool:
    """Return True if case.external_refs contains duplicate reference entries."""
    return len(case.external_refs) != len(set(case.external_refs))


def count_cases_without_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count cases missing a non-empty bureau_id."""
    return sum(1 for c in cases if c.bureau_id is None or not c.bureau_id.strip())


def get_candidate_by_name(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    name: str,
) -> InstitutionCandidate | None:
    """Return first institution candidate matching name (case-insensitive, trimmed), or None."""
    target = name.strip().lower()
    if not target:
        return None
    for c in candidates:
        if c.name.strip().lower() == target:
            return c
    return None


def filter_candidates_with_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates that specify a non-empty state."""
    return [c for c in candidates if c.state is not None and bool(c.state.strip())]


def filter_candidates_with_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates that specify a non-empty district."""
    return [c for c in candidates if c.district is not None and bool(c.district.strip())]


def get_matches_for_institution_ids(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    institution_ids: set[str] | list[str] | tuple[str, ...],
) -> list[ResolutionMatch]:
    """Filter resolution matches to those whose institution_id is in institution_ids."""
    id_set = set(institution_ids)
    return [m for m in matches if m.institution_id in id_set]


def is_score_within_range(score: float, min_score: float, max_score: float) -> bool:
    """Return True if score falls inclusively between min_score and max_score."""
    return min_score <= score <= max_score


def count_cases_received_after(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    cutoff: datetime,
) -> int:
    """Count cases received on or after the specified cutoff timestamp."""
    return sum(1 for c in cases if c.received_at >= cutoff)


def count_cases_received_before(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    cutoff: datetime,
) -> int:
    """Count cases received on or before the specified cutoff timestamp."""
    return sum(1 for c in cases if c.received_at <= cutoff)


def get_candidate_names(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> tuple[str, ...]:
    """Extract ordered tuple of institution names from candidates."""
    return tuple(c.name for c in candidates)


def filter_candidates_without_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates missing a non-empty state."""
    return [c for c in candidates if c.state is None or not c.state.strip()]


def filter_candidates_without_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates missing a non-empty district."""
    return [c for c in candidates if c.district is None or not c.district.strip()]


def has_candidate_with_institution_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    institution_id: str,
) -> bool:
    """Return True if any candidate matches the specified institution_id."""
    return any(c.institution_id == institution_id for c in candidates)


def count_matches_below_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    max_score: float,
) -> int:
    """Count resolution matches strictly below max_score."""
    return sum(1 for m in matches if m.score < max_score)


def filter_cases_by_description_keyword(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    keyword: str,
) -> list[CaseFacts]:
    """Filter cases whose description contains keyword (case-insensitive)."""
    target = keyword.strip().lower()
    if not target:
        return []
    return [c for c in cases if c.description and target in c.description.lower()]


def count_cases_with_matter_type(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    matter_type: str,
) -> int:
    """Count cases matching the specified matter_type (case-insensitive)."""
    target = matter_type.strip().lower()
    if not target:
        return 0
    return sum(1 for c in cases if c.matter_type and c.matter_type.strip().lower() == target)


def get_unique_case_ids(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Extract unique case_id strings preserving first-seen order."""
    return tuple(dict.fromkeys(c.case_id for c in cases))


def get_distinct_bureau_ids_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count distinct non-empty trimmed bureau_id values across cases."""
    return len({c.bureau_id.strip() for c in cases if c.bureau_id and c.bureau_id.strip()})


def filter_candidates_by_name_prefix(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    prefix: str,
) -> list[InstitutionCandidate]:
    """Filter institution candidates whose name starts with prefix (case-insensitive)."""
    target = prefix.strip().lower()
    if not target:
        return []
    return [c for c in candidates if c.name.strip().lower().startswith(target)]


def get_match_institution_ids(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> tuple[str, ...]:
    """Extract ordered tuple of institution_id strings from resolution matches."""
    return tuple(m.institution_id for m in matches)


def has_any_case_without_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> bool:
    """Return True if at least one case lacks a non-empty bureau_id."""
    return any(c.bureau_id is None or not c.bureau_id.strip() for c in cases)


def count_matches_for_institution(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    institution_id: str,
) -> int:
    """Count resolution matches referencing the specified institution_id."""
    return sum(1 for m in matches if m.institution_id == institution_id)


def filter_cases_by_min_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    min_count: int,
) -> list[CaseFacts]:
    """Filter cases having at least min_count external references."""
    return [c for c in cases if len(c.external_refs) >= min_count]


def get_max_external_refs_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Return maximum number of external references on any case, or 0 if empty."""
    return max((len(c.external_refs) for c in cases), default=0)


def sort_candidates_by_name_asc(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[InstitutionCandidate]:
    """Return institution candidates sorted alphabetically by normalized name."""
    return sorted(candidates, key=lambda c: c.name.strip().lower())


def sort_candidates_by_name_desc(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[InstitutionCandidate]:
    """Return institution candidates sorted reverse-alphabetically by normalized name."""
    return sorted(candidates, key=lambda c: c.name.strip().lower(), reverse=True)


def filter_cases_by_max_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    max_count: int,
) -> list[CaseFacts]:
    """Filter cases having at most max_count external references."""
    return [c for c in cases if len(c.external_refs) <= max_count]


def get_min_external_refs_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Return minimum number of external references on any case, or 0 if empty."""
    return min((len(c.external_refs) for c in cases), default=0)


def has_any_case_with_description(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> bool:
    """Return True if at least one case contains a non-empty description."""
    return any(c.description is not None and bool(c.description.strip()) for c in cases)


def count_candidates_without_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Count institution candidates missing a non-empty permanent ID."""
    return sum(1 for c in candidates if c.permanent_id is None or not c.permanent_id.strip())


def get_distinct_states_count(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Count distinct normalized non-empty states across institution candidates."""
    return len({c.state.strip().lower() for c in candidates if c.state and c.state.strip()})


def get_distinct_districts_count(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Count distinct normalized non-empty districts across institution candidates."""
    return len({c.district.strip().lower() for c in candidates if c.district and c.district.strip()})


def get_match_reasons(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> tuple[str, ...]:
    """Extract ordered tuple of reason strings from resolution matches."""
    return tuple(m.reason for m in matches)


def get_max_match_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> float | None:
    """Return highest confidence score across resolution matches, or None if empty."""
    return max((m.score for m in matches), default=None)


def get_min_match_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> float | None:
    """Return lowest confidence score across resolution matches, or None if empty."""
    return min((m.score for m in matches), default=None)


def filter_cases_by_case_id_prefix(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    prefix: str,
) -> list[CaseFacts]:
    """Filter cases whose case_id starts with the trimmed prefix."""
    target = prefix.strip()
    if not target:
        return []
    return [c for c in cases if c.case_id.startswith(target)]


def count_cases_with_empty_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count cases that have no external references."""
    return sum(1 for c in cases if not c.external_refs)


def has_candidate_in_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    state: str,
) -> bool:
    """Return True if any candidate is located in the specified state (case-insensitive)."""
    target = state.strip().lower()
    if not target:
        return False
    return any(c.state is not None and c.state.strip().lower() == target for c in candidates)


def has_candidate_in_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    district: str,
) -> bool:
    """Return True if any candidate is located in the specified district (case-insensitive)."""
    target = district.strip().lower()
    if not target:
        return False
    return any(c.district is not None and c.district.strip().lower() == target for c in candidates)


def get_candidates_count(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Return total number of institution candidates."""
    return len(candidates)


def get_matches_count(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> int:
    """Return total number of resolution matches."""
    return len(matches)


def get_cases_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Return total number of cases in the collection."""
    return len(cases)


def has_any_cases(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> bool:
    """Return True if cases collection is non-empty."""
    return bool(cases)


def has_any_candidates(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if institution candidates collection is non-empty."""
    return bool(candidates)


def has_any_matches(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> bool:
    """Return True if resolution matches collection is non-empty."""
    return bool(matches)


def filter_cases_by_bureau_prefix(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    prefix: str,
) -> list[CaseFacts]:
    """Filter cases whose bureau_id starts with the trimmed prefix."""
    target = prefix.strip()
    if not target:
        return []
    return [c for c in cases if c.bureau_id and c.bureau_id.startswith(target)]


def get_candidate_by_institution_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    institution_id: str,
) -> InstitutionCandidate | None:
    """Return first institution candidate matching institution_id, or None."""
    for c in candidates:
        if c.institution_id == institution_id:
            return c
    return None


def get_highest_scoring_match(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> ResolutionMatch | None:
    """Return the resolution match with the highest confidence score, or None if empty."""
    return max(matches, key=lambda m: m.score, default=None)


def count_matches_with_reason(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    reason: str,
) -> int:
    """Count resolution matches matching the specified reason string."""
    return sum(1 for m in matches if m.reason == reason)


def get_case_by_id(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    case_id: str,
) -> CaseFacts | None:
    """Return first CaseFacts matching case_id, or None if not found."""
    for c in cases:
        if c.case_id == case_id:
            return c
    return None


def filter_cases_excluding_case_ids(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    case_ids: set[str] | list[str] | tuple[str, ...],
) -> list[CaseFacts]:
    """Filter cases excluding those whose case_id is in case_ids."""
    id_set = set(case_ids)
    return [c for c in cases if c.case_id not in id_set]


def count_candidates_with_state_and_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Count institution candidates that specify both non-empty state and district."""
    return sum(
        1 for c in candidates
        if c.state and c.state.strip() and c.district and c.district.strip()
    )


def has_match_above_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> bool:
    """Return True if at least one resolution match scores strictly above min_score."""
    return any(m.score > min_score for m in matches)


def has_match_below_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    max_score: float,
) -> bool:
    """Return True if at least one resolution match scores strictly below max_score."""
    return any(m.score < max_score for m in matches)


def get_distinct_match_institution_ids(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> tuple[str, ...]:
    """Extract unique non-empty institution_id strings preserving first-seen order."""
    return tuple(dict.fromkeys(m.institution_id for m in matches if m.institution_id))


def filter_candidates_by_name_substring(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    query: str,
) -> list[InstitutionCandidate]:
    """Filter institution candidates whose name contains query (case-insensitive)."""
    target = query.strip().lower()
    if not target:
        return []
    return [c for c in candidates if target in c.name.lower()]


def get_total_external_refs_by_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_id: str,
) -> int:
    """Count total external references across cases belonging to bureau_id."""
    return sum(len(c.external_refs) for c in cases if c.bureau_id == bureau_id)


def filter_cases_by_matter_types(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    matter_types: set[str] | list[str] | tuple[str, ...],
) -> list[CaseFacts]:
    """Filter cases matching any matter_type in matter_types (case-insensitive)."""
    targets = {m.strip().lower() for m in matter_types if m.strip()}
    if not targets:
        return []
    return [c for c in cases if c.matter_type and c.matter_type.strip().lower() in targets]


def get_distinct_external_refs_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count distinct non-empty external references across all cases."""
    return len({r for c in cases for r in c.external_refs if r})


def filter_candidates_by_states(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    states: set[str] | list[str] | tuple[str, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates located in any of the given states (case-insensitive)."""
    targets = {s.strip().lower() for s in states if s.strip()}
    if not targets:
        return []
    return [c for c in candidates if c.state and c.state.strip().lower() in targets]


def filter_candidates_by_districts(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    districts: set[str] | list[str] | tuple[str, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates located in any of the given districts (case-insensitive)."""
    targets = {d.strip().lower() for d in districts if d.strip()}
    if not targets:
        return []
    return [c for c in candidates if c.district and c.district.strip().lower() in targets]


def get_matches_score_sum(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> float:
    """Return cumulative sum of confidence scores across resolution matches."""
    return float(sum(m.score for m in matches))


def has_exact_match_for_institution(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    institution_id: str,
) -> bool:
    """Return True if institution_id has a 100% confidence resolution match."""
    return any(m.institution_id == institution_id and m.score >= 100.0 for m in matches)


def get_case_matter_types(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Extract ordered tuple of matter_type strings from cases."""
    return tuple(c.matter_type for c in cases)


def get_case_bureau_ids(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Extract ordered tuple of non-empty bureau_id strings from cases."""
    return tuple(c.bureau_id for c in cases if c.bureau_id)


def count_cases_by_bureau_ids(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_ids: set[str] | list[str] | tuple[str, ...],
) -> int:
    """Count cases belonging to any bureau_id in bureau_ids."""
    id_set = set(bureau_ids)
    return sum(1 for c in cases if c.bureau_id in id_set)


def get_distinct_case_dates(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[object, ...]:
    """Return sorted tuple of unique calendar dates on which cases were received."""
    return tuple(sorted({c.received_at.date() for c in cases}))


def filter_candidates_by_permanent_ids(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    permanent_ids: set[str] | list[str] | tuple[str, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates matching any trimmed permanent_id in permanent_ids."""
    targets = {p.strip() for p in permanent_ids if p.strip()}
    if not targets:
        return []
    return [c for c in candidates if c.permanent_id and c.permanent_id.strip() in targets]


def has_any_exact_match(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> bool:
    """Return True if at least one resolution match has a 100% confidence score."""
    return any(m.score >= 100.0 for m in matches)


def count_exact_matches(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> int:
    """Count resolution matches achieving a 100% confidence score."""
    return sum(1 for m in matches if m.score >= 100.0)


def get_cases_with_multiple_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Return cases that carry two or more external references."""
    return [c for c in cases if len(c.external_refs) > 1]


def count_cases_with_multiple_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count cases that carry two or more external references."""
    return sum(1 for c in cases if len(c.external_refs) > 1)


def is_all_cases_same_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> bool:
    """Return True if cases is non-empty and every case shares the same non-empty bureau_id."""
    if not cases:
        return False
    bureaus = {c.bureau_id for c in cases}
    return len(bureaus) == 1 and None not in bureaus and "" not in bureaus


def is_all_cases_same_matter_type(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> bool:
    """Return True if cases is non-empty and every case shares the same normalized matter_type."""
    if not cases:
        return False
    if any(not c.matter_type or not c.matter_type.strip() for c in cases):
        return False
    types = {c.matter_type.strip().lower() for c in cases}
    return len(types) == 1


def get_cases_received_on_date(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    target_date: object,
) -> list[CaseFacts]:
    """Filter cases received on the specified calendar date."""
    return [c for c in cases if c.received_at.date() == target_date]


def count_cases_received_on_date(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    target_date: object,
) -> int:
    """Count cases received on the specified calendar date."""
    return sum(1 for c in cases if c.received_at.date() == target_date)


def get_candidate_permanent_id_set(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> set[str]:
    """Return set of trimmed non-empty permanent IDs across candidates."""
    return {c.permanent_id.strip() for c in candidates if c.permanent_id and c.permanent_id.strip()}


def get_candidate_institution_id_set(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> set[str]:
    """Return set of non-empty institution_id strings across candidates."""
    return {c.institution_id for c in candidates if c.institution_id}


def filter_matches_within_score_range(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
    max_score: float,
) -> list[ResolutionMatch]:
    """Filter resolution matches to those with scores inclusively within [min_score, max_score]."""
    return [m for m in matches if min_score <= m.score <= max_score]


def count_matches_within_score_range(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
    max_score: float,
) -> int:
    """Count resolution matches with scores inclusively within [min_score, max_score]."""
    return sum(1 for m in matches if min_score <= m.score <= max_score)


def get_unique_case_matter_types(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Return sorted tuple of unique normalized non-empty matter_type strings."""
    return tuple(sorted({c.matter_type.strip().lower() for c in cases if c.matter_type and c.matter_type.strip()}))


def get_cases_without_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Filter cases that have no external references."""
    return [c for c in cases if not c.external_refs]


def has_any_case_with_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> bool:
    """Return True if at least one case carries an external reference."""
    return any(bool(c.external_refs) for c in cases)


def has_any_candidate_with_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if at least one candidate specifies a non-empty state."""
    return any(c.state is not None and bool(c.state.strip()) for c in candidates)


def has_any_candidate_with_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if at least one candidate specifies a non-empty district."""
    return any(c.district is not None and bool(c.district.strip()) for c in candidates)


def get_matches_above_threshold_count(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> int:
    """Count resolution matches strictly above min_score."""
    return sum(1 for m in matches if m.score > min_score)


def filter_matches_excluding_institution(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    institution_id: str,
) -> list[ResolutionMatch]:
    """Filter resolution matches excluding those referencing institution_id."""
    return [m for m in matches if m.institution_id != institution_id]


def get_case_descriptions(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Extract ordered tuple of trimmed non-empty case descriptions."""
    return tuple(c.description.strip() for c in cases if c.description and c.description.strip())


def get_earliest_case_date(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> object | None:
    """Return earliest calendar date across case receipt timestamps, or None if empty."""
    return min((c.received_at.date() for c in cases), default=None)


def get_latest_case_date(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> object | None:
    """Return latest calendar date across case receipt timestamps, or None if empty."""
    return max((c.received_at.date() for c in cases), default=None)


def filter_cases_with_single_external_ref(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Filter cases that contain exactly one external reference."""
    return [c for c in cases if len(c.external_refs) == 1]


def count_cases_with_single_external_ref(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count cases that contain exactly one external reference."""
    return sum(1 for c in cases if len(c.external_refs) == 1)


def get_distinct_case_bureaus(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Return sorted tuple of distinct trimmed non-empty bureau_id values."""
    return tuple(sorted({c.bureau_id.strip() for c in cases if c.bureau_id and c.bureau_id.strip()}))


def filter_candidates_with_state_and_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[InstitutionCandidate]:
    """Filter institution candidates that specify both non-empty state and district."""
    return [
        c for c in candidates
        if c.state and c.state.strip() and c.district and c.district.strip()
    ]


def get_match_scores_rounded(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    decimals: int = 2,
) -> tuple[float, ...]:
    """Return ordered tuple of resolution match scores rounded to decimals places."""
    return tuple(round(m.score, decimals) for m in matches)


def count_matches_with_score_equal(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    target_score: float,
    tol: float = 1e-6,
) -> int:
    """Count resolution matches whose score is within tol of target_score."""
    return sum(1 for m in matches if abs(m.score - target_score) <= tol)


def has_any_candidate_without_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if at least one candidate lacks a non-empty permanent_id."""
    return any(c.permanent_id is None or not c.permanent_id.strip() for c in candidates)


def get_cases_received_between_dates(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    start_date: object,
    end_date: object,
) -> list[CaseFacts]:
    """Filter cases received inclusively between start_date and end_date."""
    return [c for c in cases if start_date <= c.received_at.date() <= end_date]


def count_cases_received_between_dates(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    start_date: object,
    end_date: object,
) -> int:
    """Count cases received inclusively between start_date and end_date."""
    return sum(1 for c in cases if start_date <= c.received_at.date() <= end_date)


def filter_candidates_by_name_suffix(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    suffix: str,
) -> list[InstitutionCandidate]:
    """Filter institution candidates whose name ends with suffix (case-insensitive)."""
    target = suffix.strip().lower()
    if not target:
        return []
    return [c for c in candidates if c.name.strip().lower().endswith(target)]


def get_unique_candidate_names(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> tuple[str, ...]:
    """Extract unique trimmed non-empty candidate names preserving first-seen order."""
    return tuple(dict.fromkeys(c.name.strip() for c in candidates if c.name and c.name.strip()))


def is_all_matches_above_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> bool:
    """Return True if matches is non-empty and all scores meet or exceed min_score."""
    return bool(matches) and all(m.score >= min_score for m in matches)


def get_match_count_by_reason(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> dict[str, int]:
    """Return mapping from non-empty match reason to occurrence count."""
    counts: dict[str, int] = {}
    for m in matches:
        if m.reason:
            counts[m.reason] = counts.get(m.reason, 0) + 1
    return counts


def get_case_count_by_bureau_map(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> dict[str, int]:
    """Return mapping from non-empty bureau_id to case count."""
    counts: dict[str, int] = {}
    for c in cases:
        if c.bureau_id:
            counts[c.bureau_id] = counts.get(c.bureau_id, 0) + 1
    return counts


def get_case_count_by_matter_type_map(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> dict[str, int]:
    """Return mapping from normalized non-empty matter_type to case count."""
    counts: dict[str, int] = {}
    for c in cases:
        if c.matter_type and c.matter_type.strip():
            key = c.matter_type.strip().lower()
            counts[key] = counts.get(key, 0) + 1
    return counts


def get_candidate_count_by_state_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping from normalized non-empty state name to candidate count."""
    counts: dict[str, int] = {}
    for c in candidates:
        if c.state and c.state.strip():
            key = c.state.strip().lower()
            counts[key] = counts.get(key, 0) + 1
    return counts


def get_candidate_count_by_district_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping from normalized non-empty district name to candidate count."""
    counts: dict[str, int] = {}
    for c in candidates:
        if c.district and c.district.strip():
            key = c.district.strip().lower()
            counts[key] = counts.get(key, 0) + 1
    return counts


def filter_cases_by_description_prefix(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    prefix: str,
) -> list[CaseFacts]:
    """Filter cases whose trimmed description starts with prefix (case-insensitive)."""
    target = prefix.strip().lower()
    if not target:
        return []
    return [c for c in cases if c.description and c.description.strip().lower().startswith(target)]


def has_all_cases_external_refs(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> bool:
    """Return True if cases is non-empty and every case carries at least one external reference."""
    return bool(cases) and all(bool(c.external_refs) for c in cases)


def has_all_cases_description(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> bool:
    """Return True if cases is non-empty and every case has a non-empty description."""
    return bool(cases) and all(c.description is not None and bool(c.description.strip()) for c in cases)


def get_match_score_spread(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> float:
    """Return difference between highest and lowest match scores, or 0.0 if empty."""
    if not matches:
        return 0.0
    scores = [m.score for m in matches]
    return float(max(scores) - min(scores))


def filter_matches_excluding_institution_ids(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    institution_ids: set[str] | list[str] | tuple[str, ...],
) -> list[ResolutionMatch]:
    """Filter resolution matches excluding those whose institution_id is in institution_ids."""
    id_set = set(institution_ids)
    return [m for m in matches if m.institution_id not in id_set]


def get_distinct_candidate_permanent_ids(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> tuple[str, ...]:
    """Return sorted tuple of distinct trimmed non-empty permanent IDs across candidates."""
    return tuple(sorted({c.permanent_id.strip() for c in candidates if c.permanent_id and c.permanent_id.strip()}))


def get_candidate_names_set(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> set[str]:
    """Return set of trimmed non-empty candidate names."""
    return {c.name.strip() for c in candidates if c.name and c.name.strip()}


def filter_candidates_by_state_prefix(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    prefix: str,
) -> list[InstitutionCandidate]:
    """Filter candidates whose state starts with the given case-insensitive prefix."""
    norm = prefix.strip().lower()
    if not norm:
        return []
    return [c for c in candidates if c.state and c.state.strip().lower().startswith(norm)]


def has_all_candidates_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if candidates is non-empty and every candidate has a non-empty permanent_id."""
    return bool(candidates) and all(c.permanent_id is not None and bool(c.permanent_id.strip()) for c in candidates)


def has_all_candidates_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if candidates is non-empty and every candidate has a non-empty state."""
    return bool(candidates) and all(c.state is not None and bool(c.state.strip()) for c in candidates)


def has_all_candidates_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if candidates is non-empty and every candidate has a non-empty district."""
    return bool(candidates) and all(c.district is not None and bool(c.district.strip()) for c in candidates)


def count_cases_with_description_prefix(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    prefix: str,
) -> int:
    """Count cases whose description starts with the given case-insensitive prefix."""
    return len(filter_cases_by_description_prefix(cases, prefix))


def get_case_external_ref_count_map(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> dict[str, int]:
    """Return mapping of case_id to number of external references for each case."""
    return {c.case_id: len(c.external_refs) for c in cases}


def filter_matches_by_institution_ids(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    institution_ids: set[str] | list[str] | tuple[str, ...],
) -> list[ResolutionMatch]:
    """Filter resolution matches keeping only those whose institution_id is in institution_ids."""
    id_set = set(institution_ids)
    return [m for m in matches if m.institution_id in id_set]


def get_candidate_permanent_id_count_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping of trimmed permanent_id to number of candidates with that ID."""
    counts: dict[str, int] = {}
    for c in candidates:
        if c.permanent_id and c.permanent_id.strip():
            pid = c.permanent_id.strip()
            counts[pid] = counts.get(pid, 0) + 1
    return counts


def filter_candidates_by_district_prefix(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    prefix: str,
) -> list[InstitutionCandidate]:
    """Filter candidates whose district starts with the given case-insensitive prefix."""
    norm = prefix.strip().lower()
    if not norm:
        return []
    return [c for c in candidates if c.district and c.district.strip().lower().startswith(norm)]


def has_all_cases_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> bool:
    """Return True if cases is non-empty and every case has a non-empty bureau_id."""
    return bool(cases) and all(bool(c.bureau_id and c.bureau_id.strip()) for c in cases)


def get_distinct_case_matter_types_tuple(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> tuple[str, ...]:
    """Return sorted tuple of distinct trimmed non-empty matter_type values across cases."""
    return tuple(sorted({c.matter_type.strip() for c in cases if c.matter_type and c.matter_type.strip()}))


def get_match_scores_set(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> set[float]:
    """Return set of distinct match scores across matches."""
    return {m.score for m in matches}


def filter_matches_above_or_equal_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> list[ResolutionMatch]:
    """Filter resolution matches keeping those with score >= min_score."""
    return [m for m in matches if m.score >= min_score]


def count_matches_above_or_equal_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> int:
    """Count resolution matches with score >= min_score."""
    return len(filter_matches_above_or_equal_score(matches, min_score))


def get_case_ids_set(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> set[str]:
    """Return set of trimmed non-empty case_id values across cases."""
    return {c.case_id.strip() for c in cases if c.case_id and c.case_id.strip()}


def get_candidate_institution_id_count_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping of trimmed institution_id to number of candidates with that ID."""
    counts: dict[str, int] = {}
    for c in candidates:
        if c.institution_id and c.institution_id.strip():
            iid = c.institution_id.strip()
            counts[iid] = counts.get(iid, 0) + 1
    return counts


def filter_candidates_by_name_contains(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    substring: str,
) -> list[InstitutionCandidate]:
    """Filter candidates whose name contains the given case-insensitive substring."""
    norm = substring.strip().lower()
    if not norm:
        return []
    return [c for c in candidates if c.name and norm in c.name.lower()]


def has_all_matches_above_or_equal_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> bool:
    """Return True if matches is non-empty and every match has score >= min_score."""
    return bool(matches) and all(m.score >= min_score for m in matches)


def get_distinct_match_reasons_tuple(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> tuple[str, ...]:
    """Return sorted tuple of distinct trimmed non-empty match reasons."""
    return tuple(sorted({m.reason.strip() for m in matches if m.reason and m.reason.strip()}))


def get_case_bureau_ids_set(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> set[str]:
    """Return set of trimmed non-empty bureau_id values across cases."""
    return {c.bureau_id.strip() for c in cases if c.bureau_id and c.bureau_id.strip()}


def filter_cases_by_description_suffix(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    suffix: str,
) -> list[CaseFacts]:
    """Filter cases whose description ends with the given case-insensitive suffix."""
    norm = suffix.strip().lower()
    if not norm:
        return []
    return [c for c in cases if c.description and c.description.strip().lower().endswith(norm)]


def count_cases_with_description_suffix(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    suffix: str,
) -> int:
    """Count cases whose description ends with the given case-insensitive suffix."""
    return len(filter_cases_by_description_suffix(cases, suffix))


def get_match_institution_ids_set(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> set[str]:
    """Return set of trimmed non-empty institution_id values across matches."""
    return {m.institution_id.strip() for m in matches if m.institution_id and m.institution_id.strip()}


def get_candidate_states_set(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> set[str]:
    """Return set of trimmed non-empty candidate state values."""
    return {c.state.strip() for c in candidates if c.state and c.state.strip()}


def get_candidate_districts_set(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> set[str]:
    """Return set of trimmed non-empty candidate district values."""
    return {c.district.strip() for c in candidates if c.district and c.district.strip()}


def has_all_matches_exact(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> bool:
    """Return True if matches is non-empty and every match has reason == 'exact'."""
    return bool(matches) and all(m.reason == "exact" for m in matches)


def filter_matches_below_or_equal_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    max_score: float,
) -> list[ResolutionMatch]:
    """Filter resolution matches keeping those with score <= max_score."""
    return [m for m in matches if m.score <= max_score]


def count_matches_below_or_equal_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    max_score: float,
) -> int:
    """Count resolution matches with score <= max_score."""
    return len(filter_matches_below_or_equal_score(matches, max_score))


def get_case_description_length_map(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> dict[str, int]:
    """Return mapping of case_id to trimmed description character length (0 if None)."""
    return {c.case_id: len(c.description.strip()) if c.description else 0 for c in cases}


def filter_cases_by_description_contains(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    substring: str,
) -> list[CaseFacts]:
    """Filter cases whose description contains the given case-insensitive substring."""
    norm = substring.strip().lower()
    if not norm:
        return []
    return [c for c in cases if c.description and norm in c.description.lower()]


def count_cases_with_description_contains(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    substring: str,
) -> int:
    """Count cases whose description contains the given case-insensitive substring."""
    return len(filter_cases_by_description_contains(cases, substring))


def get_candidate_permanent_ids_normalized_set(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> set[str]:
    """Return set of uppercased trimmed non-empty candidate permanent_id values."""
    return {
        c.permanent_id.strip().upper()
        for c in candidates
        if c.permanent_id and c.permanent_id.strip()
    }


def get_match_reasons_set(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> set[str]:
    """Return set of trimmed non-empty reason values across resolution matches."""
    return {m.reason.strip() for m in matches if m.reason and m.reason.strip()}


def has_any_match_exact(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> bool:
    """Return True if at least one resolution match has reason == 'exact'."""
    return any(m.reason == "exact" for m in matches)


def has_all_candidates_with_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if candidates is non-empty and every candidate has a non-empty state."""
    return bool(candidates) and all(bool(c.state and c.state.strip()) for c in candidates)


def has_all_candidates_with_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if candidates is non-empty and every candidate has a non-empty district."""
    return bool(candidates) and all(bool(c.district and c.district.strip()) for c in candidates)


def get_case_matter_types_set(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> set[str]:
    """Return set of trimmed non-empty matter_type values across cases."""
    return {c.matter_type.strip() for c in cases if c.matter_type and c.matter_type.strip()}


def filter_cases_with_non_empty_description(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[CaseFacts]:
    """Filter cases keeping those with a non-empty trimmed description."""
    return [c for c in cases if c.description and c.description.strip()]


def count_cases_with_non_empty_description(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Count cases that have a non-empty trimmed description."""
    return len(filter_cases_with_non_empty_description(cases))


def get_candidate_ids_set(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> set[str]:
    """Return set of trimmed non-empty institution_id values across candidates."""
    return {
        c.institution_id.strip()
        for c in candidates
        if c.institution_id and c.institution_id.strip()
    }


def get_match_scores_sorted_asc(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> list[float]:
    """Return resolution match scores sorted in ascending order."""
    return sorted(m.score for m in matches)


def get_match_scores_sorted_desc(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> list[float]:
    """Return resolution match scores sorted in descending order."""
    return sorted((m.score for m in matches), reverse=True)


def has_all_candidates_with_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if candidates is non-empty and every candidate has a non-empty permanent_id."""
    return bool(candidates) and all(bool(c.permanent_id and c.permanent_id.strip()) for c in candidates)


def has_any_candidate_with_permanent_id(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if at least one candidate has a non-empty permanent_id."""
    return any(bool(c.permanent_id and c.permanent_id.strip()) for c in candidates)


def get_case_descriptions_non_empty(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[str]:
    """Return list of trimmed non-empty descriptions across cases."""
    return [c.description.strip() for c in cases if c.description and c.description.strip()]


def filter_cases_by_bureau_exact(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_id: str,
) -> list[CaseFacts]:
    """Filter cases matching the exact trimmed bureau_id."""
    target = bureau_id.strip()
    if not target:
        return []
    return [c for c in cases if c.bureau_id == target]


def count_cases_by_bureau_exact(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_id: str,
) -> int:
    """Count cases matching the exact trimmed bureau_id."""
    return len(filter_cases_by_bureau_exact(cases, bureau_id))


def get_candidate_states_sorted(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty candidate state values."""
    return sorted({c.state.strip() for c in candidates if c.state and c.state.strip()})


def get_candidate_districts_sorted(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty candidate district values."""
    return sorted({c.district.strip() for c in candidates if c.district and c.district.strip()})


def get_match_institution_ids_sorted(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty institution_id values across matches."""
    return sorted({m.institution_id.strip() for m in matches if m.institution_id and m.institution_id.strip()})


def has_any_candidate_in_states(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    states: set[str] | list[str] | tuple[str, ...],
) -> bool:
    """Return True if at least one candidate belongs to any of the given states (case-insensitive)."""
    targets = {s.strip().lower() for s in states if s and s.strip()}
    if not targets:
        return False
    return any(c.state and c.state.strip().lower() in targets for c in candidates)


def has_any_candidate_in_districts(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    districts: set[str] | list[str] | tuple[str, ...],
) -> bool:
    """Return True if at least one candidate belongs to any of the given districts (case-insensitive)."""
    targets = {d.strip().lower() for d in districts if d and d.strip()}
    if not targets:
        return False
    return any(c.district and c.district.strip().lower() in targets for c in candidates)


def get_case_ids_sorted(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty case_id values across cases."""
    return sorted({c.case_id.strip() for c in cases if c.case_id and c.case_id.strip()})


def filter_cases_by_bureau_excluding(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_id: str,
) -> list[CaseFacts]:
    """Filter cases excluding those matching the trimmed bureau_id."""
    excluded = bureau_id.strip()
    if not excluded:
        return list(cases)
    return [c for c in cases if c.bureau_id != excluded]


def count_cases_by_bureau_excluding(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_id: str,
) -> int:
    """Count cases not belonging to the trimmed bureau_id."""
    return len(filter_cases_by_bureau_excluding(cases, bureau_id))


def get_candidate_names_sorted(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty candidate name values."""
    return sorted({c.name.strip() for c in candidates if c.name and c.name.strip()})


def get_candidate_permanent_ids_sorted(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty candidate permanent_id values."""
    return sorted({c.permanent_id.strip() for c in candidates if c.permanent_id and c.permanent_id.strip()})


def get_match_reasons_sorted(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty match reason values."""
    return sorted({m.reason.strip() for m in matches if m.reason and m.reason.strip()})


def has_any_candidate_without_state(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if at least one candidate is missing a non-empty state."""
    return any(not (c.state and c.state.strip()) for c in candidates)


def has_any_candidate_without_district(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> bool:
    """Return True if at least one candidate is missing a non-empty district."""
    return any(not (c.district and c.district.strip()) for c in candidates)


def get_case_matter_types_sorted(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty matter_type values across cases."""
    return sorted({c.matter_type.strip() for c in cases if c.matter_type and c.matter_type.strip()})


def filter_cases_by_matter_type_exact(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    matter_type: str,
) -> list[CaseFacts]:
    """Filter cases matching the exact trimmed matter_type."""
    target = matter_type.strip()
    if not target:
        return []
    return [c for c in cases if c.matter_type == target]


def count_cases_by_matter_type_exact(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    matter_type: str,
) -> int:
    """Count cases matching the exact trimmed matter_type."""
    return len(filter_cases_by_matter_type_exact(cases, matter_type))


def get_candidate_institution_ids_sorted(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty institution_id values across candidates."""
    return sorted({c.institution_id.strip() for c in candidates if c.institution_id and c.institution_id.strip()})


def get_match_scores_min_max_tuple(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> tuple[float, float] | None:
    """Return (min_score, max_score) tuple across matches, or None if empty."""
    if not matches:
        return None
    scores = [m.score for m in matches]
    return (min(scores), max(scores))


def has_all_matches_above_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> bool:
    """Return True if matches is non-empty and every match has score > min_score."""
    return bool(matches) and all(m.score > min_score for m in matches)


def has_all_matches_below_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    max_score: float,
) -> bool:
    """Return True if matches is non-empty and every match has score < max_score."""
    return bool(matches) and all(m.score < max_score for m in matches)


def get_case_external_refs_sorted(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty external_refs across cases."""
    return sorted({r.strip() for c in cases for r in c.external_refs if r and r.strip()})


def get_case_bureau_ids_sorted(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[str]:
    """Return sorted list of unique trimmed non-empty bureau_id values across cases."""
    return sorted({c.bureau_id.strip() for c in cases if c.bureau_id and c.bureau_id.strip()})


def filter_cases_by_matter_type_excluding(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    matter_type: str,
) -> list[CaseFacts]:
    """Filter cases excluding those matching the trimmed matter_type."""
    excluded = matter_type.strip()
    if not excluded:
        return list(cases)
    return [c for c in cases if c.matter_type != excluded]


def count_cases_by_matter_type_excluding(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    matter_type: str,
) -> int:
    """Count cases not matching the trimmed matter_type."""
    return len(filter_cases_by_matter_type_excluding(cases, matter_type))


def get_candidate_states_count_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping of trimmed non-empty candidate state to candidate count."""
    counts: dict[str, int] = {}
    for c in candidates:
        if c.state and c.state.strip():
            key = c.state.strip()
            counts[key] = counts.get(key, 0) + 1
    return counts


def get_candidate_districts_count_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping of trimmed non-empty candidate district to candidate count."""
    counts: dict[str, int] = {}
    for c in candidates:
        if c.district and c.district.strip():
            key = c.district.strip()
            counts[key] = counts.get(key, 0) + 1
    return counts


def get_match_scores_average(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> float:
    """Return arithmetic mean of match scores, or 0.0 when matches is empty."""
    if not matches:
        return 0.0
    return sum(m.score for m in matches) / len(matches)


def has_any_match_below_or_equal_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    max_score: float,
) -> bool:
    """Return True if at least one resolution match has score <= max_score."""
    return any(m.score <= max_score for m in matches)


def has_any_match_above_or_equal_score(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> bool:
    """Return True if at least one resolution match has score >= min_score."""
    return any(m.score >= min_score for m in matches)


def get_case_received_dates_sorted(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[dt.date]:
    """Return sorted list of unique received_at dates across cases."""
    return sorted({c.received_at.date() for c in cases})


def filter_cases_by_case_ids_excluding(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    excluded_ids: set[str] | list[str] | tuple[str, ...],
) -> list[CaseFacts]:
    """Filter cases excluding those whose case_id is in excluded_ids."""
    targets = {cid.strip() for cid in excluded_ids if cid and cid.strip()}
    if not targets:
        return list(cases)
    return [c for c in cases if c.case_id not in targets]


def count_cases_by_case_ids_excluding(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    excluded_ids: set[str] | list[str] | tuple[str, ...],
) -> int:
    """Count cases whose case_id is not in excluded_ids."""
    return len(filter_cases_by_case_ids_excluding(cases, excluded_ids))


def get_candidate_name_length_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping of institution_id to trimmed name character length."""
    return {c.institution_id: len(c.name.strip()) if c.name else 0 for c in candidates}


def filter_candidates_by_state_exact(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    state: str,
) -> list[InstitutionCandidate]:
    """Filter candidates matching the exact trimmed state."""
    target = state.strip()
    if not target:
        return []
    return [c for c in candidates if c.state == target]


def count_candidates_by_state_exact(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    state: str,
) -> int:
    """Count candidates matching the exact trimmed state."""
    return len(filter_candidates_by_state_exact(candidates, state))


def filter_candidates_by_district_exact(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    district: str,
) -> list[InstitutionCandidate]:
    """Filter candidates matching the exact trimmed district."""
    target = district.strip()
    if not target:
        return []
    return [c for c in candidates if c.district == target]


def count_candidates_by_district_exact(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
    district: str,
) -> int:
    """Count candidates matching the exact trimmed district."""
    return len(filter_candidates_by_district_exact(candidates, district))


def get_match_scores_rounded_tuple(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    digits: int = 2,
) -> tuple[float, ...]:
    """Return tuple of resolution match scores rounded to the specified decimal digits."""
    return tuple(round(m.score, digits) for m in matches)


def get_case_external_refs_count_map(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> dict[str, int]:
    """Return mapping of case_id to number of external references on that case."""
    return {c.case_id: len(c.external_refs) for c in cases}


def get_case_bureau_ids_count_map(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> dict[str, int]:
    """Return mapping of trimmed non-empty bureau_id to case count."""
    counts: dict[str, int] = {}
    for c in cases:
        if c.bureau_id and c.bureau_id.strip():
            key = c.bureau_id.strip()
            counts[key] = counts.get(key, 0) + 1
    return counts


def get_candidate_states_length_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping of institution_id to trimmed state character length (0 if missing)."""
    return {c.institution_id: len(c.state.strip()) if c.state else 0 for c in candidates}


def get_candidate_districts_length_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping of institution_id to trimmed district character length (0 if missing)."""
    return {c.institution_id: len(c.district.strip()) if c.district else 0 for c in candidates}


def filter_matches_by_reason_exact(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    reason: str,
) -> list[ResolutionMatch]:
    """Filter resolution matches matching the exact trimmed reason."""
    target = reason.strip()
    if not target:
        return []
    return [m for m in matches if m.reason == target]


def count_matches_by_reason_exact(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    reason: str,
) -> int:
    """Count resolution matches matching the exact trimmed reason."""
    return len(filter_matches_by_reason_exact(matches, reason))


def filter_matches_by_reason_excluding(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    reason: str,
) -> list[ResolutionMatch]:
    """Filter resolution matches excluding those matching the trimmed reason."""
    excluded = reason.strip()
    if not excluded:
        return list(matches)
    return [m for m in matches if m.reason != excluded]


def count_matches_by_reason_excluding(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    reason: str,
) -> int:
    """Count resolution matches not matching the trimmed reason."""
    return len(filter_matches_by_reason_excluding(matches, reason))


def get_case_matter_types_count_map(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> dict[str, int]:
    """Return mapping of trimmed non-empty matter_type to case count."""
    counts: dict[str, int] = {}
    for c in cases:
        if c.matter_type and c.matter_type.strip():
            key = c.matter_type.strip()
            counts[key] = counts.get(key, 0) + 1
    return counts


def get_case_external_refs_flat_list(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> list[str]:
    """Return flattened list of trimmed non-empty external references across cases preserving order."""
    return [r.strip() for c in cases for r in c.external_refs if r and r.strip()]


def get_candidate_permanent_ids_length_map(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> dict[str, int]:
    """Return mapping of institution_id to trimmed permanent_id character length (0 if missing)."""
    return {c.institution_id: len(c.permanent_id.strip()) if c.permanent_id else 0 for c in candidates}


def filter_matches_by_min_score_exclusive(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> list[ResolutionMatch]:
    """Filter resolution matches keeping those with score strictly greater than min_score."""
    return [m for m in matches if m.score > min_score]


def count_matches_by_min_score_exclusive(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    min_score: float,
) -> int:
    """Count resolution matches with score strictly greater than min_score."""
    return len(filter_matches_by_min_score_exclusive(matches, min_score))


def filter_matches_by_max_score_exclusive(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    max_score: float,
) -> list[ResolutionMatch]:
    """Filter resolution matches keeping those with score strictly less than max_score."""
    return [m for m in matches if m.score < max_score]


def count_matches_by_max_score_exclusive(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    max_score: float,
) -> int:
    """Count resolution matches with score strictly less than max_score."""
    return len(filter_matches_by_max_score_exclusive(matches, max_score))


def get_case_external_refs_unique_count_map(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> dict[str, int]:
    """Return mapping of case_id to count of unique trimmed non-empty external references."""
    return {
        c.case_id: len({r.strip() for r in c.external_refs if r and r.strip()})
        for c in cases
    }


def has_any_case_with_matter_type(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    matter_type: str,
) -> bool:
    """Return True if at least one case matches the trimmed matter_type."""
    target = matter_type.strip()
    if not target:
        return False
    return any(c.matter_type == target for c in cases)


def has_any_case_with_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_id: str,
) -> bool:
    """Return True if at least one case matches the trimmed bureau_id."""
    target = bureau_id.strip()
    if not target:
        return False
    return any(c.bureau_id == target for c in cases)


def get_candidate_states_unique_count(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Return count of unique trimmed non-empty candidate state values."""
    return len({c.state.strip() for c in candidates if c.state and c.state.strip()})


def get_candidate_districts_unique_count(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Return count of unique trimmed non-empty candidate district values."""
    return len({c.district.strip() for c in candidates if c.district and c.district.strip()})


def get_match_reasons_count_map(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> dict[str, int]:
    """Return mapping of trimmed non-empty match reason to match count."""
    counts: dict[str, int] = {}
    for m in matches:
        if m.reason and m.reason.strip():
            key = m.reason.strip()
            counts[key] = counts.get(key, 0) + 1
    return counts


def has_any_match_with_reason(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    reason: str,
) -> bool:
    """Return True if at least one resolution match matches the trimmed reason."""
    target = reason.strip()
    if not target:
        return False
    return any(m.reason == target for m in matches)


def has_all_matches_with_reason(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
    reason: str,
) -> bool:
    """Return True if matches is non-empty and every match has the trimmed reason."""
    target = reason.strip()
    if not target or not matches:
        return False
    return all(m.reason == target for m in matches)


def get_case_matter_types_unique_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Return count of unique trimmed non-empty matter_type values across cases."""
    return len({c.matter_type.strip() for c in cases if c.matter_type and c.matter_type.strip()})


def get_case_bureau_ids_unique_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Return count of unique trimmed non-empty bureau_id values across cases."""
    return len({c.bureau_id.strip() for c in cases if c.bureau_id and c.bureau_id.strip()})


def get_case_ids_unique_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Return count of unique trimmed non-empty case_id values across cases."""
    return len({c.case_id.strip() for c in cases if c.case_id and c.case_id.strip()})


def get_candidate_names_unique_count(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Return count of unique trimmed non-empty candidate name values."""
    return len({c.name.strip() for c in candidates if c.name and c.name.strip()})


def get_candidate_permanent_ids_unique_count(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Return count of unique trimmed non-empty candidate permanent_id values."""
    return len({c.permanent_id.strip() for c in candidates if c.permanent_id and c.permanent_id.strip()})


def get_candidate_institution_ids_unique_count(
    candidates: list[InstitutionCandidate] | tuple[InstitutionCandidate, ...],
) -> int:
    """Return count of unique trimmed non-empty institution_id values across candidates."""
    return len({c.institution_id.strip() for c in candidates if c.institution_id and c.institution_id.strip()})


def get_match_institution_ids_unique_count(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> int:
    """Return count of unique trimmed non-empty institution_id values across matches."""
    return len({m.institution_id.strip() for m in matches if m.institution_id and m.institution_id.strip()})


def get_match_reasons_unique_count(
    matches: list[ResolutionMatch] | tuple[ResolutionMatch, ...],
) -> int:
    """Return count of unique trimmed non-empty match reason values."""
    return len({m.reason.strip() for m in matches if m.reason and m.reason.strip()})


def get_case_external_refs_total_count(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
) -> int:
    """Return total count of non-empty trimmed external references across all cases."""
    return sum(1 for c in cases for r in c.external_refs if r and r.strip())


def has_all_cases_with_matter_type(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    matter_type: str,
) -> bool:
    """Return True if cases is non-empty and every case matches the trimmed matter_type."""
    target = matter_type.strip()
    if not target or not cases:
        return False
    return all(c.matter_type == target for c in cases)


def has_all_cases_with_bureau(
    cases: list[CaseFacts] | tuple[CaseFacts, ...],
    bureau_id: str,
) -> bool:
    """Return True if cases is non-empty and every case matches the trimmed bureau_id."""
    target = bureau_id.strip()
    if not target or not cases:
        return False
    return all(c.bureau_id == target for c in cases)
