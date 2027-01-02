import datetime as dt

from rules.overlap import (
    CaseFacts,
    InstitutionCandidate,
    ResolutionMatch,
    calculate_days_between_cases,
    calculate_time_proximity_score,
    calculate_token_jaccard,
    count_cases_by_bureau,
    count_cases_by_bureau_ids,
    count_cases_by_matter_type,
    count_cases_received_after,
    count_cases_received_before,
    count_cases_received_between_dates,
    count_cases_received_on_date,
    count_cases_with_bureau,
    count_cases_with_description,
    count_cases_with_empty_external_refs,
    count_cases_with_external_refs,
    count_cases_with_matter_type,
    count_cases_with_multiple_external_refs,
    count_cases_with_single_external_ref,
    count_cases_without_bureau,
    count_cases_without_description,
    count_distinct_bureaus,
    count_exact_matches,
    count_matches_above_score,
    count_matches_below_score,
    count_matches_for_institution,
    count_matches_with_reason,
    count_matches_with_score_equal,
    count_matches_within_score_range,
    count_candidates_by_district,
    count_candidates_by_state,
    count_candidates_with_district,
    count_candidates_with_permanent_id,
    count_candidates_with_state,
    count_candidates_with_state_and_district,
    count_candidates_without_permanent_id,
    count_shared_references,
    count_total_external_refs,
    count_unique_institutions_in_matches,
    create_case_facts,
    filter_candidates_by_min_score,
    has_all_cases_with_bureau,
    has_all_cases_with_matter_type,
    get_case_external_refs_total_count,
    get_match_reasons_unique_count,
    get_match_institution_ids_unique_count,
    get_candidate_institution_ids_unique_count,
    get_candidate_permanent_ids_unique_count,
    get_candidate_names_unique_count,
    get_case_ids_unique_count,
    get_case_bureau_ids_unique_count,
    get_case_matter_types_unique_count,
    has_all_matches_with_reason,
    has_any_match_with_reason,
    get_match_reasons_count_map,
    get_candidate_districts_unique_count,
    get_candidate_states_unique_count,
    has_any_case_with_bureau,
    has_any_case_with_matter_type,
    get_case_external_refs_unique_count_map,
    count_matches_by_max_score_exclusive,
    filter_matches_by_max_score_exclusive,
    count_matches_by_min_score_exclusive,
    filter_matches_by_min_score_exclusive,
    get_candidate_permanent_ids_length_map,
    get_case_external_refs_flat_list,
    get_case_matter_types_count_map,
    count_matches_by_reason_excluding,
    filter_matches_by_reason_excluding,
    count_matches_by_reason_exact,
    filter_matches_by_reason_exact,
    get_candidate_districts_length_map,
    get_candidate_states_length_map,
    get_case_bureau_ids_count_map,
    get_case_external_refs_count_map,
    get_match_scores_rounded_tuple,
    count_candidates_by_district_exact,
    filter_candidates_by_district_exact,
    count_candidates_by_state_exact,
    filter_candidates_by_state_exact,
    get_candidate_name_length_map,
    count_cases_by_case_ids_excluding,
    filter_cases_by_case_ids_excluding,
    get_case_received_dates_sorted,
    has_any_match_above_or_equal_score,
    has_any_match_below_or_equal_score,
    get_match_scores_average,
    get_candidate_districts_count_map,
    get_candidate_states_count_map,
    count_cases_by_matter_type_excluding,
    filter_cases_by_matter_type_excluding,
    get_case_bureau_ids_sorted,
    get_case_external_refs_sorted,
    has_all_matches_below_score,
    has_all_matches_above_score,
    get_match_scores_min_max_tuple,
    get_candidate_institution_ids_sorted,
    count_cases_by_matter_type_exact,
    filter_cases_by_matter_type_exact,
    get_case_matter_types_sorted,
    has_any_candidate_without_district,
    has_any_candidate_without_state,
    get_match_reasons_sorted,
    get_candidate_permanent_ids_sorted,
    get_candidate_names_sorted,
    count_cases_by_bureau_excluding,
    filter_cases_by_bureau_excluding,
    get_case_ids_sorted,
    has_any_candidate_in_districts,
    has_any_candidate_in_states,
    get_match_institution_ids_sorted,
    get_candidate_districts_sorted,
    get_candidate_states_sorted,
    count_cases_by_bureau_exact,
    filter_cases_by_bureau_exact,
    get_case_descriptions_non_empty,
    has_any_candidate_with_permanent_id,
    has_all_candidates_with_permanent_id,
    get_match_scores_sorted_desc,
    get_match_scores_sorted_asc,
    get_candidate_ids_set,
    count_cases_with_non_empty_description,
    filter_cases_with_non_empty_description,
    get_case_matter_types_set,
    has_all_candidates_with_district,
    has_all_candidates_with_state,
    has_any_match_exact,
    get_match_reasons_set,
    get_candidate_permanent_ids_normalized_set,
    count_cases_with_description_contains,
    filter_cases_by_description_contains,
    get_case_description_length_map,
    count_matches_below_or_equal_score,
    filter_matches_below_or_equal_score,
    has_all_matches_exact,
    get_candidate_districts_set,
    get_candidate_states_set,
    get_match_institution_ids_set,
    count_cases_with_description_suffix,
    filter_cases_by_description_suffix,
    get_case_bureau_ids_set,
    get_distinct_match_reasons_tuple,
    has_all_matches_above_or_equal_score,
    filter_candidates_by_name_contains,
    get_candidate_institution_id_count_map,
    get_case_ids_set,
    count_matches_above_or_equal_score,
    filter_matches_above_or_equal_score,
    get_match_scores_set,
    get_distinct_case_matter_types_tuple,
    has_all_cases_bureau,
    filter_candidates_by_district_prefix,
    get_candidate_permanent_id_count_map,
    count_cases_with_description_prefix,
    filter_candidates_by_state_prefix,
    filter_matches_by_institution_ids,
    get_candidate_names_set,
    get_case_external_ref_count_map,
    has_all_candidates_district,
    has_all_candidates_permanent_id,
    has_all_candidates_state,
    filter_candidates_by_name_prefix,
    filter_candidates_by_name_substring,
    filter_candidates_by_name_suffix,
    filter_candidates_by_permanent_id,
    filter_candidates_by_permanent_ids,
    filter_candidates_by_district,
    filter_candidates_by_districts,
    filter_candidates_by_institution_ids,
    filter_candidates_by_state,
    filter_candidates_by_states,
    filter_candidates_with_district,
    filter_candidates_without_district,
    filter_candidates_with_permanent_id,
    filter_candidates_with_state,
    filter_candidates_with_state_and_district,
    filter_candidates_without_state,
    filter_candidates_without_permanent_id,
    filter_cases_by_bureau,
    filter_cases_by_bureau_ids,
    filter_cases_by_bureau_prefix,
    filter_cases_by_case_id_prefix,
    filter_cases_by_case_ids,
    filter_cases_by_date_range,
    filter_cases_by_description_keyword,
    filter_cases_by_description_prefix,
    filter_cases_by_external_ref,
    filter_cases_by_matter_type,
    filter_cases_by_matter_types,
    filter_cases_by_max_external_refs,
    filter_cases_by_min_external_refs,
    filter_cases_by_received_after,
    filter_cases_by_received_before,
    filter_cases_excluding_bureau,
    filter_cases_excluding_case_ids,
    filter_cases_with_bureau,
    filter_cases_without_bureau,
    filter_cases_with_description,
    filter_cases_with_external_refs,
    filter_cases_with_single_external_ref,
    filter_cases_without_description,
    filter_matches_above_score,
    filter_matches_below_score,
    filter_matches_by_institution_id,
    filter_matches_excluding_institution,
    filter_matches_excluding_institution_ids,
    filter_matches_by_min_score,
    filter_matches_by_reason,
    filter_matches_within_score_range,
    format_case_reference_summary,
    format_overlap_summary,
    get_all_category_names,
    get_all_external_refs,
    get_average_external_refs_per_case,
    get_average_resolution_score,
    get_candidate_by_id,
    get_candidate_by_institution_id,
    get_candidate_by_name,
    get_candidate_by_permanent_id,
    get_candidate_count_by_district_map,
    get_candidate_count_by_state_map,
    get_candidate_districts,
    get_candidate_ids,
    get_candidate_institution_id_set,
    get_candidate_institution_ids,
    get_candidate_institution_names,
    get_candidate_names,
    get_candidate_permanent_id_set,
    get_candidate_permanent_ids,
    get_candidate_names_by_district,
    get_candidate_names_by_state,
    get_candidate_states,
    get_candidates_count,
    get_case_age_days,
    get_case_bureau_ids,
    get_case_descriptions,
    get_case_by_id,
    get_case_count_by_bureau_map,
    get_case_count_by_matter_type_map,
    get_case_date_span_days,
    get_case_ids,
    get_case_matter_types,
    get_cases_count,
    get_cases_received_between_dates,
    get_cases_received_on_date,
    get_cases_with_multiple_external_refs,
    get_cases_without_external_refs,
    get_compatible_categories,
    get_default_weights,
    get_distinct_bureau_ids_count,
    get_distinct_candidate_permanent_ids,
    get_distinct_case_bureaus,
    get_distinct_case_dates,
    get_distinct_districts_count,
    get_distinct_external_refs_count,
    get_distinct_match_institution_ids,
    get_distinct_matter_types_count,
    get_distinct_states_count,
    get_earliest_case_date,
    get_earliest_case_receipt_time,
    get_external_references_count,
    get_external_refs_by_case_id,
    get_latest_case_date,
    get_latest_case_receipt_time,
    get_highest_scoring_match,
    get_lowest_scoring_match,
    get_match_institution_ids,
    get_match_count_by_reason,
    get_match_reasons,
    get_match_score_spread,
    get_match_scores,
    get_match_scores_rounded,
    get_matches_above_threshold_count,
    get_matches_count,
    get_max_external_refs_count,
    get_max_match_score,
    get_min_external_refs_count,
    get_min_match_score,
    get_matches_for_institution_ids,
    get_matches_score_sum,
    get_median_resolution_score,
    get_resolution_score_range,
    get_unique_bureau_ids,
    get_unique_candidate_names,
    get_unique_case_ids,
    get_unique_case_matter_types,
    get_unique_match_reasons,
    is_all_cases_same_bureau,
    is_all_cases_same_matter_type,
    is_all_matches_above_score,
    has_all_cases_description,
    has_all_cases_external_refs,
    has_any_case_with_description,
    has_any_case_with_external_refs,
    has_any_case_without_bureau,
    has_any_candidate_with_district,
    has_any_candidate_with_state,
    has_any_candidate_without_permanent_id,
    has_any_candidates,
    has_any_cases,
    has_any_exact_match,
    has_any_high_confidence_match,
    has_any_match_for_institution,
    has_any_matches,
    has_candidate_in_district,
    has_candidate_in_state,
    has_candidate_with_institution_id,
    has_candidate_with_permanent_id,
    is_high_confidence_match,
    is_score_within_range,
    sort_candidates_by_name_asc,
    sort_candidates_by_name_desc,
    sort_cases_by_received_at_asc,
    sort_cases_by_received_at_desc,
    sort_matches_by_score_asc,
    sort_matches_by_score_desc,
    get_highest_scoring_candidate,
    get_known_abbreviations,
    get_matter_type,
    get_overlap_config_version,
    get_overlap_reason_codes,
    get_shared_references,
    get_top_candidate,
    get_top_candidate_score,
    get_top_n_candidates,
    get_top_n_matches,
    get_total_description_length,
    get_total_external_refs_by_bureau,
    get_unique_matter_types,
    has_any_overlap_reasons,
    has_any_shared_external_reference,
    has_case_id,
    has_case_with_external_ref,
    has_case_with_matter_type,
    has_description,
    has_distinct_bureau_pair,
    has_duplicate_case_ids,
    has_duplicate_external_refs_in_case,
    has_duplicate_institution_ids,
    has_exact_match_for_institution,
    has_match_above_score,
    has_match_below_score,
    has_matching_district_and_state,
    has_matching_permanent_id,
    has_matching_receipt_year,
    has_overlap_reason,
    is_category_compatible,
    is_case_within_window,
    is_cross_bureau_pair,
    is_cross_state_institution_pair,
    is_empty_external_references,
    is_empty_or_whitespace,
    is_exact_resolution_match,
    is_high_overlap,
    is_info_overlap,
    is_institution_candidate_active,
    is_potential_overlap,
    is_recent_case,
    is_resolution_matched,
    is_same_bureau,
    is_same_receipt_month,
    is_valid_matter_category,
    is_valid_resolution_status,
    normalize_external_reference,
    normalize_institution_text,
    resolve_institution,
    score_pair,
    tokenize_normalized_text,
)

NOW = dt.datetime(2026, 10, 29, tzinfo=dt.UTC)


def _case(case_id, bureau_id, matter_type="student_faculty_stakeholder_complaint", refs=(), desc=None, days_ago=0):
    return CaseFacts(
        case_id=case_id,
        bureau_id=bureau_id,
        matter_type=matter_type,
        external_refs=tuple(refs),
        description=desc,
        received_at=NOW - dt.timedelta(days=days_ago),
    )


def test_normalize_expands_abbreviations_and_drops_stopwords():
    assert normalize_institution_text("The Govt Engg College of Pune") == "government engineering college pune"


def test_same_institution_different_wording_is_flagged_r4():
    """R4: 'complaints on the same institution... even if descriptions or
    references differ' — different free text, no shared reference, still
    produces a non-info-floor result once bureaus differ and categories
    are related."""
    a = _case("a", "bureau-rb", desc="Student alleges faculty misconduct during practicals")
    b = _case("b", "bureau-pgrc", desc="Complaint about professor behaviour in lab sessions", days_ago=2)
    result = score_pair(a, b)
    assert result.level in ("potential", "high")
    assert any(r.code == "different_bureau" for r in result.reasons)


def test_different_institution_pairs_are_never_scored_a_negative():
    """Stage 0/1's hard gate means this function is never even called for
    a cross-institution pair — this test documents that the gate lives
    in the caller (app/services/overlap.py's candidate fetch), not here,
    by asserting the pure function has no institution_id parameter at
    all to accidentally bypass."""
    import inspect

    sig = inspect.signature(score_pair)
    assert "institution_id" not in sig.parameters


def test_shared_reference_forces_high_regardless_of_score():
    a = _case("a", "bureau-rb", refs=["LTR/2026/001"], days_ago=400)
    b = _case("b", "bureau-pgrc", refs=["LTR/2026/001"], days_ago=0)
    result = score_pair(a, b)
    assert result.level == "high"
    assert any(r.code == "shared_reference" for r in result.reasons)


def test_same_bureau_same_category_no_shared_evidence_stays_info():
    a = _case("a", "bureau-rb", days_ago=200)
    b = _case("b", "bureau-rb", days_ago=0)
    result = score_pair(a, b)
    assert result.level == "info"
    assert result.signals["different_bureau"] is False


def test_time_proximity_decays_to_zero_outside_window():
    a = _case("a", "bureau-rb", days_ago=0)
    b = _case("b", "bureau-pgrc", days_ago=365)
    result = score_pair(a, b)
    assert result.signals["time_proximity"] == 0.0


def test_result_is_versioned_and_json_safe_reasons():
    a = _case("a", "bureau-rb")
    b = _case("b", "bureau-pgrc", days_ago=1)
    result = score_pair(a, b)
    assert result.config_version == "overlap-v1"
    assert all(isinstance(r.text, str) for r in result.reasons)


def test_resolve_institution_exact_permanent_id_wins_outright():
    candidates = [InstitutionCandidate("inst-1", "Example College", permanent_id="1-800000001")]
    result = resolve_institution(
        permanent_id="1-800000001", free_text_name=None, state=None, district=None, candidates=candidates
    )
    assert result.status == "matched"
    assert result.match.institution_id == "inst-1"
    assert result.match.reason == "exact_permanent_id"


def test_resolve_institution_clear_winner_matches():
    candidates = [
        InstitutionCandidate("inst-1", "Sandbox Institute of Technology", state="TN"),
        InstitutionCandidate("inst-2", "Completely Different Polytechnic", state="TN"),
    ]
    result = resolve_institution(
        permanent_id=None,
        free_text_name="Sandbox Inst of Tech",
        state="TN",
        district=None,
        candidates=candidates,
    )
    assert result.status == "matched"
    assert result.match.institution_id == "inst-1"


def test_resolve_institution_never_guesses_when_ambiguous():
    """R4/Section 8.1: two near-identical names, neither clears the
    margin — must come back unresolved, not pick one."""
    candidates = [
        InstitutionCandidate("inst-1", "Sandbox Institute of Technology"),
        InstitutionCandidate("inst-2", "Sandbox Institute of Technologies"),
    ]
    result = resolve_institution(
        permanent_id=None, free_text_name="Sandbox Institute of Technology", state=None, district=None, candidates=candidates
    )
    assert result.status == "unresolved"
    assert result.match is None
    assert len(result.candidates) == 2


def test_resolve_institution_blocks_by_state_before_scoring():
    candidates = [
        InstitutionCandidate("inst-1", "Example Institute of Technology", state="TN"),
        InstitutionCandidate("inst-2", "Example Institute of Technology", state="KA"),
    ]
    result = resolve_institution(
        permanent_id=None, free_text_name="Example Institute of Technology", state="KA", district=None, candidates=candidates
    )
    assert result.status == "matched"
    assert result.match.institution_id == "inst-2"


def test_resolve_institution_no_candidates_is_unresolved_not_an_error():
    result = resolve_institution(permanent_id=None, free_text_name="Nobody College", state=None, district=None, candidates=[])
    assert result.status == "unresolved"


def test_overlap_level_predicates():
    high_case = score_pair(_case("c1", "bureau-rb", refs=["LTR/2026/001"]), _case("c2", "bureau-pgrc", refs=["LTR/2026/001"]))
    assert is_high_overlap(high_case) is True
    assert is_potential_overlap(high_case) is False
    assert is_info_overlap(high_case) is False

    info_case = score_pair(_case("c3", "bureau-rb", days_ago=200), _case("c4", "bureau-rb", days_ago=0))
    assert is_high_overlap(info_case) is False
    assert is_potential_overlap(info_case) is False
    assert is_info_overlap(info_case) is True


def test_format_overlap_summary():
    high_case = score_pair(_case("c1", "bureau-rb", refs=["LTR/2026/001"]), _case("c2", "bureau-pgrc", refs=["LTR/2026/001"]))
    summary = format_overlap_summary(high_case)
    assert "HIGH" in summary
    assert "Both cases cite the same reference number" in summary


def test_category_compatibility_helpers():
    assert is_category_compatible("court_case", "court_case") is True
    assert is_category_compatible("court_case", "parliament_question") is True
    compat = get_compatible_categories("court_case")
    assert "parliament_question" in compat
    assert "rti" in compat


def test_overlap_config_and_weights_helpers():
    assert get_overlap_config_version() == "overlap-v1"
    weights = get_default_weights()
    assert weights.shared_reference == 40
    assert weights.different_bureau == 15


def test_time_proximity_and_shared_references_helpers():
    t1 = dt.datetime(2026, 1, 1, tzinfo=dt.UTC)
    t2 = dt.datetime(2026, 1, 10, tzinfo=dt.UTC)
    t3 = dt.datetime(2026, 6, 1, tzinfo=dt.UTC)

    prox = calculate_time_proximity_score(t1, t2, window_days=90)
    assert 0.8 < prox < 1.0
    assert calculate_time_proximity_score(t1, t3, window_days=90) == 0.0

    shared = get_shared_references(["REF-1", "REF-2"], ["REF-2", "REF-3"])
    assert shared == ["REF-2"]
    assert get_shared_references([], ["REF-1"]) == []


def test_create_case_facts_factory():
    facts = create_case_facts("case-100", bureau_id="b-1", external_refs=["REF-100"])
    assert facts.case_id == "case-100"
    assert facts.bureau_id == "b-1"
    assert facts.external_refs == ("REF-100",)
    assert facts.matter_type == "student_faculty_stakeholder_complaint"







def test_overlap_reason_inspection_helpers():
    pair = score_pair(_case("c1", "bureau-rb", refs=["REF-123"]), _case("c2", "bureau-pgrc", refs=["REF-123"]))
    codes = get_overlap_reason_codes(pair)
    assert "shared_reference" in codes
    assert has_overlap_reason(pair, "shared_reference") is True
    assert has_overlap_reason(pair, "non_existent_code") is False


def test_get_known_abbreviations():
    abbrevs = get_known_abbreviations()
    assert abbrevs["engg"] == "engineering"
    assert abbrevs["inst"] == "institute"
    assert abbrevs["coll"] == "college"


def test_filter_candidates_by_min_score():
    candidates = [
        ResolutionMatch("inst-1", 95.0, "name_similarity"),
        ResolutionMatch("inst-2", 80.0, "name_similarity"),
        ResolutionMatch("inst-3", 60.0, "name_similarity"),
    ]
    filtered = filter_candidates_by_min_score(candidates, 80.0)
    assert len(filtered) == 2
    assert [c.institution_id for c in filtered] == ["inst-1", "inst-2"]


def test_is_resolution_matched_predicate():
    candidates = [InstitutionCandidate("inst-1", "Govt Engg College", permanent_id="1-800000001")]
    matched = resolve_institution(
        permanent_id="1-800000001", free_text_name=None, state=None, district=None, candidates=candidates
    )
    assert is_resolution_matched(matched) is True

    unresolved = resolve_institution(
        permanent_id=None, free_text_name="Unknown", state=None, district=None, candidates=[]
    )
    assert is_resolution_matched(unresolved) is False


def test_get_top_candidate_helper():
    candidates = [
        InstitutionCandidate("inst-1", "Sandbox Institute of Technology"),
        InstitutionCandidate("inst-2", "Completely Different Polytechnic"),
    ]
    matched = resolve_institution(
        permanent_id=None,
        free_text_name="Sandbox Institute of Technology",
        state=None,
        district=None,
        candidates=candidates,
    )
    top = get_top_candidate(matched)
    assert top is not None
    assert top.institution_id == "inst-1"


def test_tokenize_normalized_text():
    tokens = tokenize_normalized_text("Govt. Engineering College, Pune (MH)")
    assert "govt" in tokens
    assert "engineering" in tokens
    assert "pune" in tokens


def test_calculate_token_jaccard():
    a = ["engineering", "college", "pune"]
    b = ["engineering", "technology", "pune"]
    sim = calculate_token_jaccard(a, b)
    assert 0.0 < sim < 1.0
    assert calculate_token_jaccard([], []) == 1.0
    assert calculate_token_jaccard(["a"], ["a"]) == 1.0


def test_is_cross_bureau_pair():
    c1 = _case("c1", "bureau-approval")
    c2 = _case("c2", "bureau-grievance")
    c3 = _case("c3", "bureau-approval")
    c_none = _case("c4", None)

    assert is_cross_bureau_pair(c1, c2) is True
    assert is_cross_bureau_pair(c1, c3) is False
    assert is_cross_bureau_pair(c1, c_none) is False
    assert is_cross_bureau_pair(c_none, c_none) is False


def test_get_all_category_names():
    names = get_all_category_names()
    assert isinstance(names, tuple)
    assert "court_case" in names
    assert "ragging" in names
    assert "norm_violation" in names
    assert "student_faculty_stakeholder_complaint" in names
    # Must be sorted alphabetically
    assert list(names) == sorted(names)


def test_normalize_external_reference():
    assert normalize_external_reference("  aicte/2026/001  ") == "AICTE/2026/001"
    assert normalize_external_reference("cpgrams-998877") == "CPGRAMS-998877"
    assert normalize_external_reference("") == ""


def test_has_matching_permanent_id():
    c1 = InstitutionCandidate("i1", "Inst 1", permanent_id="1-1234567")
    c2 = InstitutionCandidate("i2", "Inst 2", permanent_id=" 1-1234567 ")
    c3 = InstitutionCandidate("i3", "Inst 3", permanent_id="1-9999999")
    c_none = InstitutionCandidate("i4", "Inst 4", permanent_id=None)

    assert has_matching_permanent_id(c1, c2) is True
    assert has_matching_permanent_id(c1, c3) is False
    assert has_matching_permanent_id(c1, c_none) is False
    assert has_matching_permanent_id(c_none, c_none) is False


def test_get_top_n_candidates():
    candidates = [
        InstitutionCandidate("inst-1", "Sandbox Institute of Technology"),
        InstitutionCandidate("inst-2", "State Engineering College"),
        InstitutionCandidate("inst-3", "Polytechnic Institute"),
    ]
    matched = resolve_institution(
        permanent_id=None,
        free_text_name="Engineering College",
        state=None,
        district=None,
        candidates=candidates,
    )
    top2 = get_top_n_candidates(matched, n=2)
    assert len(top2) <= 2
    assert isinstance(top2, list)


def test_has_matching_district_and_state():
    c1 = InstitutionCandidate("i1", "Inst 1", state="Maharashtra", district="Pune")
    c2 = InstitutionCandidate("i2", "Inst 2", state="maharashtra", district="pune")
    c3 = InstitutionCandidate("i3", "Inst 3", state="Maharashtra", district="Mumbai")
    c_none = InstitutionCandidate("i4", "Inst 4", state=None, district="Pune")

    assert has_matching_district_and_state(c1, c2) is True
    assert has_matching_district_and_state(c1, c3) is False
    assert has_matching_district_and_state(c1, c_none) is False


def test_is_recent_case():
    case_recent = _case("c1", "b1", days_ago=5)
    case_old = _case("c2", "b1", days_ago=45)

    assert is_recent_case(case_recent, days_threshold=30, now=NOW) is True
    assert is_recent_case(case_old, days_threshold=30, now=NOW) is False


def test_is_valid_matter_category():
    assert is_valid_matter_category("court_case") is True
    assert is_valid_matter_category("ragging") is True
    assert is_valid_matter_category("cpgrams_grievance") is True
    assert is_valid_matter_category("completely_unknown_category") is False
    assert is_valid_matter_category("") is False


def test_get_candidate_by_id():
    candidates = [
        InstitutionCandidate("inst-1", "Sandbox Institute of Technology"),
        InstitutionCandidate("inst-2", "State Engineering College"),
    ]
    matched = resolve_institution(
        permanent_id=None,
        free_text_name="Engineering College",
        state=None,
        district=None,
        candidates=candidates,
    )
    found = get_candidate_by_id(matched, "inst-2")
    assert found is not None
    assert found.institution_id == "inst-2"

    not_found = get_candidate_by_id(matched, "inst-nonexistent")
    assert not_found is None


def test_format_case_reference_summary():
    c = _case("case-100", "bureau-approval", matter_type="ragging")
    summary = format_case_reference_summary(c)
    assert "Case[case-100]" in summary
    assert "bureau-approval" in summary
    assert "ragging" in summary

    c_nobureau = _case("case-101", None)
    summary_nobureau = format_case_reference_summary(c_nobureau)
    assert "unassigned" in summary_nobureau


def test_has_any_shared_external_reference():
    c1 = _case("c1", "b1", refs=("REF-A", "REF-B"))
    c2 = _case("c2", "b2", refs=("REF-B", "REF-C"))
    c3 = _case("c3", "b3", refs=("REF-X", "REF-Y"))

    assert has_any_shared_external_reference(c1, c2) is True
    assert has_any_shared_external_reference(c1, c3) is False
    assert has_any_shared_external_reference(c2, c3) is False


def test_is_institution_candidate_active():
    c_valid = InstitutionCandidate("i1", "Test College", permanent_id="1-000")
    c_no_id = InstitutionCandidate("", "Test College", permanent_id=None)
    c_no_name = InstitutionCandidate("i2", "   ", permanent_id="1-001")

    assert is_institution_candidate_active(c_valid) is True
    assert is_institution_candidate_active(c_no_id) is False
    assert is_institution_candidate_active(c_no_name) is False


def test_calculate_days_between_cases():
    c1 = _case("c1", "b1", days_ago=10)
    c2 = _case("c2", "b1", days_ago=25)
    assert calculate_days_between_cases(c1, c2) == 15
    assert calculate_days_between_cases(c2, c1) == 15
    assert calculate_days_between_cases(c1, c1) == 0


def test_get_top_candidate_score():
    candidates = [
        InstitutionCandidate("inst-1", "Sandbox Institute of Technology"),
        InstitutionCandidate("inst-2", "State Engineering College"),
    ]
    matched = resolve_institution(
        permanent_id=None,
        free_text_name="Sandbox Institute of Technology",
        state=None,
        district=None,
        candidates=candidates,
    )
    score = get_top_candidate_score(matched)
    assert score is not None
    assert score > 0.0

    unmatched = resolve_institution(
        permanent_id=None,
        free_text_name="Unknown School",
        state=None,
        district=None,
        candidates=[],
    )
    assert get_top_candidate_score(unmatched) is None


def test_is_valid_resolution_status():
    assert is_valid_resolution_status("matched") is True
    assert is_valid_resolution_status("unresolved") is True
    assert is_valid_resolution_status("pending") is False
    assert is_valid_resolution_status("error") is False
    assert is_valid_resolution_status("") is False


def test_count_shared_references():
    c1 = _case("c1", "b1", refs=("REF-A", "REF-B", "REF-C"))
    c2 = _case("c2", "b1", refs=("REF-B", "REF-C", "REF-D"))
    c3 = _case("c3", "b1", refs=("REF-X", "REF-Y"))

    assert count_shared_references(c1, c2) == 2
    assert count_shared_references(c1, c3) == 0
    assert count_shared_references(c1, c1) == 3


def test_is_same_bureau():
    c1 = _case("c1", "bureau-approval")
    c2 = _case("c2", "bureau-approval")
    c3 = _case("c3", "bureau-grievance")
    c_none = _case("c4", None)

    assert is_same_bureau(c1, c2) is True
    assert is_same_bureau(c1, c3) is False
    assert is_same_bureau(c1, c_none) is False
    assert is_same_bureau(c_none, c_none) is False


def test_get_matter_type():
    c1 = _case("c1", "b1", matter_type="ragging")
    c2 = _case("c2", "b1", matter_type="court_case")
    assert get_matter_type(c1) == "ragging"
    assert get_matter_type(c2) == "court_case"


def test_has_description():
    c_with = _case("c1", "b1", desc="Valid description text")
    c_empty = _case("c2", "b1", desc="")
    c_whitespace = _case("c3", "b1", desc="   ")
    c_none = _case("c4", "b1", desc=None)

    assert has_description(c_with) is True
    assert has_description(c_empty) is False
    assert has_description(c_whitespace) is False
    assert has_description(c_none) is False


def test_get_external_references_count():
    c3 = _case("c1", "b1", refs=("REF-1", "REF-2", "REF-3"))
    c0 = _case("c2", "b1", refs=())

    assert get_external_references_count(c3) == 3
    assert get_external_references_count(c0) == 0


def test_get_unique_matter_types():
    c1 = _case("c1", "b1", matter_type="ragging")
    c2 = _case("c2", "b1", matter_type="norm_violation")
    c3 = _case("c3", "b1", matter_type="ragging")
    assert get_unique_matter_types([c1, c2, c3]) == ["norm_violation", "ragging"]
    assert get_unique_matter_types([]) == []


def test_has_any_overlap_reasons():
    c1 = _case("c1", "b1", refs=("REF-A",))
    c2 = _case("c2", "b1", refs=("REF-A",))
    res = score_pair(c1, c2)
    assert has_any_overlap_reasons(res) is True


def test_is_cross_state_institution_pair():
    c1 = InstitutionCandidate("i1", "Inst 1", state="Maharashtra")
    c2 = InstitutionCandidate("i2", "Inst 2", state="Delhi")
    c3 = InstitutionCandidate("i3", "Inst 3", state="maharashtra")
    c_none = InstitutionCandidate("i4", "Inst 4", state=None)

    assert is_cross_state_institution_pair(c1, c2) is True
    assert is_cross_state_institution_pair(c1, c3) is False
    assert is_cross_state_institution_pair(c1, c_none) is False
    assert is_cross_state_institution_pair(c_none, c_none) is False


def test_filter_cases_by_matter_type():
    c1 = _case("c1", "b1", matter_type="ragging")
    c2 = _case("c2", "b1", matter_type="norm_violation")
    c3 = _case("c3", "b1", matter_type="ragging")

    ragging_cases = filter_cases_by_matter_type([c1, c2, c3], "ragging")
    assert len(ragging_cases) == 2
    assert all(c.matter_type == "ragging" for c in ragging_cases)
    assert filter_cases_by_matter_type([c1, c2, c3], "court_case") == []


def test_filter_cases_by_bureau():
    c1 = _case("c1", "bureau_a", matter_type="ragging")
    c2 = _case("c2", "bureau_b", matter_type="ragging")
    c3 = _case("c3", "bureau_a", matter_type="norm_violation")

    bureau_a_cases = filter_cases_by_bureau([c1, c2, c3], "bureau_a")
    assert len(bureau_a_cases) == 2
    assert {c.case_id for c in bureau_a_cases} == {"c1", "c3"}
    assert filter_cases_by_bureau([c1, c2, c3], "bureau_c") == []


def test_has_matching_receipt_year():
    c1 = _case("c1", "b1", days_ago=10)
    c2 = _case("c2", "b1", days_ago=20)
    c3 = _case("c3", "b1", days_ago=400)

    assert has_matching_receipt_year(c1, c2) is True
    assert has_matching_receipt_year(c1, c3) is False


def test_is_same_receipt_month():
    c1 = _case("c1", "b1", days_ago=2)
    c2 = _case("c2", "b1", days_ago=5)
    c3 = _case("c3", "b1", days_ago=60)

    assert is_same_receipt_month(c1, c2) is True
    assert is_same_receipt_month(c1, c3) is False


def test_get_candidate_institution_names():
    c1 = InstitutionCandidate("i1", "Indian Institute of Science")
    c2 = InstitutionCandidate("i2", "  ")
    c3 = InstitutionCandidate("i3", "IIT Bombay")

    names = get_candidate_institution_names([c1, c2, c3])
    assert names == ["Indian Institute of Science", "IIT Bombay"]
    assert get_candidate_institution_names([]) == []


def test_is_empty_or_whitespace():
    assert is_empty_or_whitespace(None) is True
    assert is_empty_or_whitespace("") is True
    assert is_empty_or_whitespace("   ") is True
    assert is_empty_or_whitespace("\t\n") is True
    assert is_empty_or_whitespace("valid") is False
    assert is_empty_or_whitespace("  valid  ") is False


def test_get_candidate_by_permanent_id():
    c1 = InstitutionCandidate("i1", "Inst 1", permanent_id="1-1234567")
    c2 = InstitutionCandidate("i2", "Inst 2", permanent_id="1-7654321")

    assert get_candidate_by_permanent_id([c1, c2], "1-1234567") == c1
    assert get_candidate_by_permanent_id([c1, c2], " 1-7654321 ") == c2
    assert get_candidate_by_permanent_id([c1, c2], "1-9999999") is None
    assert get_candidate_by_permanent_id([], "1-1234567") is None


def test_count_cases_by_matter_type():
    c1 = _case("c1", "b1", matter_type="ragging")
    c2 = _case("c2", "b1", matter_type="ragging")
    c3 = _case("c3", "b1", matter_type="norm_violation")

    counts = count_cases_by_matter_type([c1, c2, c3])
    assert counts == {"ragging": 2, "norm_violation": 1}
    assert count_cases_by_matter_type([]) == {}


def test_filter_candidates_by_state():
    c1 = InstitutionCandidate("i1", "Inst 1", state="Maharashtra")
    c2 = InstitutionCandidate("i2", "Inst 2", state="Delhi")
    c3 = InstitutionCandidate("i3", "Inst 3", state="maharashtra")
    c4 = InstitutionCandidate("i4", "Inst 4", state=None)

    mh_cands = filter_candidates_by_state([c1, c2, c3, c4], "Maharashtra")
    assert len(mh_cands) == 2
    assert {c.institution_id for c in mh_cands} == {"i1", "i3"}
    assert filter_candidates_by_state([c1, c2, c3, c4], "Karnataka") == []


def test_filter_candidates_by_district():
    c1 = InstitutionCandidate("i1", "Inst 1", district="Pune")
    c2 = InstitutionCandidate("i2", "Inst 2", district="Nagpur")
    c3 = InstitutionCandidate("i3", "Inst 3", district="pune")
    c4 = InstitutionCandidate("i4", "Inst 4", district=None)

    pune_cands = filter_candidates_by_district([c1, c2, c3, c4], "Pune")
    assert len(pune_cands) == 2
    assert {c.institution_id for c in pune_cands} == {"i1", "i3"}
    assert filter_candidates_by_district([c1, c2, c3, c4], "Thane") == []


def test_is_case_within_window():
    base_date = dt.datetime(2026, 6, 1, tzinfo=dt.UTC)
    c_close = _case("c1", "b1", days_ago=0)  # NOW is 2026-10-29
    # Let's test with respect to NOW
    c1 = _case("c1", "b1", days_ago=30)
    c2 = _case("c2", "b1", days_ago=120)

    assert is_case_within_window(c1, NOW, window_days=90) is True
    assert is_case_within_window(c2, NOW, window_days=90) is False
    assert is_case_within_window(c2, NOW, window_days=150) is True


def test_has_distinct_bureau_pair():
    c1 = _case("c1", "bureau_a")
    c2 = _case("c2", "bureau_b")
    c3 = _case("c3", "bureau_a")
    c_none = _case("c4", None)

    assert has_distinct_bureau_pair([c1, c2]) is True
    assert has_distinct_bureau_pair([c1, c3]) is False
    assert has_distinct_bureau_pair([c1, c_none]) is False
    assert has_distinct_bureau_pair([]) is False


def test_get_candidate_permanent_ids():
    c1 = InstitutionCandidate("i1", "Inst 1", permanent_id="1-2345678")
    c2 = InstitutionCandidate("i2", "Inst 2", permanent_id="1-1234567")
    c3 = InstitutionCandidate("i3", "Inst 3", permanent_id="1-2345678")
    c4 = InstitutionCandidate("i4", "Inst 4", permanent_id=None)

    perm_ids = get_candidate_permanent_ids([c1, c2, c3, c4])
    assert perm_ids == ["1-1234567", "1-2345678"]
    assert get_candidate_permanent_ids([]) == []


def test_filter_cases_by_date_range():
    c1 = _case("c1", "b1", days_ago=10)
    c2 = _case("c2", "b1", days_ago=20)
    c3 = _case("c3", "b1", days_ago=50)

    start = NOW - dt.timedelta(days=25)
    end = NOW - dt.timedelta(days=5)
    filtered = filter_cases_by_date_range([c1, c2, c3], start, end)
    assert len(filtered) == 2
    assert {c.case_id for c in filtered} == {"c1", "c2"}


def test_is_empty_external_references():
    c_empty = _case("c1", "b1", refs=[])
    c_refs = _case("c2", "b1", refs=["REF-123"])

    assert is_empty_external_references(c_empty) is True
    assert is_empty_external_references(c_refs) is False


def test_get_highest_scoring_candidate():
    m1 = ResolutionMatch("i1", 75.0, "reason1")
    m2 = ResolutionMatch("i2", 95.0, "reason2")
    m3 = ResolutionMatch("i3", 85.0, "reason3")

    top = get_highest_scoring_candidate([m1, m2, m3])
    assert top == m2
    assert get_highest_scoring_candidate([]) is None


def test_has_case_id():
    c1 = _case("CASE-101", "b1")
    c2 = _case("CASE-102", "b1")

    assert has_case_id([c1, c2], "CASE-101") is True
    assert has_case_id([c1, c2], "CASE-999") is False
    assert has_case_id([], "CASE-101") is False


def test_filter_matches_by_min_score():
    m1 = ResolutionMatch("i1", 85.0, "reason1")
    m2 = ResolutionMatch("i2", 60.0, "reason2")
    m3 = ResolutionMatch("i3", 92.0, "reason3")

    high = filter_matches_by_min_score([m1, m2, m3], 80.0)
    assert len(high) == 2
    assert {m.institution_id for m in high} == {"i1", "i3"}
    assert filter_matches_by_min_score([m1, m2, m3], 95.0) == []


def test_is_exact_resolution_match():
    m_exact = ResolutionMatch("i1", 100.0, "exact_id")
    m_near = ResolutionMatch("i2", 99.5, "fuzzy")

    assert is_exact_resolution_match(m_exact) is True
    assert is_exact_resolution_match(m_near) is False
    assert is_exact_resolution_match(None) is False


def test_get_candidate_ids():
    c1 = InstitutionCandidate("inst_b", "Inst B")
    c2 = InstitutionCandidate("inst_a", "Inst A")
    c3 = InstitutionCandidate("inst_b", "Inst B copy")

    assert get_candidate_ids([c1, c2, c3]) == ["inst_a", "inst_b"]
    assert get_candidate_ids([]) == []


def test_has_duplicate_case_ids():
    c1 = _case("c1", "b1")
    c2 = _case("c2", "b1")
    c3 = _case("c1", "b2")

    assert has_duplicate_case_ids([c1, c2, c3]) is True
    assert has_duplicate_case_ids([c1, c2]) is False
    assert has_duplicate_case_ids([]) is False


def test_get_resolution_score_range():
    m1 = ResolutionMatch("i1", 72.5, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    m3 = ResolutionMatch("i3", 81.0, "name")

    assert get_resolution_score_range([m1, m2, m3]) == (72.5, 95.0)
    assert get_resolution_score_range([m1]) == (72.5, 72.5)
    assert get_resolution_score_range([]) is None


def test_count_candidates_with_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-100")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id="   ")
    c4 = InstitutionCandidate(institution_id="i4", name="D", permanent_id="1-200")

    assert count_candidates_with_permanent_id([c1, c2, c3, c4]) == 2
    assert count_candidates_with_permanent_id([]) == 0


def test_count_cases_with_description():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Fee refund", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description="   ", received_at=now)

    assert count_cases_with_description([c1, c2, c3]) == 1
    assert count_cases_with_description([]) == 0


def test_get_case_age_days():
    received = dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc)
    ref_later = dt.datetime(2026, 1, 16, tzinfo=dt.timezone.utc)
    ref_earlier = dt.datetime(2025, 12, 25, tzinfo=dt.timezone.utc)
    case = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=received)

    assert get_case_age_days(case, ref_later) == 15
    assert get_case_age_days(case, ref_earlier) == 0


def test_get_average_resolution_score():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 90.0, "permanent_id")
    assert get_average_resolution_score([m1, m2]) == 80.0
    assert get_average_resolution_score([]) is None


def test_filter_cases_with_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("REF-1",), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_with_external_refs([c1, c2]) == [c1]
    assert filter_cases_with_external_refs([]) == []


def test_get_unique_bureau_ids():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b2", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_unique_bureau_ids([c1, c2, c3, c1]) == ("b1", "b2")
    assert get_unique_bureau_ids([]) == ()


def test_count_total_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R3",), description=None, received_at=now)
    assert count_total_external_refs([c1, c2]) == 3
    assert count_total_external_refs([]) == 0


def test_filter_candidates_by_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-100")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id="1-200")
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id=None)
    assert filter_candidates_by_permanent_id([c1, c2, c3], " 1-100 ") == [c1]
    assert filter_candidates_by_permanent_id([c1, c2, c3], "  ") == []


def test_get_latest_case_receipt_time():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert get_latest_case_receipt_time([c1, c2]) == t2
    assert get_latest_case_receipt_time([]) is None


def test_get_earliest_case_receipt_time():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert get_earliest_case_receipt_time([c1, c2]) == t1
    assert get_earliest_case_receipt_time([]) is None


def test_is_high_confidence_match():
    m_high = ResolutionMatch("i1", 92.0, "name")
    m_low = ResolutionMatch("i2", 85.0, "name")
    assert is_high_confidence_match(m_high) is True
    assert is_high_confidence_match(m_low) is False
    assert is_high_confidence_match(None) is False


def test_count_distinct_bureaus():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b2", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    assert count_distinct_bureaus([c1, c2, c3, c1]) == 2
    assert count_distinct_bureaus([]) == 0


def test_filter_candidates_with_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-100")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id="  ")
    assert filter_candidates_with_permanent_id([c1, c2, c3]) == [c1]
    assert filter_candidates_with_permanent_id([]) == []


def test_get_candidate_states():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state="Delhi")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state=None)
    assert get_candidate_states([c1, c2, c3, c1]) == ("Delhi", "Karnataka")
    assert get_candidate_states([]) == ()


def test_get_candidate_districts():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district="Bengaluru")
    c3 = InstitutionCandidate(institution_id="i3", name="C", district="  ")
    assert get_candidate_districts([c1, c2, c3, c1]) == ("Bengaluru", "Pune")
    assert get_candidate_districts([]) == ()


def test_has_any_high_confidence_match():
    m1 = ResolutionMatch("i1", 75.0, "name")
    m2 = ResolutionMatch("i2", 92.0, "permanent_id")
    assert has_any_high_confidence_match([m1, m2]) is True
    assert has_any_high_confidence_match([m1]) is False
    assert has_any_high_confidence_match([]) is False


def test_count_matches_above_score():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 85.0, "name")
    m3 = ResolutionMatch("i3", 95.0, "permanent_id")
    assert count_matches_above_score([m1, m2, m3], 85.0) == 2
    assert count_matches_above_score([], 50.0) == 0


def test_filter_cases_by_case_ids():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_case_ids([c1, c2], ["c2"]) == [c2]
    assert filter_cases_by_case_ids([c1, c2], set()) == []


def test_sort_matches_by_score_desc():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    m3 = ResolutionMatch("i3", 82.0, "name")
    assert sort_matches_by_score_desc([m1, m2, m3]) == [m2, m3, m1]
    assert sort_matches_by_score_desc([]) == []


def test_get_distinct_matter_types_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="Admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type=" admission ", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="Fee Refund", external_refs=(), description=None, received_at=now)
    assert get_distinct_matter_types_count([c1, c2, c3]) == 2
    assert get_distinct_matter_types_count([]) == 0


def test_filter_candidates_without_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-100")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id="  ")
    assert filter_candidates_without_permanent_id([c1, c2, c3]) == [c2, c3]
    assert filter_candidates_without_permanent_id([]) == []


def test_count_candidates_by_state():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=" karnataka ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state="Delhi")
    assert count_candidates_by_state([c1, c2, c3], "KARNATAKA") == 2
    assert count_candidates_by_state([c1, c2, c3], " ") == 0


def test_count_candidates_by_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=" pune ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", district=None)
    assert count_candidates_by_district([c1, c2, c3], "Pune") == 2
    assert count_candidates_by_district([c1, c2, c3], "") == 0


def test_get_lowest_scoring_match():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    assert get_lowest_scoring_match([m1, m2]) == m1
    assert get_lowest_scoring_match([]) is None


def test_filter_cases_without_description():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Details", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description="  ", received_at=now)
    assert filter_cases_without_description([c1, c2, c3]) == [c2, c3]
    assert filter_cases_without_description([]) == []


def test_filter_cases_excluding_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b2", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_excluding_bureau([c1, c2], "b1") == [c2]
    assert filter_cases_excluding_bureau([], "b1") == []


def test_sort_cases_by_received_at_desc():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert sort_cases_by_received_at_desc([c1, c2]) == [c2, c1]
    assert sort_cases_by_received_at_desc([]) == []


def test_sort_cases_by_received_at_asc():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert sort_cases_by_received_at_asc([c2, c1]) == [c1, c2]
    assert sort_cases_by_received_at_asc([]) == []


def test_get_case_ids():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_ids([c1, c2]) == ("c1", "c2")
    assert get_case_ids([]) == ()


def test_filter_cases_with_description():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Details", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description="  ", received_at=now)
    assert filter_cases_with_description([c1, c2, c3]) == [c1]
    assert filter_cases_with_description([]) == []


def test_filter_matches_by_reason():
    m1 = ResolutionMatch("i1", 95.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name_similarity")
    assert filter_matches_by_reason([m1, m2], "permanent_id") == [m1]
    assert filter_matches_by_reason([], "permanent_id") == []


def test_get_unique_match_reasons():
    m1 = ResolutionMatch("i1", 95.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name_similarity")
    m3 = ResolutionMatch("i3", 85.0, "permanent_id")
    assert get_unique_match_reasons([m1, m2, m3]) == ("name_similarity", "permanent_id")
    assert get_unique_match_reasons([]) == ()


def test_count_cases_by_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b2", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert count_cases_by_bureau([c1, c2, c3], "b1") == 2
    assert count_cases_by_bureau([], "b1") == 0


def test_has_candidate_with_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-100")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=None)
    assert has_candidate_with_permanent_id([c1, c2], " 1-100 ") is True
    assert has_candidate_with_permanent_id([c1, c2], "1-999") is False
    assert has_candidate_with_permanent_id([c1, c2], "  ") is False


def test_get_median_resolution_score():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 90.0, "name")
    m3 = ResolutionMatch("i3", 80.0, "name")
    assert get_median_resolution_score([m1, m2, m3]) == 80.0
    assert get_median_resolution_score([m1, m2]) == 80.0
    assert get_median_resolution_score([]) is None


def test_filter_cases_by_bureau_ids():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b2", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b3", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_bureau_ids([c1, c2, c3], {"b1", "b3"}) == [c1, c3]
    assert filter_cases_by_bureau_ids([], {"b1"}) == []


def test_get_external_refs_by_case_id():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    assert get_external_refs_by_case_id([c1], "c1") == ("R1", "R2")
    assert get_external_refs_by_case_id([c1], "missing") == ()


def test_filter_matches_below_score():
    m1 = ResolutionMatch("i1", 65.0, "name")
    m2 = ResolutionMatch("i2", 90.0, "permanent_id")
    assert filter_matches_below_score([m1, m2], 80.0) == [m1]
    assert filter_matches_below_score([], 80.0) == []


def test_count_candidates_with_state():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", state="  ")
    assert count_candidates_with_state([c1, c2, c3]) == 1
    assert count_candidates_with_state([]) == 0


def test_count_candidates_with_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", district="  ")
    assert count_candidates_with_district([c1, c2, c3]) == 1
    assert count_candidates_with_district([]) == 0


def test_get_candidate_names_by_state():
    c1 = InstitutionCandidate(institution_id="i1", name="Inst A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="Inst B", state="Delhi")
    assert get_candidate_names_by_state([c1, c2], "karnataka") == ("Inst A",)
    assert get_candidate_names_by_state([c1, c2], " ") == ()


def test_has_case_with_matter_type():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="Admission", external_refs=(), description=None, received_at=now)
    assert has_case_with_matter_type([c1], "admission") is True
    assert has_case_with_matter_type([c1], "scholarship") is False
    assert has_case_with_matter_type([c1], "  ") is False


def test_get_case_date_span_days():
    t1 = dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 21, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert get_case_date_span_days([c1, c2]) == 20
    assert get_case_date_span_days([]) == 0


def test_filter_cases_by_external_ref():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("pg-2026/01",), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("OTHER-2",), description=None, received_at=now)
    assert filter_cases_by_external_ref([c1, c2], " PG-2026/01 ") == [c1]
    assert filter_cases_by_external_ref([c1, c2], "  ") == []


def test_get_all_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R2", "R1"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    assert get_all_external_refs([c1, c2]) == ("R1", "R2")
    assert get_all_external_refs([]) == ()


def test_count_cases_without_description():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Has text", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description="  ", received_at=now)
    assert count_cases_without_description([c1, c2, c3]) == 2
    assert count_cases_without_description([]) == 0


def test_filter_candidates_by_institution_ids():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    c2 = InstitutionCandidate(institution_id="i2", name="B")
    assert filter_candidates_by_institution_ids([c1, c2], {"i2"}) == [c2]
    assert filter_candidates_by_institution_ids([c1, c2], set()) == []


def test_get_top_n_matches():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    m3 = ResolutionMatch("i3", 85.0, "name")
    assert get_top_n_matches([m1, m2, m3], 2) == [m2, m3]
    assert get_top_n_matches([m1], 0) == []


def test_count_unique_institutions_in_matches():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i1", 95.0, "permanent_id")
    m3 = ResolutionMatch("i2", 85.0, "name")
    assert count_unique_institutions_in_matches([m1, m2, m3]) == 2
    assert count_unique_institutions_in_matches([]) == 0


def test_has_case_with_external_ref():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("pg-2026/01",), description=None, received_at=now)
    assert has_case_with_external_ref([c1], " PG-2026/01 ") is True
    assert has_case_with_external_ref([c1], "OTHER") is False
    assert has_case_with_external_ref([c1], " ") is False


def test_sort_matches_by_score_asc():
    m1 = ResolutionMatch("i1", 90.0, "permanent_id")
    m2 = ResolutionMatch("i2", 70.0, "name")
    m3 = ResolutionMatch("i3", 82.0, "name")
    assert sort_matches_by_score_asc([m1, m2, m3]) == [m2, m3, m1]
    assert sort_matches_by_score_asc([]) == []


def test_filter_cases_by_received_after():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    cutoff = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert filter_cases_by_received_after([c1, c2], cutoff) == [c2]
    assert filter_cases_by_received_after([], cutoff) == []


def test_filter_cases_by_received_before():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    cutoff = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert filter_cases_by_received_before([c1, c2], cutoff) == [c1]
    assert filter_cases_by_received_before([], cutoff) == []


def test_count_cases_with_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert count_cases_with_external_refs([c1, c2]) == 1
    assert count_cases_with_external_refs([]) == 0


def test_get_candidate_institution_ids():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    c2 = InstitutionCandidate(institution_id="i2", name="B")
    assert get_candidate_institution_ids([c1, c2]) == ("i1", "i2")
    assert get_candidate_institution_ids([]) == ()


def test_filter_matches_by_institution_id():
    m1 = ResolutionMatch("i1", 90.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name")
    assert filter_matches_by_institution_id([m1, m2], "i1") == [m1]
    assert filter_matches_by_institution_id([], "i1") == []


def test_get_match_scores():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    assert get_match_scores([m1, m2]) == (70.0, 95.0)
    assert get_match_scores([]) == ()


def test_has_duplicate_institution_ids():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    c2 = InstitutionCandidate(institution_id="i2", name="B")
    c3 = InstitutionCandidate(institution_id="i1", name="A dup")
    assert has_duplicate_institution_ids([c1, c2, c3]) is True
    assert has_duplicate_institution_ids([c1, c2]) is False
    assert has_duplicate_institution_ids([]) is False


def test_get_total_description_length():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=" abc ", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description="12", received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_total_description_length([c1, c2, c3]) == 5
    assert get_total_description_length([]) == 0


def test_filter_cases_with_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="  ", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_with_bureau([c1, c2, c3]) == [c1]
    assert filter_cases_with_bureau([]) == []


def test_filter_cases_without_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="  ", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_without_bureau([c1, c2, c3]) == [c2, c3]
    assert filter_cases_without_bureau([]) == []


def test_count_cases_with_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    assert count_cases_with_bureau([c1, c2]) == 1
    assert count_cases_with_bureau([]) == 0


def test_get_candidate_names_by_district():
    c1 = InstitutionCandidate(institution_id="i1", name="Inst A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="Inst B", district="Mumbai")
    assert get_candidate_names_by_district([c1, c2], "pune") == ("Inst A",)
    assert get_candidate_names_by_district([c1, c2], " ") == ()


def test_filter_matches_above_score():
    m1 = ResolutionMatch("i1", 80.0, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    assert filter_matches_above_score([m1, m2], 80.0) == [m2]
    assert filter_matches_above_score([], 80.0) == []


def test_has_any_match_for_institution():
    m1 = ResolutionMatch("i1", 90.0, "name")
    assert has_any_match_for_institution([m1], "i1") is True
    assert has_any_match_for_institution([m1], "i2") is False
    assert has_any_match_for_institution([], "i1") is False


def test_get_average_external_refs_per_case():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_average_external_refs_per_case([c1, c2]) == 1.0
    assert get_average_external_refs_per_case([]) == 0.0


def test_has_duplicate_external_refs_in_case():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R1"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    assert has_duplicate_external_refs_in_case(c1) is True
    assert has_duplicate_external_refs_in_case(c2) is False


def test_count_cases_without_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="  ", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert count_cases_without_bureau([c1, c2, c3]) == 2
    assert count_cases_without_bureau([]) == 0


def test_get_candidate_by_name():
    c1 = InstitutionCandidate(institution_id="i1", name="National College")
    c2 = InstitutionCandidate(institution_id="i2", name="City Institute")
    assert get_candidate_by_name([c1, c2], " national college ") == c1
    assert get_candidate_by_name([c1, c2], "Missing") is None
    assert get_candidate_by_name([c1, c2], " ") is None


def test_filter_candidates_with_state():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", state=" ")
    assert filter_candidates_with_state([c1, c2, c3]) == [c1]
    assert filter_candidates_with_state([]) == []


def test_filter_candidates_with_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", district=" ")
    assert filter_candidates_with_district([c1, c2, c3]) == [c1]
    assert filter_candidates_with_district([]) == []


def test_get_matches_for_institution_ids():
    m1 = ResolutionMatch("i1", 90.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name")
    assert get_matches_for_institution_ids([m1, m2], {"i2"}) == [m2]
    assert get_matches_for_institution_ids([m1, m2], set()) == []


def test_is_score_within_range():
    assert is_score_within_range(85.0, 80.0, 90.0) is True
    assert is_score_within_range(80.0, 80.0, 90.0) is True
    assert is_score_within_range(79.9, 80.0, 90.0) is False


def test_count_cases_received_after():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    cutoff = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert count_cases_received_after([c1, c2], cutoff) == 1
    assert count_cases_received_after([], cutoff) == 0


def test_count_cases_received_before():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    cutoff = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert count_cases_received_before([c1, c2], cutoff) == 1
    assert count_cases_received_before([], cutoff) == 0


def test_get_candidate_names():
    c1 = InstitutionCandidate(institution_id="i1", name="Inst A")
    c2 = InstitutionCandidate(institution_id="i2", name="Inst B")
    assert get_candidate_names([c1, c2]) == ("Inst A", "Inst B")
    assert get_candidate_names([]) == ()


def test_filter_candidates_without_state():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", state=" ")
    assert filter_candidates_without_state([c1, c2, c3]) == [c2, c3]
    assert filter_candidates_without_state([]) == []


def test_filter_candidates_without_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", district=" ")
    assert filter_candidates_without_district([c1, c2, c3]) == [c2, c3]
    assert filter_candidates_without_district([]) == []


def test_has_candidate_with_institution_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    assert has_candidate_with_institution_id([c1], "i1") is True
    assert has_candidate_with_institution_id([c1], "i2") is False
    assert has_candidate_with_institution_id([], "i1") is False


def test_count_matches_below_score():
    m1 = ResolutionMatch("i1", 60.0, "name")
    m2 = ResolutionMatch("i2", 85.0, "name")
    assert count_matches_below_score([m1, m2], 80.0) == 1
    assert count_matches_below_score([], 80.0) == 0


def test_filter_cases_by_description_keyword():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Tuition Fee Refund", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_description_keyword([c1, c2], " refund ") == [c1]
    assert filter_cases_by_description_keyword([c1, c2], " ") == []


def test_count_cases_with_matter_type():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="Admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="Scholarship", external_refs=(), description=None, received_at=now)
    assert count_cases_with_matter_type([c1, c2], "admission") == 1
    assert count_cases_with_matter_type([c1, c2], " ") == 0


def test_get_unique_case_ids():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_unique_case_ids([c1, c2, c1]) == ("c1", "c2")
    assert get_unique_case_ids([]) == ()


def test_get_distinct_bureau_ids_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=" b1 ", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b2", matter_type="admission", external_refs=(), description=None, received_at=now)
    c4 = CaseFacts(case_id="c4", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_distinct_bureau_ids_count([c1, c2, c3, c4]) == 2
    assert get_distinct_bureau_ids_count([]) == 0


def test_filter_candidates_by_name_prefix():
    c1 = InstitutionCandidate(institution_id="i1", name="National Institute")
    c2 = InstitutionCandidate(institution_id="i2", name="City College")
    assert filter_candidates_by_name_prefix([c1, c2], " nat") == [c1]
    assert filter_candidates_by_name_prefix([c1, c2], " ") == []


def test_get_match_institution_ids():
    m1 = ResolutionMatch("i1", 90.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name")
    assert get_match_institution_ids([m1, m2]) == ("i1", "i2")
    assert get_match_institution_ids([]) == ()


def test_has_any_case_without_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    assert has_any_case_without_bureau([c1, c2]) is True
    assert has_any_case_without_bureau([c1]) is False
    assert has_any_case_without_bureau([]) is False


def test_count_matches_for_institution():
    m1 = ResolutionMatch("i1", 90.0, "permanent_id")
    m2 = ResolutionMatch("i1", 80.0, "name")
    m3 = ResolutionMatch("i2", 85.0, "name")
    assert count_matches_for_institution([m1, m2, m3], "i1") == 2
    assert count_matches_for_institution([], "i1") == 0


def test_filter_cases_by_min_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    assert filter_cases_by_min_external_refs([c1, c2], 2) == [c1]
    assert filter_cases_by_min_external_refs([], 1) == []


def test_get_max_external_refs_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    assert get_max_external_refs_count([c1, c2]) == 2
    assert get_max_external_refs_count([]) == 0


def test_sort_candidates_by_name_asc():
    c1 = InstitutionCandidate(institution_id="i1", name="Zeta College")
    c2 = InstitutionCandidate(institution_id="i2", name="Alpha Institute")
    assert sort_candidates_by_name_asc([c1, c2]) == [c2, c1]
    assert sort_candidates_by_name_asc([]) == []


def test_sort_candidates_by_name_desc():
    c1 = InstitutionCandidate(institution_id="i1", name="Alpha Institute")
    c2 = InstitutionCandidate(institution_id="i2", name="Zeta College")
    assert sort_candidates_by_name_desc([c1, c2]) == [c2, c1]
    assert sort_candidates_by_name_desc([]) == []


def test_filter_cases_by_max_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    assert filter_cases_by_max_external_refs([c1, c2], 1) == [c2]
    assert filter_cases_by_max_external_refs([], 1) == []


def test_get_min_external_refs_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    assert get_min_external_refs_count([c1, c2]) == 1
    assert get_min_external_refs_count([]) == 0


def test_has_any_case_with_description():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Details", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert has_any_case_with_description([c1, c2]) is True
    assert has_any_case_with_description([c2]) is False
    assert has_any_case_with_description([]) is False


def test_count_candidates_without_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-100")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=None)
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id=" ")
    assert count_candidates_without_permanent_id([c1, c2, c3]) == 2
    assert count_candidates_without_permanent_id([]) == 0


def test_get_distinct_states_count():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=" karnataka ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state="Delhi")
    assert get_distinct_states_count([c1, c2, c3]) == 2
    assert get_distinct_states_count([]) == 0


def test_get_distinct_districts_count():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=" pune ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", district="Mumbai")
    assert get_distinct_districts_count([c1, c2, c3]) == 2
    assert get_distinct_districts_count([]) == 0


def test_get_match_reasons():
    m1 = ResolutionMatch("i1", 95.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name")
    assert get_match_reasons([m1, m2]) == ("permanent_id", "name")
    assert get_match_reasons([]) == ()


def test_get_max_match_score():
    m1 = ResolutionMatch("i1", 72.0, "name")
    m2 = ResolutionMatch("i2", 96.5, "permanent_id")
    assert get_max_match_score([m1, m2]) == 96.5
    assert get_max_match_score([]) is None


def test_get_min_match_score():
    m1 = ResolutionMatch("i1", 72.0, "name")
    m2 = ResolutionMatch("i2", 96.5, "permanent_id")
    assert get_min_match_score([m1, m2]) == 72.0
    assert get_min_match_score([]) is None


def test_filter_cases_by_case_id_prefix():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="AICTE-101", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="UGC-202", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_case_id_prefix([c1, c2], " AICTE-") == [c1]
    assert filter_cases_by_case_id_prefix([c1, c2], " ") == []


def test_count_cases_with_empty_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert count_cases_with_empty_external_refs([c1, c2]) == 1
    assert count_cases_with_empty_external_refs([]) == 0


def test_has_candidate_in_state():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    assert has_candidate_in_state([c1], "karnataka") is True
    assert has_candidate_in_state([c1], "Delhi") is False
    assert has_candidate_in_state([c1], " ") is False


def test_has_candidate_in_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    assert has_candidate_in_district([c1], "pune") is True
    assert has_candidate_in_district([c1], "Mumbai") is False
    assert has_candidate_in_district([c1], " ") is False


def test_get_candidates_count():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    assert get_candidates_count([c1]) == 1
    assert get_candidates_count([]) == 0


def test_get_matches_count():
    m1 = ResolutionMatch("i1", 90.0, "name")
    assert get_matches_count([m1]) == 1
    assert get_matches_count([]) == 0


def test_get_cases_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_cases_count([c1]) == 1
    assert get_cases_count([]) == 0


def test_has_any_cases():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert has_any_cases([c1]) is True
    assert has_any_cases([]) is False


def test_has_any_candidates():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    assert has_any_candidates([c1]) is True
    assert has_any_candidates([]) is False


def test_has_any_matches():
    m1 = ResolutionMatch("i1", 90.0, "name")
    assert has_any_matches([m1]) is True
    assert has_any_matches([]) is False


def test_filter_cases_by_bureau_prefix():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="REG-SOUTH", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="HQ-ADMIN", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_bureau_prefix([c1, c2], " REG-") == [c1]
    assert filter_cases_by_bureau_prefix([c1, c2], " ") == []


def test_get_candidate_by_institution_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    c2 = InstitutionCandidate(institution_id="i2", name="B")
    assert get_candidate_by_institution_id([c1, c2], "i2") == c2
    assert get_candidate_by_institution_id([c1, c2], "missing") is None


def test_get_highest_scoring_match():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    assert get_highest_scoring_match([m1, m2]) == m2
    assert get_highest_scoring_match([]) is None


def test_count_matches_with_reason():
    m1 = ResolutionMatch("i1", 95.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name")
    m3 = ResolutionMatch("i3", 92.0, "permanent_id")
    assert count_matches_with_reason([m1, m2, m3], "permanent_id") == 2
    assert count_matches_with_reason([], "permanent_id") == 0


def test_get_case_by_id():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_by_id([c1, c2], "c2") == c2
    assert get_case_by_id([c1, c2], "missing") is None


def test_filter_cases_excluding_case_ids():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_excluding_case_ids([c1, c2], {"c1"}) == [c2]
    assert filter_cases_excluding_case_ids([], {"c1"}) == []


def test_count_candidates_with_state_and_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="MH", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state="MH", district=None)
    assert count_candidates_with_state_and_district([c1, c2]) == 1
    assert count_candidates_with_state_and_district([]) == 0


def test_has_match_above_score():
    m1 = ResolutionMatch("i1", 80.0, "name")
    assert has_match_above_score([m1], 75.0) is True
    assert has_match_above_score([m1], 80.0) is False
    assert has_match_above_score([], 50.0) is False


def test_has_match_below_score():
    m1 = ResolutionMatch("i1", 70.0, "name")
    assert has_match_below_score([m1], 75.0) is True
    assert has_match_below_score([m1], 70.0) is False
    assert has_match_below_score([], 70.0) is False


def test_get_distinct_match_institution_ids():
    m1 = ResolutionMatch("i1", 90.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name")
    m3 = ResolutionMatch("i1", 75.0, "name")
    assert get_distinct_match_institution_ids([m1, m2, m3]) == ("i1", "i2")
    assert get_distinct_match_institution_ids([]) == ()


def test_filter_candidates_by_name_substring():
    c1 = InstitutionCandidate(institution_id="i1", name="National Engineering College")
    c2 = InstitutionCandidate(institution_id="i2", name="City Arts School")
    assert filter_candidates_by_name_substring([c1, c2], " engineering ") == [c1]
    assert filter_candidates_by_name_substring([c1, c2], " ") == []


def test_get_total_external_refs_by_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b2", matter_type="admission", external_refs=("R3",), description=None, received_at=now)
    assert get_total_external_refs_by_bureau([c1, c2], "b1") == 2
    assert get_total_external_refs_by_bureau([], "b1") == 0


def test_filter_cases_by_matter_types():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="Admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="Scholarship", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_matter_types([c1, c2], {"admission"}) == [c1]
    assert filter_cases_by_matter_types([c1, c2], set()) == []


def test_get_distinct_external_refs_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R2", "R3"), description=None, received_at=now)
    assert get_distinct_external_refs_count([c1, c2]) == 3
    assert get_distinct_external_refs_count([]) == 0


def test_filter_candidates_by_states():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state="Delhi")
    assert filter_candidates_by_states([c1, c2], {"karnataka"}) == [c1]
    assert filter_candidates_by_states([c1, c2], set()) == []


def test_filter_candidates_by_districts():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district="Mumbai")
    assert filter_candidates_by_districts([c1, c2], {"pune"}) == [c1]
    assert filter_candidates_by_districts([c1, c2], set()) == []


def test_get_matches_score_sum():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    assert get_matches_score_sum([m1, m2]) == 165.0
    assert get_matches_score_sum([]) == 0.0


def test_has_exact_match_for_institution():
    m1 = ResolutionMatch("i1", 100.0, "permanent_id")
    m2 = ResolutionMatch("i2", 95.0, "name")
    assert has_exact_match_for_institution([m1, m2], "i1") is True
    assert has_exact_match_for_institution([m1, m2], "i2") is False


def test_get_case_matter_types():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="scholarship", external_refs=(), description=None, received_at=now)
    assert get_case_matter_types([c1, c2]) == ("admission", "scholarship")
    assert get_case_matter_types([]) == ()


def test_get_case_bureau_ids():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_bureau_ids([c1, c2]) == ("b1",)
    assert get_case_bureau_ids([]) == ()


def test_count_cases_by_bureau_ids():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b2", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b3", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert count_cases_by_bureau_ids([c1, c2, c3], {"b1", "b3"}) == 2
    assert count_cases_by_bureau_ids([], {"b1"}) == 0


def test_get_distinct_case_dates():
    t1 = dt.datetime(2026, 1, 10, 9, 0, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 10, 18, 0, tzinfo=dt.timezone.utc)
    t3 = dt.datetime(2026, 1, 12, 10, 0, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t3)
    assert get_distinct_case_dates([c1, c2, c3]) == (dt.date(2026, 1, 10), dt.date(2026, 1, 12))
    assert get_distinct_case_dates([]) == ()


def test_filter_candidates_by_permanent_ids():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-100")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id="1-200")
    assert filter_candidates_by_permanent_ids([c1, c2], {"1-100"}) == [c1]
    assert filter_candidates_by_permanent_ids([c1, c2], set()) == []


def test_has_any_exact_match():
    m1 = ResolutionMatch("i1", 100.0, "permanent_id")
    m2 = ResolutionMatch("i2", 85.0, "name")
    assert has_any_exact_match([m1, m2]) is True
    assert has_any_exact_match([m2]) is False
    assert has_any_exact_match([]) is False


def test_count_exact_matches():
    m1 = ResolutionMatch("i1", 100.0, "permanent_id")
    m2 = ResolutionMatch("i2", 95.0, "name")
    assert count_exact_matches([m1, m2]) == 1
    assert count_exact_matches([]) == 0


def test_get_cases_with_multiple_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R3",), description=None, received_at=now)
    assert get_cases_with_multiple_external_refs([c1, c2]) == [c1]
    assert get_cases_with_multiple_external_refs([]) == []


def test_count_cases_with_multiple_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R3",), description=None, received_at=now)
    assert count_cases_with_multiple_external_refs([c1, c2]) == 1
    assert count_cases_with_multiple_external_refs([]) == 0


def test_is_all_cases_same_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b2", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert is_all_cases_same_bureau([c1, c2]) is True
    assert is_all_cases_same_bureau([c1, c3]) is False
    assert is_all_cases_same_bureau([]) is False


def test_is_all_cases_same_matter_type():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="Admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b2", matter_type=" admission ", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="Scholarship", external_refs=(), description=None, received_at=now)
    assert is_all_cases_same_matter_type([c1, c2]) is True
    assert is_all_cases_same_matter_type([c1, c3]) is False
    assert is_all_cases_same_matter_type([]) is False


def test_get_cases_received_on_date():
    t1 = dt.datetime(2026, 1, 10, 9, 0, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 11, 9, 0, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert get_cases_received_on_date([c1, c2], dt.date(2026, 1, 10)) == [c1]
    assert get_cases_received_on_date([], dt.date(2026, 1, 10)) == []


def test_count_cases_received_on_date():
    t1 = dt.datetime(2026, 1, 10, 9, 0, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 11, 9, 0, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert count_cases_received_on_date([c1, c2], dt.date(2026, 1, 10)) == 1
    assert count_cases_received_on_date([], dt.date(2026, 1, 10)) == 0


def test_get_candidate_permanent_id_set():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id=" 1-100 ")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=None)
    assert get_candidate_permanent_id_set([c1, c2]) == {"1-100"}
    assert get_candidate_permanent_id_set([]) == set()


def test_get_candidate_institution_id_set():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    c2 = InstitutionCandidate(institution_id="i2", name="B")
    assert get_candidate_institution_id_set([c1, c2, c1]) == {"i1", "i2"}
    assert get_candidate_institution_id_set([]) == set()


def test_filter_matches_within_score_range():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 85.0, "name")
    m3 = ResolutionMatch("i3", 95.0, "permanent_id")
    assert filter_matches_within_score_range([m1, m2, m3], 80.0, 90.0) == [m2]
    assert filter_matches_within_score_range([], 0.0, 100.0) == []


def test_count_matches_within_score_range():
    m1 = ResolutionMatch("i1", 70.0, "name")
    m2 = ResolutionMatch("i2", 85.0, "name")
    m3 = ResolutionMatch("i3", 95.0, "permanent_id")
    assert count_matches_within_score_range([m1, m2, m3], 80.0, 95.0) == 2
    assert count_matches_within_score_range([], 0.0, 100.0) == 0


def test_get_unique_case_matter_types():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="Admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type=" admission ", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="Scholarship", external_refs=(), description=None, received_at=now)
    assert get_unique_case_matter_types([c1, c2, c3]) == ("admission", "scholarship")
    assert get_unique_case_matter_types([]) == ()


def test_get_cases_without_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_cases_without_external_refs([c1, c2]) == [c2]
    assert get_cases_without_external_refs([]) == []


def test_has_any_case_with_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert has_any_case_with_external_refs([c1, c2]) is True
    assert has_any_case_with_external_refs([c2]) is False
    assert has_any_case_with_external_refs([]) is False


def test_has_any_candidate_with_state():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=None)
    assert has_any_candidate_with_state([c1, c2]) is True
    assert has_any_candidate_with_state([c2]) is False
    assert has_any_candidate_with_state([]) is False


def test_has_any_candidate_with_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=None)
    assert has_any_candidate_with_district([c1, c2]) is True
    assert has_any_candidate_with_district([c2]) is False
    assert has_any_candidate_with_district([]) is False


def test_get_matches_above_threshold_count():
    m1 = ResolutionMatch("i1", 80.0, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    assert get_matches_above_threshold_count([m1, m2], 80.0) == 1
    assert get_matches_above_threshold_count([], 80.0) == 0


def test_filter_matches_excluding_institution():
    m1 = ResolutionMatch("i1", 90.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name")
    assert filter_matches_excluding_institution([m1, m2], "i1") == [m2]
    assert filter_matches_excluding_institution([], "i1") == []


def test_get_case_descriptions():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=" Fee issue ", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_descriptions([c1, c2]) == ("Fee issue",)
    assert get_case_descriptions([]) == ()


def test_get_earliest_case_date():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert get_earliest_case_date([c1, c2]) == dt.date(2026, 1, 5)
    assert get_earliest_case_date([]) is None


def test_get_latest_case_date():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert get_latest_case_date([c1, c2]) == dt.date(2026, 1, 15)
    assert get_latest_case_date([]) is None


def test_filter_cases_with_single_external_ref():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    assert filter_cases_with_single_external_ref([c1, c2]) == [c1]
    assert filter_cases_with_single_external_ref([]) == []


def test_count_cases_with_single_external_ref():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    assert count_cases_with_single_external_ref([c1, c2]) == 1
    assert count_cases_with_single_external_ref([]) == 0


def test_get_distinct_case_bureaus():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b2", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=" b1 ", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_distinct_case_bureaus([c1, c2, c3]) == ("b1", "b2")
    assert get_distinct_case_bureaus([]) == ()


def test_filter_candidates_with_state_and_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="MH", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state="MH", district=None)
    assert filter_candidates_with_state_and_district([c1, c2]) == [c1]
    assert filter_candidates_with_state_and_district([]) == []


def test_get_match_scores_rounded():
    m1 = ResolutionMatch("i1", 87.346, "name")
    m2 = ResolutionMatch("i2", 95.1, "permanent_id")
    assert get_match_scores_rounded([m1, m2], 1) == (87.3, 95.1)
    assert get_match_scores_rounded([]) == ()


def test_count_matches_with_score_equal():
    m1 = ResolutionMatch("i1", 90.0, "name")
    m2 = ResolutionMatch("i2", 85.0, "name")
    assert count_matches_with_score_equal([m1, m2], 90.0) == 1
    assert count_matches_with_score_equal([], 90.0) == 0


def test_has_any_candidate_without_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-100")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=None)
    assert has_any_candidate_without_permanent_id([c1, c2]) is True
    assert has_any_candidate_without_permanent_id([c1]) is False
    assert has_any_candidate_without_permanent_id([]) is False


def test_get_cases_received_between_dates():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    t3 = dt.datetime(2026, 1, 20, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t3)
    assert get_cases_received_between_dates([c1, c2, c3], dt.date(2026, 1, 8), dt.date(2026, 1, 15)) == [c2]
    assert get_cases_received_between_dates([], dt.date(2026, 1, 1), dt.date(2026, 1, 31)) == []


def test_count_cases_received_between_dates():
    t1 = dt.datetime(2026, 1, 5, tzinfo=dt.timezone.utc)
    t2 = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=t2)
    assert count_cases_received_between_dates([c1, c2], dt.date(2026, 1, 8), dt.date(2026, 1, 15)) == 1
    assert count_cases_received_between_dates([], dt.date(2026, 1, 1), dt.date(2026, 1, 31)) == 0


def test_filter_candidates_by_name_suffix():
    c1 = InstitutionCandidate(institution_id="i1", name="National Engineering College")
    c2 = InstitutionCandidate(institution_id="i2", name="City Arts Institute")
    assert filter_candidates_by_name_suffix([c1, c2], " college ") == [c1]
    assert filter_candidates_by_name_suffix([c1, c2], " ") == []


def test_get_unique_candidate_names():
    c1 = InstitutionCandidate(institution_id="i1", name="Inst A")
    c2 = InstitutionCandidate(institution_id="i2", name=" Inst A ")
    c3 = InstitutionCandidate(institution_id="i3", name="Inst B")
    assert get_unique_candidate_names([c1, c2, c3]) == ("Inst A", "Inst B")
    assert get_unique_candidate_names([]) == ()


def test_is_all_matches_above_score():
    m1 = ResolutionMatch("i1", 85.0, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    assert is_all_matches_above_score([m1, m2], 80.0) is True
    assert is_all_matches_above_score([m1, m2], 90.0) is False
    assert is_all_matches_above_score([], 80.0) is False


def test_get_match_count_by_reason():
    m1 = ResolutionMatch("i1", 95.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name")
    m3 = ResolutionMatch("i3", 92.0, "permanent_id")
    assert get_match_count_by_reason([m1, m2, m3]) == {"permanent_id": 2, "name": 1}
    assert get_match_count_by_reason([]) == {}


def test_get_case_count_by_bureau_map():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id=None, matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_count_by_bureau_map([c1, c2, c3]) == {"b1": 2}
    assert get_case_count_by_bureau_map([]) == {}


def test_get_case_count_by_matter_type_map():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="Admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type=" admission ", external_refs=(), description=None, received_at=now)
    assert get_case_count_by_matter_type_map([c1, c2]) == {"admission": 2}
    assert get_case_count_by_matter_type_map([]) == {}


def test_get_candidate_count_by_state_map():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=" karnataka ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state=None)
    assert get_candidate_count_by_state_map([c1, c2, c3]) == {"karnataka": 2}
    assert get_candidate_count_by_state_map([]) == {}


def test_get_candidate_count_by_district_map():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=" pune ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", district=None)
    assert get_candidate_count_by_district_map([c1, c2, c3]) == {"pune": 2}
    assert get_candidate_count_by_district_map([]) == {}


def test_filter_cases_by_description_prefix():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Fee refund request", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description="Hostel issue", received_at=now)
    assert filter_cases_by_description_prefix([c1, c2], " fee ") == [c1]
    assert filter_cases_by_description_prefix([c1, c2], " ") == []


def test_has_all_cases_external_refs():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1",), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert has_all_cases_external_refs([c1]) is True
    assert has_all_cases_external_refs([c1, c2]) is False
    assert has_all_cases_external_refs([]) is False


def test_has_all_cases_description():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Details", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert has_all_cases_description([c1]) is True
    assert has_all_cases_description([c1, c2]) is False
    assert has_all_cases_description([]) is False


def test_get_match_score_spread():
    m1 = ResolutionMatch("i1", 72.5, "name")
    m2 = ResolutionMatch("i2", 95.0, "permanent_id")
    assert get_match_score_spread([m1, m2]) == 22.5
    assert get_match_score_spread([]) == 0.0


def test_filter_matches_excluding_institution_ids():
    m1 = ResolutionMatch("i1", 90.0, "permanent_id")
    m2 = ResolutionMatch("i2", 80.0, "name")
    assert filter_matches_excluding_institution_ids([m1, m2], {"i1"}) == [m2]
    assert filter_matches_excluding_institution_ids([], {"i1"}) == []


def test_get_distinct_candidate_permanent_ids():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id=" 1-200 ")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id="1-100")
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id=None)
    assert get_distinct_candidate_permanent_ids([c1, c2, c3, c1]) == ("1-100", "1-200")
    assert get_distinct_candidate_permanent_ids([]) == ()


def test_get_candidate_names_set():
    c1 = InstitutionCandidate(institution_id="i1", name="Alpha Inst", permanent_id="P1")
    c2 = InstitutionCandidate(institution_id="i2", name="  Beta Inst  ", permanent_id="P2")
    assert get_candidate_names_set([c1, c2]) == {"Alpha Inst", "Beta Inst"}
    assert get_candidate_names_set([]) == set()


def test_filter_candidates_by_state_prefix():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state="Kerala")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state="Tamil Nadu")
    assert [c.institution_id for c in filter_candidates_by_state_prefix([c1, c2, c3], "ka")] == ["i1"]
    assert filter_candidates_by_state_prefix([c1], "") == []


def test_has_all_candidates_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="P1")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id="")
    assert has_all_candidates_permanent_id([c1]) is True
    assert has_all_candidates_permanent_id([c1, c2]) is False
    assert has_all_candidates_permanent_id([]) is False


def test_has_all_candidates_state():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Delhi")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=None)
    assert has_all_candidates_state([c1]) is True
    assert has_all_candidates_state([c1, c2]) is False
    assert has_all_candidates_state([]) is False


def test_has_all_candidates_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district="")
    assert has_all_candidates_district([c1]) is True
    assert has_all_candidates_district([c1, c2]) is False
    assert has_all_candidates_district([]) is False


def test_count_cases_with_description_prefix():
    c1 = create_case_facts(case_id="c1", description="Delay in scholarship")
    c2 = create_case_facts(case_id="c2", description="Delay in verification")
    c3 = create_case_facts(case_id="c3", description="Fee refund issue")
    assert count_cases_with_description_prefix([c1, c2, c3], "delay") == 2
    assert count_cases_with_description_prefix([c1, c2], "") == 0


def test_get_case_external_ref_count_map():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("REF1", "REF2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_external_ref_count_map([c1, c2]) == {"c1": 2, "c2": 0}


def test_filter_matches_by_institution_ids():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    m3 = ResolutionMatch(institution_id="i3", score=0.5, reason="alias")
    assert [m.institution_id for m in filter_matches_by_institution_ids([m1, m2, m3], {"i1", "i3"})] == ["i1", "i3"]


def test_get_candidate_permanent_id_count_map():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="P1")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=" P1 ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id=None)
    assert get_candidate_permanent_id_count_map([c1, c2, c3]) == {"P1": 2}


def test_filter_candidates_by_district_prefix():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district="Mumbai")
    assert [c.institution_id for c in filter_candidates_by_district_prefix([c1, c2], "pu")] == ["i1"]
    assert filter_candidates_by_district_prefix([c1], "") == []


def test_has_all_cases_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert has_all_cases_bureau([c1]) is True
    assert has_all_cases_bureau([c1, c2]) is False
    assert has_all_cases_bureau([]) is False


def test_get_distinct_case_matter_types_tuple():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="fee_refund", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_distinct_case_matter_types_tuple([c1, c2, c1]) == ("admission", "fee_refund")


def test_get_match_scores_set():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.9, reason="alias")
    m3 = ResolutionMatch(institution_id="i3", score=0.5, reason="fuzzy")
    assert get_match_scores_set([m1, m2, m3]) == {0.9, 0.5}


def test_filter_matches_above_or_equal_score():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    m3 = ResolutionMatch(institution_id="i3", score=0.5, reason="alias")
    assert [m.institution_id for m in filter_matches_above_or_equal_score([m1, m2, m3], 0.7)] == ["i1", "i2"]


def test_count_matches_above_or_equal_score():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    assert count_matches_above_or_equal_score([m1, m2], 0.7) == 2


def test_get_case_ids_set():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id=" c2 ", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_ids_set([c1, c2]) == {"c1", "c2"}


def test_get_candidate_institution_id_count_map():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    c2 = InstitutionCandidate(institution_id=" i1 ", name="B")
    c3 = InstitutionCandidate(institution_id="i2", name="C")
    assert get_candidate_institution_id_count_map([c1, c2, c3]) == {"i1": 2, "i2": 1}


def test_filter_candidates_by_name_contains():
    c1 = InstitutionCandidate(institution_id="i1", name="National Institute")
    c2 = InstitutionCandidate(institution_id="i2", name="State College")
    assert [c.institution_id for c in filter_candidates_by_name_contains([c1, c2], "INSTITUTE")] == ["i1"]
    assert filter_candidates_by_name_contains([c1], " ") == []


def test_has_all_matches_above_or_equal_score():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    assert has_all_matches_above_or_equal_score([m1, m2], 0.7) is True
    assert has_all_matches_above_or_equal_score([m1, m2], 0.8) is False
    assert has_all_matches_above_or_equal_score([], 0.5) is False


def test_get_distinct_match_reasons_tuple():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="fuzzy")
    m2 = ResolutionMatch(institution_id="i2", score=0.8, reason="exact")
    assert get_distinct_match_reasons_tuple([m1, m2, m1]) == ("exact", "fuzzy")


def test_get_case_bureau_ids_set():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=" b2 ", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_bureau_ids_set([c1, c2]) == {"b1", "b2"}


def test_filter_cases_by_description_suffix():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Fee refund pending", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description="Hostel issue", received_at=now)
    assert filter_cases_by_description_suffix([c1, c2], "PENDING") == [c1]
    assert filter_cases_by_description_suffix([c1], "") == []


def test_count_cases_with_description_suffix():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Fee refund pending", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description="Approval pending", received_at=now)
    assert count_cases_with_description_suffix([c1, c2], "pending") == 2


def test_get_match_institution_ids_set():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id=" i2 ", score=0.8, reason="alias")
    assert get_match_institution_ids_set([m1, m2]) == {"i1", "i2"}


def test_get_candidate_states_set():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=" Kerala ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state=None)
    assert get_candidate_states_set([c1, c2, c3]) == {"Karnataka", "Kerala"}


def test_get_candidate_districts_set():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=" Nagpur ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", district="")
    assert get_candidate_districts_set([c1, c2, c3]) == {"Pune", "Nagpur"}


def test_has_all_matches_exact():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.8, reason="fuzzy")
    assert has_all_matches_exact([m1]) is True
    assert has_all_matches_exact([m1, m2]) is False
    assert has_all_matches_exact([]) is False


def test_filter_matches_below_or_equal_score():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    m3 = ResolutionMatch(institution_id="i3", score=0.5, reason="alias")
    assert [m.institution_id for m in filter_matches_below_or_equal_score([m1, m2, m3], 0.7)] == ["i2", "i3"]


def test_count_matches_below_or_equal_score():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    assert count_matches_below_or_equal_score([m1, m2], 0.7) == 1


def test_get_case_description_length_map():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=" hello ", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_description_length_map([c1, c2]) == {"c1": 5, "c2": 0}


def test_filter_cases_by_description_contains():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Scholarship delay", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description="Hostel issue", received_at=now)
    assert filter_cases_by_description_contains([c1, c2], "SCHOLAR") == [c1]
    assert filter_cases_by_description_contains([c1], "") == []


def test_count_cases_with_description_contains():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Scholarship delay", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description="Scholarship portal", received_at=now)
    assert count_cases_with_description_contains([c1, c2], "scholarship") == 2


def test_get_candidate_permanent_ids_normalized_set():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id=" 1-101 ")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id="c-202")
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id=None)
    assert get_candidate_permanent_ids_normalized_set([c1, c2, c3]) == {"1-101", "C-202"}


def test_get_match_reasons_set():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.8, reason=" alias ")
    m3 = ResolutionMatch(institution_id="i3", score=0.6, reason="")
    assert get_match_reasons_set([m1, m2, m3]) == {"exact", "alias"}


def test_has_any_match_exact():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    assert has_any_match_exact([m1, m2]) is True
    assert has_any_match_exact([m2]) is False
    assert has_any_match_exact([]) is False


def test_has_all_candidates_with_state():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=None)
    assert has_all_candidates_with_state([c1]) is True
    assert has_all_candidates_with_state([c1, c2]) is False
    assert has_all_candidates_with_state([]) is False


def test_has_all_candidates_with_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=" ")
    assert has_all_candidates_with_district([c1]) is True
    assert has_all_candidates_with_district([c1, c2]) is False
    assert has_all_candidates_with_district([]) is False


def test_get_case_matter_types_set():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type=" exam ", external_refs=(), description=None, received_at=now)
    assert get_case_matter_types_set([c1, c2]) == {"admission", "exam"}


def test_filter_cases_with_non_empty_description():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Fee issue", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description="   ", received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_with_non_empty_description([c1, c2, c3]) == [c1]


def test_count_cases_with_non_empty_description():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description="Fee issue", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description="", received_at=now)
    assert count_cases_with_non_empty_description([c1, c2]) == 1


def test_get_candidate_ids_set():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    c2 = InstitutionCandidate(institution_id=" i2 ", name="B")
    c3 = InstitutionCandidate(institution_id="i1", name="A dup")
    assert get_candidate_ids_set([c1, c2, c3]) == {"i1", "i2"}


def test_get_match_scores_sorted_asc():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.4, reason="fuzzy")
    m3 = ResolutionMatch(institution_id="i3", score=0.7, reason="alias")
    assert get_match_scores_sorted_asc([m1, m2, m3]) == [0.4, 0.7, 0.9]


def test_get_match_scores_sorted_desc():
    m1 = ResolutionMatch(institution_id="i1", score=0.4, reason="fuzzy")
    m2 = ResolutionMatch(institution_id="i2", score=0.9, reason="exact")
    m3 = ResolutionMatch(institution_id="i3", score=0.7, reason="alias")
    assert get_match_scores_sorted_desc([m1, m2, m3]) == [0.9, 0.7, 0.4]


def test_has_all_candidates_with_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-101")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=None)
    assert has_all_candidates_with_permanent_id([c1]) is True
    assert has_all_candidates_with_permanent_id([c1, c2]) is False
    assert has_all_candidates_with_permanent_id([]) is False


def test_has_any_candidate_with_permanent_id():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-101")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=" ")
    assert has_any_candidate_with_permanent_id([c1, c2]) is True
    assert has_any_candidate_with_permanent_id([c2]) is False
    assert has_any_candidate_with_permanent_id([]) is False


def test_get_case_descriptions_non_empty():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=" Delay ", received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description="   ", received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert get_case_descriptions_non_empty([c1, c2, c3]) == ["Delay"]


def test_filter_cases_by_bureau_exact():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="PGRC", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="AB", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_bureau_exact([c1, c2], " PGRC ") == [c1]
    assert filter_cases_by_bureau_exact([c1], "") == []


def test_count_cases_by_bureau_exact():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="PGRC", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="PGRC", matter_type="exam", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="AB", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert count_cases_by_bureau_exact([c1, c2, c3], "PGRC") == 2


def test_get_candidate_states_sorted():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Tamil Nadu")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=" Assam ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state=None)
    c4 = InstitutionCandidate(institution_id="i4", name="D", state="Assam")
    assert get_candidate_states_sorted([c1, c2, c3, c4]) == ["Assam", "Tamil Nadu"]


def test_get_candidate_districts_sorted():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=" Agra ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", district="")
    assert get_candidate_districts_sorted([c1, c2, c3]) == ["Agra", "Pune"]


def test_get_match_institution_ids_sorted():
    m1 = ResolutionMatch(institution_id="i3", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id=" i1 ", score=0.8, reason="alias")
    m3 = ResolutionMatch(institution_id="i1", score=0.7, reason="fuzzy")
    assert get_match_institution_ids_sorted([m1, m2, m3]) == ["i1", "i3"]


def test_has_any_candidate_in_states():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state="Kerala")
    assert has_any_candidate_in_states([c1, c2], {"kerala"}) is True
    assert has_any_candidate_in_states([c1, c2], {"goa"}) is False
    assert has_any_candidate_in_states([c1], []) is False


def test_has_any_candidate_in_districts():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district="Mysuru")
    assert has_any_candidate_in_districts([c1, c2], ["mysuru"]) is True
    assert has_any_candidate_in_districts([c1, c2], ["chennai"]) is False
    assert has_any_candidate_in_districts([c1], set()) is False


def test_get_case_ids_sorted():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id=" c1 ", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert get_case_ids_sorted([c1, c2]) == ["c1", "c3"]


def test_filter_cases_by_bureau_excluding():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="PGRC", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="AB", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_bureau_excluding([c1, c2], " PGRC ") == [c2]
    assert filter_cases_by_bureau_excluding([c1, c2], "") == [c1, c2]


def test_count_cases_by_bureau_excluding():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="PGRC", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="AB", matter_type="exam", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="RB", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert count_cases_by_bureau_excluding([c1, c2, c3], "PGRC") == 2


def test_get_candidate_names_sorted():
    c1 = InstitutionCandidate(institution_id="i1", name="Zeta Inst")
    c2 = InstitutionCandidate(institution_id="i2", name=" Alpha Inst ")
    c3 = InstitutionCandidate(institution_id="i3", name="Alpha Inst")
    assert get_candidate_names_sorted([c1, c2, c3]) == ["Alpha Inst", "Zeta Inst"]


def test_get_candidate_permanent_ids_sorted():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-200")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=" 1-100 ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id=None)
    assert get_candidate_permanent_ids_sorted([c1, c2, c3]) == ["1-100", "1-200"]


def test_get_match_reasons_sorted():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="fuzzy")
    m2 = ResolutionMatch(institution_id="i2", score=1.0, reason=" exact ")
    m3 = ResolutionMatch(institution_id="i3", score=0.8, reason="alias")
    assert get_match_reasons_sorted([m1, m2, m3]) == ["alias", "exact", "fuzzy"]


def test_has_any_candidate_without_state():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=" ")
    assert has_any_candidate_without_state([c1, c2]) is True
    assert has_any_candidate_without_state([c1]) is False
    assert has_any_candidate_without_state([]) is False


def test_has_any_candidate_without_district():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=None)
    assert has_any_candidate_without_district([c1, c2]) is True
    assert has_any_candidate_without_district([c1]) is False
    assert has_any_candidate_without_district([]) is False


def test_get_case_matter_types_sorted():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type=" admission ", external_refs=(), description=None, received_at=now)
    assert get_case_matter_types_sorted([c1, c2]) == ["admission", "exam"]


def test_filter_cases_by_matter_type_exact():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_matter_type_exact([c1, c2], " admission ") == [c1]
    assert filter_cases_by_matter_type_exact([c1], "") == []


def test_count_cases_by_matter_type_exact():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert count_cases_by_matter_type_exact([c1, c2, c3], "admission") == 2


def test_get_candidate_institution_ids_sorted():
    c1 = InstitutionCandidate(institution_id="i3", name="C")
    c2 = InstitutionCandidate(institution_id=" i1 ", name="A")
    c3 = InstitutionCandidate(institution_id="i1", name="A dup")
    assert get_candidate_institution_ids_sorted([c1, c2, c3]) == ["i1", "i3"]


def test_get_match_scores_min_max_tuple():
    m1 = ResolutionMatch(institution_id="i1", score=0.4, reason="fuzzy")
    m2 = ResolutionMatch(institution_id="i2", score=0.95, reason="exact")
    m3 = ResolutionMatch(institution_id="i3", score=0.7, reason="alias")
    assert get_match_scores_min_max_tuple([m1, m2, m3]) == (0.4, 0.95)
    assert get_match_scores_min_max_tuple([]) is None


def test_has_all_matches_above_score():
    m1 = ResolutionMatch(institution_id="i1", score=0.8, reason="alias")
    m2 = ResolutionMatch(institution_id="i2", score=0.9, reason="exact")
    assert has_all_matches_above_score([m1, m2], 0.7) is True
    assert has_all_matches_above_score([m1, m2], 0.8) is False
    assert has_all_matches_above_score([], 0.5) is False


def test_has_all_matches_below_score():
    m1 = ResolutionMatch(institution_id="i1", score=0.3, reason="fuzzy")
    m2 = ResolutionMatch(institution_id="i2", score=0.5, reason="alias")
    assert has_all_matches_below_score([m1, m2], 0.6) is True
    assert has_all_matches_below_score([m1, m2], 0.5) is False
    assert has_all_matches_below_score([], 0.9) is False


def test_get_case_external_refs_sorted():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("REF-2", " REF-1 "), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=("REF-1", ""), description=None, received_at=now)
    assert get_case_external_refs_sorted([c1, c2]) == ["REF-1", "REF-2"]


def test_get_case_bureau_ids_sorted():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="RB", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=" AB ", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert get_case_bureau_ids_sorted([c1, c2]) == ["AB", "RB"]


def test_filter_cases_by_matter_type_excluding():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_matter_type_excluding([c1, c2], " admission ") == [c2]
    assert filter_cases_by_matter_type_excluding([c1, c2], "") == [c1, c2]


def test_count_cases_by_matter_type_excluding():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="scholarship", external_refs=(), description=None, received_at=now)
    assert count_cases_by_matter_type_excluding([c1, c2, c3], "admission") == 2


def test_get_candidate_states_count_map():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=" Karnataka ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state="Kerala")
    c4 = InstitutionCandidate(institution_id="i4", name="D", state=None)
    assert get_candidate_states_count_map([c1, c2, c3, c4]) == {"Karnataka": 2, "Kerala": 1}


def test_get_candidate_districts_count_map():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=" Pune ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", district="Nagpur")
    c4 = InstitutionCandidate(institution_id="i4", name="D", district="")
    assert get_candidate_districts_count_map([c1, c2, c3, c4]) == {"Pune": 2, "Nagpur": 1}


def test_get_match_scores_average():
    m1 = ResolutionMatch(institution_id="i1", score=0.6, reason="alias")
    m2 = ResolutionMatch(institution_id="i2", score=0.8, reason="exact")
    assert get_match_scores_average([m1, m2]) == 0.7
    assert get_match_scores_average([]) == 0.0


def test_has_any_match_below_or_equal_score():
    m1 = ResolutionMatch(institution_id="i1", score=0.5, reason="fuzzy")
    m2 = ResolutionMatch(institution_id="i2", score=0.9, reason="exact")
    assert has_any_match_below_or_equal_score([m1, m2], 0.5) is True
    assert has_any_match_below_or_equal_score([m1, m2], 0.4) is False
    assert has_any_match_below_or_equal_score([], 0.9) is False


def test_has_any_match_above_or_equal_score():
    m1 = ResolutionMatch(institution_id="i1", score=0.5, reason="fuzzy")
    m2 = ResolutionMatch(institution_id="i2", score=0.9, reason="exact")
    assert has_any_match_above_or_equal_score([m1, m2], 0.9) is True
    assert has_any_match_above_or_equal_score([m1, m2], 0.95) is False
    assert has_any_match_above_or_equal_score([], 0.1) is False


def test_get_case_received_dates_sorted():
    d1 = dt.datetime(2026, 1, 15, tzinfo=dt.timezone.utc)
    d2 = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    d3 = dt.datetime(2026, 1, 10, 12, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=d1)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=d2)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=d3)
    assert get_case_received_dates_sorted([c1, c2, c3]) == [dt.date(2026, 1, 10), dt.date(2026, 1, 15)]


def test_filter_cases_by_case_ids_excluding():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert filter_cases_by_case_ids_excluding([c1, c2], {" c1 "}) == [c2]
    assert filter_cases_by_case_ids_excluding([c1, c2], set()) == [c1, c2]


def test_count_cases_by_case_ids_excluding():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert count_cases_by_case_ids_excluding([c1, c2, c3], ["c1"]) == 2


def test_get_candidate_name_length_map():
    c1 = InstitutionCandidate(institution_id="i1", name=" Alpha ")
    c2 = InstitutionCandidate(institution_id="i2", name="Beta")
    assert get_candidate_name_length_map([c1, c2]) == {"i1": 5, "i2": 4}


def test_filter_candidates_by_state_exact():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state="Kerala")
    assert filter_candidates_by_state_exact([c1, c2], " Karnataka ") == [c1]
    assert filter_candidates_by_state_exact([c1], "") == []


def test_count_candidates_by_state_exact():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state="Karnataka")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state="Kerala")
    assert count_candidates_by_state_exact([c1, c2, c3], "Karnataka") == 2


def test_filter_candidates_by_district_exact():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district="Nagpur")
    assert filter_candidates_by_district_exact([c1, c2], " Pune ") == [c1]
    assert filter_candidates_by_district_exact([c1], "") == []


def test_count_candidates_by_district_exact():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district="Pune")
    c3 = InstitutionCandidate(institution_id="i3", name="C", district="Nagpur")
    assert count_candidates_by_district_exact([c1, c2, c3], "Pune") == 2


def test_get_match_scores_rounded_tuple():
    m1 = ResolutionMatch(institution_id="i1", score=0.8765, reason="alias")
    m2 = ResolutionMatch(institution_id="i2", score=0.5123, reason="fuzzy")
    assert get_match_scores_rounded_tuple([m1, m2], 2) == (0.88, 0.51)


def test_get_case_external_refs_count_map():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert get_case_external_refs_count_map([c1, c2]) == {"c1": 2, "c2": 0}


def test_get_case_bureau_ids_count_map():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="PGRC", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=" PGRC ", matter_type="exam", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="AB", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert get_case_bureau_ids_count_map([c1, c2, c3]) == {"PGRC": 2, "AB": 1}


def test_get_candidate_states_length_map():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state=" Goa ")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=None)
    assert get_candidate_states_length_map([c1, c2]) == {"i1": 3, "i2": 0}


def test_get_candidate_districts_length_map():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district=" Pune ")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district="")
    assert get_candidate_districts_length_map([c1, c2]) == {"i1": 4, "i2": 0}


def test_filter_matches_by_reason_exact():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    assert filter_matches_by_reason_exact([m1, m2], " exact ") == [m1]
    assert filter_matches_by_reason_exact([m1], "") == []


def test_count_matches_by_reason_exact():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.9, reason="exact")
    m3 = ResolutionMatch(institution_id="i3", score=0.7, reason="fuzzy")
    assert count_matches_by_reason_exact([m1, m2, m3], "exact") == 2


def test_filter_matches_by_reason_excluding():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    assert filter_matches_by_reason_excluding([m1, m2], " exact ") == [m2]
    assert filter_matches_by_reason_excluding([m1, m2], "") == [m1, m2]


def test_count_matches_by_reason_excluding():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    m3 = ResolutionMatch(institution_id="i3", score=0.8, reason="alias")
    assert count_matches_by_reason_excluding([m1, m2, m3], "exact") == 2


def test_get_case_matter_types_count_map():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type=" admission ", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert get_case_matter_types_count_map([c1, c2, c3]) == {"admission": 2, "exam": 1}


def test_get_case_external_refs_flat_list():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(" R1 ", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=("", "R1"), description=None, received_at=now)
    assert get_case_external_refs_flat_list([c1, c2]) == ["R1", "R2", "R1"]


def test_get_candidate_permanent_ids_length_map():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id=" 1-101 ")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=None)
    assert get_candidate_permanent_ids_length_map([c1, c2]) == {"i1": 5, "i2": 0}


def test_filter_matches_by_min_score_exclusive():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="alias")
    m3 = ResolutionMatch(institution_id="i3", score=0.5, reason="fuzzy")
    assert [m.institution_id for m in filter_matches_by_min_score_exclusive([m1, m2, m3], 0.7)] == ["i1"]


def test_count_matches_by_min_score_exclusive():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="alias")
    assert count_matches_by_min_score_exclusive([m1, m2], 0.7) == 1


def test_filter_matches_by_max_score_exclusive():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="alias")
    m3 = ResolutionMatch(institution_id="i3", score=0.5, reason="fuzzy")
    assert [m.institution_id for m in filter_matches_by_max_score_exclusive([m1, m2, m3], 0.7)] == ["i3"]


def test_count_matches_by_max_score_exclusive():
    m1 = ResolutionMatch(institution_id="i1", score=0.9, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.5, reason="fuzzy")
    assert count_matches_by_max_score_exclusive([m1, m2], 0.7) == 1


def test_get_case_external_refs_unique_count_map():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", " R1 ", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=("",), description=None, received_at=now)
    assert get_case_external_refs_unique_count_map([c1, c2]) == {"c1": 2, "c2": 0}


def test_has_any_case_with_matter_type():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert has_any_case_with_matter_type([c1], " admission ") is True
    assert has_any_case_with_matter_type([c1], "exam") is False
    assert has_any_case_with_matter_type([c1], "") is False


def test_has_any_case_with_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="PGRC", matter_type="admission", external_refs=(), description=None, received_at=now)
    assert has_any_case_with_bureau([c1], " PGRC ") is True
    assert has_any_case_with_bureau([c1], "AB") is False
    assert has_any_case_with_bureau([c1], "") is False


def test_get_candidate_states_unique_count():
    c1 = InstitutionCandidate(institution_id="i1", name="A", state="Karnataka")
    c2 = InstitutionCandidate(institution_id="i2", name="B", state=" Karnataka ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", state="Kerala")
    c4 = InstitutionCandidate(institution_id="i4", name="D", state=None)
    assert get_candidate_states_unique_count([c1, c2, c3, c4]) == 2


def test_get_candidate_districts_unique_count():
    c1 = InstitutionCandidate(institution_id="i1", name="A", district="Pune")
    c2 = InstitutionCandidate(institution_id="i2", name="B", district=" Pune ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", district="Nagpur")
    c4 = InstitutionCandidate(institution_id="i4", name="D", district="")
    assert get_candidate_districts_unique_count([c1, c2, c3, c4]) == 2


def test_get_match_reasons_count_map():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.9, reason=" exact ")
    m3 = ResolutionMatch(institution_id="i3", score=0.7, reason="fuzzy")
    assert get_match_reasons_count_map([m1, m2, m3]) == {"exact": 2, "fuzzy": 1}


def test_has_any_match_with_reason():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    assert has_any_match_with_reason([m1, m2], " exact ") is True
    assert has_any_match_with_reason([m1, m2], "alias") is False
    assert has_any_match_with_reason([m1], "") is False


def test_has_all_matches_with_reason():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.9, reason="exact")
    m3 = ResolutionMatch(institution_id="i3", score=0.7, reason="fuzzy")
    assert has_all_matches_with_reason([m1, m2], " exact ") is True
    assert has_all_matches_with_reason([m1, m3], "exact") is False
    assert has_all_matches_with_reason([], "exact") is False


def test_get_case_matter_types_unique_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type=" admission ", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert get_case_matter_types_unique_count([c1, c2, c3]) == 2


def test_get_case_bureau_ids_unique_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="PGRC", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id=" PGRC ", matter_type="exam", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="AB", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert get_case_bureau_ids_unique_count([c1, c2, c3]) == 2


def test_get_case_ids_unique_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id=" c1 ", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert get_case_ids_unique_count([c1, c2, c3]) == 2


def test_get_candidate_names_unique_count():
    c1 = InstitutionCandidate(institution_id="i1", name="Alpha")
    c2 = InstitutionCandidate(institution_id="i2", name=" Alpha ")
    c3 = InstitutionCandidate(institution_id="i3", name="Beta")
    assert get_candidate_names_unique_count([c1, c2, c3]) == 2


def test_get_candidate_permanent_ids_unique_count():
    c1 = InstitutionCandidate(institution_id="i1", name="A", permanent_id="1-101")
    c2 = InstitutionCandidate(institution_id="i2", name="B", permanent_id=" 1-101 ")
    c3 = InstitutionCandidate(institution_id="i3", name="C", permanent_id="1-202")
    c4 = InstitutionCandidate(institution_id="i4", name="D", permanent_id=None)
    assert get_candidate_permanent_ids_unique_count([c1, c2, c3, c4]) == 2


def test_get_candidate_institution_ids_unique_count():
    c1 = InstitutionCandidate(institution_id="i1", name="A")
    c2 = InstitutionCandidate(institution_id=" i1 ", name="A dup")
    c3 = InstitutionCandidate(institution_id="i2", name="B")
    assert get_candidate_institution_ids_unique_count([c1, c2, c3]) == 2


def test_get_match_institution_ids_unique_count():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id=" i1 ", score=0.9, reason="alias")
    m3 = ResolutionMatch(institution_id="i2", score=0.7, reason="fuzzy")
    assert get_match_institution_ids_unique_count([m1, m2, m3]) == 2


def test_get_match_reasons_unique_count():
    m1 = ResolutionMatch(institution_id="i1", score=1.0, reason="exact")
    m2 = ResolutionMatch(institution_id="i2", score=0.9, reason=" exact ")
    m3 = ResolutionMatch(institution_id="i3", score=0.7, reason="fuzzy")
    assert get_match_reasons_unique_count([m1, m2, m3]) == 2


def test_get_case_external_refs_total_count():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=("R1", " ", "R2"), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="exam", external_refs=("R3",), description=None, received_at=now)
    assert get_case_external_refs_total_count([c1, c2]) == 3


def test_has_all_cases_with_matter_type():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="b1", matter_type="admission", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="b1", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert has_all_cases_with_matter_type([c1, c2], " admission ") is True
    assert has_all_cases_with_matter_type([c1, c3], "admission") is False
    assert has_all_cases_with_matter_type([], "admission") is False


def test_has_all_cases_with_bureau():
    now = dt.datetime(2026, 1, 10, tzinfo=dt.timezone.utc)
    c1 = CaseFacts(case_id="c1", bureau_id="PGRC", matter_type="admission", external_refs=(), description=None, received_at=now)
    c2 = CaseFacts(case_id="c2", bureau_id="PGRC", matter_type="exam", external_refs=(), description=None, received_at=now)
    c3 = CaseFacts(case_id="c3", bureau_id="AB", matter_type="exam", external_refs=(), description=None, received_at=now)
    assert has_all_cases_with_bureau([c1, c2], " PGRC ") is True
    assert has_all_cases_with_bureau([c1, c3], "PGRC") is False
    assert has_all_cases_with_bureau([], "PGRC") is False
