"""Section 6.1 core entities — Phase 1 (identity/RBAC/RLS/audit), Phase 2
(institution reference data), Phase 3 (case lifecycle) slices."""

import uuid
from datetime import date, datetime
from typing import Any

from sqlalchemy import (
    BigInteger,
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    Identity,
    Integer,
    String,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import ARRAY, JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.core.db import Base

# Section 4.1's 10 roles, exactly as named in the master prompt so they
# line up 1:1 with docs/decision-log.md and authz/policy.py.
ROLES = (
    "super_admin",
    "competent_authority",
    "senior_management",
    "bureau_head",
    "case_officer",
    "regional_officer",
    "nodal_pg_officer",
    "registry_operator",
    "auditor",
    "system",
)

# Section 4.1: "TOTP is mandatory for roles 1 to 4, 7 and 9" —
# super_admin, competent_authority, senior_management, bureau_head,
# nodal_pg_officer, auditor.
TOTP_REQUIRED_ROLES = frozenset(
    {"super_admin", "competent_authority", "senior_management", "bureau_head", "nodal_pg_officer", "auditor"}
)


def is_totp_required_for_role(role: str) -> bool:
    """Return True if TOTP MFA is mandatory for the given role."""
    return role in TOTP_REQUIRED_ROLES


def is_valid_role(role: str) -> bool:
    """Validate whether a role string is one of the recognized system roles."""
    return role in ROLES


def get_all_roles() -> list[str]:
    """Return a list of all recognized system roles."""
    return list(ROLES)


def get_totp_required_roles() -> list[str]:
    """Return a list of roles that strictly require TOTP MFA."""
    return list(TOTP_REQUIRED_ROLES)


CASE_STATUSES = (
    "pending",
    "under_process",
    "transferred",
    "escalated",
    "disposed",
    "withdrawn",
)
TERMINAL_CASE_STATUSES = frozenset({"disposed", "withdrawn"})


def is_terminal_status(status: str) -> bool:
    """Return True if case status represents a completed/terminal lifecycle state."""
    return status in TERMINAL_CASE_STATUSES


def is_active_case_status(status: str) -> bool:
    """Return True if case status represents an ongoing active workflow."""
    return status in CASE_STATUSES and status not in TERMINAL_CASE_STATUSES


DISPOSAL_TYPES = (
    "resolved",
    "rejected",
    "withdrawn",
    "transferred_out",
    "merged_duplicate",
)


def is_valid_disposal_type(dtype: str | None) -> bool:
    """Return True if disposal type is valid according to AICTE resolution vocabulary."""
    return dtype in DISPOSAL_TYPES


def get_all_disposal_types() -> tuple[str, ...]:
    """Return tuple of all valid disposal outcome types."""
    return DISPOSAL_TYPES


COMMUNICATION_CHANNELS = (
    "portal",
    "email",
    "sms",
    "physical_post",
)


def is_valid_communication_channel(channel: str | None) -> bool:
    """Return True if communication channel is recognized by notification dispatcher."""
    return channel in COMMUNICATION_CHANNELS


def get_all_communication_channels() -> tuple[str, ...]:
    """Return tuple of all supported citizen and institutional communication channels."""
    return COMMUNICATION_CHANNELS


ESCALATION_LEVELS = (
    "none",
    "bureau_head",
    "member_secretary",
    "chairman",
)


def is_valid_escalation_level(level: str | None) -> bool:
    """Return True if escalation level conforms to Section 6.2 hierarchy."""
    return level in ESCALATION_LEVELS


def get_all_escalation_levels() -> tuple[str, ...]:
    """Return tuple of all valid hierarchy escalation levels."""
    return ESCALATION_LEVELS


ALERT_SEVERITIES = (
    "critical",
    "error",
    "warning",
    "info",
)


def is_valid_alert_severity(severity: str | None) -> bool:
    """Return True if alert severity conforms to system notification vocabulary."""
    return severity in ALERT_SEVERITIES


def get_all_alert_severities() -> tuple[str, ...]:
    """Return tuple of all valid alert severity levels."""
    return ALERT_SEVERITIES


REPORT_FORMATS = (
    "json",
    "csv",
)


def is_valid_report_format(fmt: str | None) -> bool:
    """Return True if report format is a supported export target."""
    return fmt in REPORT_FORMATS


def get_all_report_formats() -> tuple[str, ...]:
    """Return tuple of all valid report format types."""
    return REPORT_FORMATS


SYNC_STATUSES = (
    "idle",
    "syncing",
    "synced",
    "failed",
)


def is_valid_sync_status(status: str | None) -> bool:
    """Return True if sync status conforms to integration pipeline states."""
    return status in SYNC_STATUSES


def get_all_sync_statuses() -> tuple[str, ...]:
    """Return tuple of all valid external synchronization states."""
    return SYNC_STATUSES


EVIDENCE_TYPES = (
    "document",
    "image",
    "audio",
    "video",
    "other",
)


def is_valid_evidence_type(etype: str | None) -> bool:
    """Return True if evidence attachment type conforms to grievance evidence schema."""
    return etype in EVIDENCE_TYPES


def get_all_evidence_types() -> tuple[str, ...]:
    """Return tuple of all valid evidence attachment types."""
    return EVIDENCE_TYPES


AUDIT_ACTIONS = (
    "create",
    "read",
    "update",
    "delete",
    "login",
    "export",
)


def is_valid_audit_action(action: str | None) -> bool:
    """Return True if audit action complies with immutable audit trail taxonomy."""
    return action in AUDIT_ACTIONS


def get_all_audit_actions() -> tuple[str, ...]:
    """Return tuple of all valid immutable audit trail actions."""
    return AUDIT_ACTIONS


SESSION_TERMINATION_REASONS = (
    "logout",
    "timeout",
    "revoked",
    "concurrent_login",
    "security_lockout",
)


def is_valid_session_termination_reason(reason: str | None) -> bool:
    """Return True if session termination reason conforms to Section 4.1 lifecycle events."""
    return reason in SESSION_TERMINATION_REASONS


def get_all_session_termination_reasons() -> tuple[str, ...]:
    """Return tuple of all valid session termination reasons."""
    return SESSION_TERMINATION_REASONS


NOTIFICATION_STATUSES = (
    "queued",
    "sent",
    "delivered",
    "failed",
    "bounced",
)


def is_valid_notification_status(status: str | None) -> bool:
    """Return True if notification status conforms to dispatcher lifecycle states."""
    return status in NOTIFICATION_STATUSES


def get_all_notification_statuses() -> tuple[str, ...]:
    """Return tuple of all valid notification delivery statuses."""
    return NOTIFICATION_STATUSES


GRIEVANCE_SEVERITIES = (
    "urgent",
    "high",
    "medium",
    "low",
)


def is_valid_grievance_severity(sev: str | None) -> bool:
    """Return True if grievance severity matches defined prioritization tiers."""
    return sev in GRIEVANCE_SEVERITIES


def get_all_grievance_severities() -> tuple[str, ...]:
    """Return all valid grievance severity tiers."""
    return GRIEVANCE_SEVERITIES


TRANSFER_STATUSES = (
    "proposed",
    "accepted",
    "rejected",
    "cancelled",
)


def is_valid_transfer_status(status: str | None) -> bool:
    """Return True if status matches defined inter-bureau case transfer states."""
    return status in TRANSFER_STATUSES


def get_all_transfer_statuses() -> tuple[str, ...]:
    """Return all valid inter-bureau case transfer statuses."""
    return TRANSFER_STATUSES


REMINDER_FREQUENCIES = (
    "daily",
    "weekly",
    "escalated",
    "none",
)


def is_valid_reminder_frequency(freq: str | None) -> bool:
    """Return True if reminder frequency matches supported schedules."""
    return freq in REMINDER_FREQUENCIES


def get_all_reminder_frequencies() -> tuple[str, ...]:
    """Return all supported reminder frequencies."""
    return REMINDER_FREQUENCIES


DOCUMENT_TYPES = (
    "petition",
    "affidavit",
    "fee_receipt",
    "marksheet",
    "correspondence",
    "order",
)


def is_valid_document_type(doc_type: str | None) -> bool:
    """Return True if document type matches canonical attachment classifications."""
    return doc_type in DOCUMENT_TYPES


def get_all_document_types() -> tuple[str, ...]:
    """Return all valid document attachment classifications."""
    return DOCUMENT_TYPES


SLA_BREACH_SEVERITIES = (
    "warning",
    "breached",
    "critical",
)


def is_valid_sla_breach_severity(sev: str | None) -> bool:
    """Return True if SLA breach severity matches defined escalation levels."""
    return sev in SLA_BREACH_SEVERITIES


def get_all_sla_breach_severities() -> tuple[str, ...]:
    """Return all defined SLA breach severity tiers."""
    return SLA_BREACH_SEVERITIES


EXPORT_SCOPES = (
    "filtered",
    "all_bureau",
    "selected",
)


def is_valid_export_scope(scope: str | None) -> bool:
    """Return True if export scope matches supported export boundaries."""
    return scope in EXPORT_SCOPES


def get_all_export_scopes() -> tuple[str, ...]:
    """Return all supported report export scopes."""
    return EXPORT_SCOPES


RETENTION_POLICIES = (
    "standard_7y",
    "extended_10y",
    "permanent",
)


def is_valid_retention_policy(policy: str | None) -> bool:
    """Return True if retention policy matches defined archival tiers."""
    return policy in RETENTION_POLICIES


def get_all_retention_policies() -> tuple[str, ...]:
    """Return all supported archival retention policies."""
    return RETENTION_POLICIES


INTEGRATION_MODES = (
    "webhook",
    "polling",
    "manual_csv",
    "api_sync",
)


def is_valid_integration_mode(mode: str | None) -> bool:
    """Return True if integration mode matches supported ingestion channels."""
    return mode in INTEGRATION_MODES


def get_all_integration_modes() -> tuple[str, ...]:
    """Return all supported external integration ingestion modes."""
    return INTEGRATION_MODES


VERIFICATION_METHODS = (
    "totp",
    "email_otp",
    "manual_review",
    "digilocker",
)


def is_valid_verification_method(method: str | None) -> bool:
    """Return True if verification method matches supported identity assurance channels."""
    return method in VERIFICATION_METHODS


def get_all_verification_methods() -> tuple[str, ...]:
    """Return all supported identity verification methods."""
    return VERIFICATION_METHODS


DIGEST_INTERVALS = (
    "hourly",
    "daily",
    "weekly",
    "disabled",
)


def is_valid_digest_interval(interval: str | None) -> bool:
    """Return True if digest interval matches supported notification cadences."""
    return interval in DIGEST_INTERVALS


def get_all_digest_intervals() -> tuple[str, ...]:
    """Return all supported notification digest intervals."""
    return DIGEST_INTERVALS


APPEAL_STATUSES = (
    "filed",
    "under_review",
    "upheld",
    "overturned",
    "withdrawn",
)


def is_valid_appeal_status(status: str | None) -> bool:
    """Return True if appeal status matches defined adjudication lifecycle states."""
    return status in APPEAL_STATUSES


def get_all_appeal_statuses() -> tuple[str, ...]:
    """Return all valid appeal adjudication lifecycle statuses."""
    return APPEAL_STATUSES


WEBHOOK_EVENT_TYPES = (
    "case.created",
    "case.updated",
    "case.disposed",
    "overlap.detected",
)


def is_valid_webhook_event_type(event_type: str | None) -> bool:
    """Return True if webhook event type matches supported outbox notifications."""
    return event_type in WEBHOOK_EVENT_TYPES


def get_all_webhook_event_types() -> tuple[str, ...]:
    """Return all supported outbox webhook event types."""
    return WEBHOOK_EVENT_TYPES


ALERT_CHANNELS = (
    "in_app",
    "email",
    "sms",
    "webhook",
)


def is_valid_alert_channel(channel: str | None) -> bool:
    """Return True if alert channel matches supported notification delivery paths."""
    return channel in ALERT_CHANNELS


def get_all_alert_channels() -> tuple[str, ...]:
    """Return all supported alert delivery channels."""
    return ALERT_CHANNELS


CASE_LINK_TYPES = (
    "duplicate",
    "related",
    "parent",
    "child",
    "transferred_from",
)


def is_valid_case_link_type(link_type: str | None) -> bool:
    """Return True if link_type matches defined inter-case relationship kinds."""
    return link_type in CASE_LINK_TYPES


def get_all_case_link_types() -> tuple[str, ...]:
    """Return all defined inter-case link relationship types."""
    return CASE_LINK_TYPES


OUTBOX_EVENT_STATUSES = (
    "pending",
    "relayed",
    "failed",
    "dead_letter",
)


def is_valid_outbox_event_status(status: str | None) -> bool:
    """Return True if outbox event status matches defined relay lifecycle states."""
    return status in OUTBOX_EVENT_STATUSES


def get_all_outbox_event_statuses() -> tuple[str, ...]:
    """Return all defined outbox event relay statuses."""
    return OUTBOX_EVENT_STATUSES


INSTITUTION_VERIFICATION_STATUSES = (
    "unverified",
    "pending_review",
    "verified",
    "rejected",
)


def is_valid_institution_verification_status(status: str | None) -> bool:
    """Return True if status matches defined institution verification states."""
    return status in INSTITUTION_VERIFICATION_STATUSES


def get_all_institution_verification_statuses() -> tuple[str, ...]:
    """Return all defined institution verification statuses."""
    return INSTITUTION_VERIFICATION_STATUSES


ATTACHMENT_STATUSES = (
    "uploaded",
    "scanned_clean",
    "quarantined",
    "deleted",
)


def is_valid_attachment_status(status: str | None) -> bool:
    """Return True if attachment status matches defined file scan lifecycle states."""
    return status in ATTACHMENT_STATUSES


def get_all_attachment_statuses() -> tuple[str, ...]:
    """Return all defined attachment file scan statuses."""
    return ATTACHMENT_STATUSES


QUEUE_PRIORITIES = (
    "immediate",
    "high",
    "standard",
    "deferred",
)


def is_valid_queue_priority(priority: str | None) -> bool:
    """Return True if queue priority matches defined background job lanes."""
    return priority in QUEUE_PRIORITIES


def get_all_queue_priorities() -> tuple[str, ...]:
    """Return all defined background job queue priorities."""
    return QUEUE_PRIORITIES


AUDIT_OUTCOMES = (
    "success",
    "denied",
    "error",
)


def is_valid_audit_outcome(outcome: str | None) -> bool:
    """Return True if audit outcome matches canonical authorization/execution results."""
    return outcome in AUDIT_OUTCOMES


def get_all_audit_outcomes() -> tuple[str, ...]:
    """Return all canonical audit log outcome values."""
    return AUDIT_OUTCOMES


TOKEN_SCOPES = (
    "read",
    "write",
    "admin",
    "webhook",
)


def is_valid_token_scope(scope: str | None) -> bool:
    """Return True if API token scope matches defined capability tiers."""
    return scope in TOKEN_SCOPES


def get_all_token_scopes() -> tuple[str, ...]:
    """Return all defined API token capability scopes."""
    return TOKEN_SCOPES


RATE_LIMIT_TIERS = (
    "strict",
    "standard",
    "elevated",
    "unlimited",
)


def is_valid_rate_limit_tier(tier: str | None) -> bool:
    """Return True if rate limit tier matches defined API throttling profiles."""
    return tier in RATE_LIMIT_TIERS


def get_all_rate_limit_tiers() -> tuple[str, ...]:
    """Return all defined API rate limit throttling tiers."""
    return RATE_LIMIT_TIERS


DASHBOARD_WIDGET_TYPES = (
    "kpi_card",
    "bar_chart",
    "gauge",
    "queue_table",
    "timeline",
)


def is_valid_dashboard_widget_type(widget_type: str | None) -> bool:
    """Return True if widget type matches supported dashboard visualization modules."""
    return widget_type in DASHBOARD_WIDGET_TYPES


def get_all_dashboard_widget_types() -> tuple[str, ...]:
    """Return all supported dashboard widget visualization types."""
    return DASHBOARD_WIDGET_TYPES


FEATURE_FLAG_STATES = (
    "enabled",
    "disabled",
    "canary",
    "rollback",
)


def is_valid_feature_flag_state(state: str | None) -> bool:
    """Return True if feature flag state matches supported rollout phases."""
    return state in FEATURE_FLAG_STATES


def get_all_feature_flag_states() -> tuple[str, ...]:
    """Return all supported feature flag rollout states."""
    return FEATURE_FLAG_STATES


SLA_STATUSES = (
    "on_track",
    "at_risk",
    "breached",
    "paused",
)


def is_valid_sla_status(status: str | None) -> bool:
    """Return True if SLA status matches defined service-level tracking states."""
    return status in SLA_STATUSES


def get_all_sla_statuses() -> tuple[str, ...]:
    """Return all defined SLA tracking statuses."""
    return SLA_STATUSES


REPORT_DELIVERY_METHODS = (
    "download",
    "email",
    "s3_export",
    "webhook",
)


def is_valid_report_delivery_method(method: str | None) -> bool:
    """Return True if delivery method matches supported report distribution channels."""
    return method in REPORT_DELIVERY_METHODS


def get_all_report_delivery_methods() -> tuple[str, ...]:
    """Return all supported report delivery distribution channels."""
    return REPORT_DELIVERY_METHODS


CONSENT_STATUSES = (
    "granted",
    "revoked",
    "expired",
    "pending",
)


def is_valid_consent_status(status: str | None) -> bool:
    """Return True if consent status matches defined data-sharing states."""
    return status in CONSENT_STATUSES


def get_all_consent_statuses() -> tuple[str, ...]:
    """Return all defined data-sharing consent statuses."""
    return CONSENT_STATUSES


IMPORT_JOB_STATUSES = (
    "queued",
    "running",
    "completed",
    "failed",
    "partial",
)


def is_valid_import_job_status(status: str | None) -> bool:
    """Return True if import job status matches supported bulk ingestion states."""
    return status in IMPORT_JOB_STATUSES


def get_all_import_job_statuses() -> tuple[str, ...]:
    """Return all supported bulk import job lifecycle statuses."""
    return IMPORT_JOB_STATUSES


SORT_DIRECTIONS = (
    "asc",
    "desc",
)


def is_valid_sort_direction(direction: str | None) -> bool:
    """Return True if sort direction matches canonical ordering keywords."""
    return direction in SORT_DIRECTIONS


def get_all_sort_directions() -> tuple[str, ...]:
    """Return all canonical query sort direction values."""
    return SORT_DIRECTIONS


DATE_PRESETS = (
    "today",
    "yesterday",
    "last_7d",
    "last_30d",
    "this_month",
    "custom",
)


def is_valid_date_preset(preset: str | None) -> bool:
    """Return True if date preset matches supported dashboard filter ranges."""
    return preset in DATE_PRESETS


def get_all_date_presets() -> tuple[str, ...]:
    """Return all supported dashboard date filter presets."""
    return DATE_PRESETS


HEALTH_STATUSES = (
    "healthy",
    "degraded",
    "unhealthy",
)


def is_valid_health_status(status: str | None) -> bool:
    """Return True if health status matches canonical service probe states."""
    return status in HEALTH_STATUSES


def get_all_health_statuses() -> tuple[str, ...]:
    """Return all canonical service health probe statuses."""
    return HEALTH_STATUSES


MASKING_MODES = (
    "full",
    "partial",
    "last_four",
    "none",
)


def is_valid_masking_mode(mode: str | None) -> bool:
    """Return True if masking mode matches supported PII redaction levels."""
    return mode in MASKING_MODES


def get_all_masking_modes() -> tuple[str, ...]:
    """Return all supported PII redaction masking modes."""
    return MASKING_MODES


NOTIFICATION_PRIORITIES = (
    "urgent",
    "high",
    "normal",
    "low",
)


def is_valid_notification_priority(priority: str | None) -> bool:
    """Return True if notification priority matches defined dispatch tiers."""
    return priority in NOTIFICATION_PRIORITIES


def get_all_notification_priorities() -> tuple[str, ...]:
    """Return all defined notification dispatch priority tiers."""
    return NOTIFICATION_PRIORITIES


LOG_LEVELS = (
    "debug",
    "info",
    "warning",
    "error",
    "critical",
)


def is_valid_log_level(level: str | None) -> bool:
    """Return True if log level matches standard diagnostic severity names."""
    return level in LOG_LEVELS


def get_all_log_levels() -> tuple[str, ...]:
    """Return all standard diagnostic log levels."""
    return LOG_LEVELS


WEBHOOK_DELIVERY_STATUSES = (
    "pending",
    "delivered",
    "retrying",
    "failed",
)


def is_valid_webhook_delivery_status(status: str | None) -> bool:
    """Return True if webhook delivery status matches supported dispatch states."""
    return status in WEBHOOK_DELIVERY_STATUSES


def get_all_webhook_delivery_statuses() -> tuple[str, ...]:
    """Return all supported webhook delivery dispatch statuses."""
    return WEBHOOK_DELIVERY_STATUSES


SEARCH_OPERATORS = (
    "eq",
    "neq",
    "contains",
    "starts_with",
    "in",
    "gte",
    "lte",
)


def is_valid_search_operator(op: str | None) -> bool:
    """Return True if op matches supported saved-view query filter operators."""
    return op in SEARCH_OPERATORS


def get_all_search_operators() -> tuple[str, ...]:
    """Return all supported saved-view query filter operators."""
    return SEARCH_OPERATORS


EXPORT_FORMATS = (
    "csv",
    "xlsx",
    "pdf",
    "json",
)


def is_valid_export_format(fmt: str | None) -> bool:
    """Return True if fmt matches supported case export file formats."""
    return fmt in EXPORT_FORMATS


def get_all_export_formats() -> tuple[str, ...]:
    """Return all supported case export file formats."""
    return EXPORT_FORMATS


TIMEZONE_MODES = (
    "utc",
    "ist",
    "local",
)


def is_valid_timezone_mode(mode: str | None) -> bool:
    """Return True if mode matches supported display timezone preferences."""
    return mode in TIMEZONE_MODES


def get_all_timezone_modes() -> tuple[str, ...]:
    """Return all supported display timezone modes."""
    return TIMEZONE_MODES


THEME_MODES = (
    "light",
    "dark",
    "system",
)


def is_valid_theme_mode(mode: str | None) -> bool:
    """Return True if mode matches supported UI theme preferences."""
    return mode in THEME_MODES


def get_all_theme_modes() -> tuple[str, ...]:
    """Return all supported UI theme preference modes."""
    return THEME_MODES


PAGINATION_DEFAULTS = (
    10,
    20,
    50,
    100,
)


def is_valid_page_size(size: int | None) -> bool:
    """Return True if size matches supported table pagination page sizes."""
    return size in PAGINATION_DEFAULTS


def get_all_page_sizes() -> tuple[int, ...]:
    """Return all supported table pagination page sizes."""
    return PAGINATION_DEFAULTS


MIME_TYPE_GROUPS = (
    "pdf",
    "image",
    "spreadsheet",
    "text",
)


def is_valid_mime_type_group(group: str | None) -> bool:
    """Return True if group matches supported attachment MIME categories."""
    return group in MIME_TYPE_GROUPS


def get_all_mime_type_groups() -> tuple[str, ...]:
    """Return all supported attachment MIME type categories."""
    return MIME_TYPE_GROUPS


LOCALE_CODES = (
    "en",
    "hi",
    "ta",
)


def is_valid_locale_code(code: str | None) -> bool:
    """Return True if code matches supported UI localization language codes."""
    return code in LOCALE_CODES


def get_all_locale_codes() -> tuple[str, ...]:
    """Return all supported UI localization language codes."""
    return LOCALE_CODES


AUTH_EVENT_TYPES = (
    "login_success",
    "login_failed",
    "logout",
    "totp_enrolled",
    "session_revoked",
)


def is_valid_auth_event_type(event_type: str | None) -> bool:
    """Return True if event_type matches canonical authentication audit events."""
    return event_type in AUTH_EVENT_TYPES


def get_all_auth_event_types() -> tuple[str, ...]:
    """Return all canonical authentication audit event types."""
    return AUTH_EVENT_TYPES


INTEGRATION_STATUSES = (
    "active",
    "paused",
    "error",
    "disabled",
)


def is_valid_integration_status(status: str | None) -> bool:
    """Return True if integration status matches supported connector health states."""
    return status in INTEGRATION_STATUSES


def get_all_integration_statuses() -> tuple[str, ...]:
    """Return all supported external integration connector statuses."""
    return INTEGRATION_STATUSES


RESOLUTION_OUTCOMES = (
    "matched",
    "ambiguous",
    "unresolved",
    "manual_override",
)


def is_valid_resolution_outcome(outcome: str | None) -> bool:
    """Return True if resolution outcome matches supported entity matching states."""
    return outcome in RESOLUTION_OUTCOMES


def get_all_resolution_outcomes() -> tuple[str, ...]:
    """Return all supported institution entity resolution outcomes."""
    return RESOLUTION_OUTCOMES


WEBHOOK_RETRY_POLICIES = (
    "exponential_backoff",
    "fixed_interval",
    "no_retry",
)


def is_valid_webhook_retry_policy(policy: str | None) -> bool:
    """Return True if retry policy matches supported webhook delivery backoff strategies."""
    return policy in WEBHOOK_RETRY_POLICIES


def get_all_webhook_retry_policies() -> tuple[str, ...]:
    """Return all supported webhook delivery retry backoff policies."""
    return WEBHOOK_RETRY_POLICIES


CASE_SLA_TIERS = (
    "tier_1_24h",
    "tier_2_72h",
    "tier_3_7d",
    "tier_4_15d",
)


def is_valid_case_sla_tier(tier: str | None) -> bool:
    """Return True if SLA tier matches defined case turnaround window classifications."""
    return tier in CASE_SLA_TIERS


def get_all_case_sla_tiers() -> tuple[str, ...]:
    """Return all defined case turnaround SLA tiers."""
    return CASE_SLA_TIERS


DIGEST_RECIPIENT_SCOPES = (
    "bureau_head",
    "regional_officer",
    "senior_management",
    "all_officers",
)


def is_valid_digest_recipient_scope(scope: str | None) -> bool:
    """Return True if scope matches supported digest notification recipient scopes."""
    return scope in DIGEST_RECIPIENT_SCOPES


def get_all_digest_recipient_scopes() -> tuple[str, ...]:
    """Return all supported digest notification recipient scopes."""
    return DIGEST_RECIPIENT_SCOPES


AUDIT_RETENTION_TIERS = (
    "standard_1y",
    "regulatory_5y",
    "permanent",
)


def is_valid_audit_retention_tier(tier: str | None) -> bool:
    """Return True if tier matches supported audit log retention classifications."""
    return tier in AUDIT_RETENTION_TIERS


def get_all_audit_retention_tiers() -> tuple[str, ...]:
    """Return all supported audit log retention tiers."""
    return AUDIT_RETENTION_TIERS


NOTIFICATION_CHANNEL_PRIORITIES = (
    "immediate",
    "batched",
    "digest_only",
)


def is_valid_notification_channel_priority(priority: str | None) -> bool:
    """Return True if priority matches supported notification channel delivery priorities."""
    return priority in NOTIFICATION_CHANNEL_PRIORITIES


def get_all_notification_channel_priorities() -> tuple[str, ...]:
    """Return all supported notification channel delivery priorities."""
    return NOTIFICATION_CHANNEL_PRIORITIES


DATA_CLASSIFICATION_LEVELS = (
    "public",
    "internal",
    "confidential",
    "restricted",
)


def is_valid_data_classification_level(level: str | None) -> bool:
    """Return True if level matches supported data classification tiers."""
    return level in DATA_CLASSIFICATION_LEVELS


def get_all_data_classification_levels() -> tuple[str, ...]:
    """Return all supported data classification tiers."""
    return DATA_CLASSIFICATION_LEVELS


WORKFLOW_TRIGGER_TYPES = (
    "manual",
    "scheduled",
    "webhook",
    "event_driven",
)


def is_valid_workflow_trigger_type(trigger_type: str | None) -> bool:
    """Return True if trigger_type matches supported workflow trigger mechanisms."""
    return trigger_type in WORKFLOW_TRIGGER_TYPES


def get_all_workflow_trigger_types() -> tuple[str, ...]:
    """Return all supported workflow trigger mechanisms."""
    return WORKFLOW_TRIGGER_TYPES


ESCALATION_REASONS = (
    "sla_breach",
    "high_severity",
    "manual_override",
    "repeated_overlap",
)


def is_valid_escalation_reason(reason: str | None) -> bool:
    """Return True if reason matches defined case escalation reason codes."""
    return reason in ESCALATION_REASONS


def get_all_escalation_reasons() -> tuple[str, ...]:
    """Return all defined case escalation reason codes."""
    return ESCALATION_REASONS


INTEGRATION_AUTH_MODES = (
    "hmac_sha256",
    "bearer_token",
    "mutual_tls",
    "api_key",
)


def is_valid_integration_auth_mode(mode: str | None) -> bool:
    """Return True if mode matches supported external integration auth mechanisms."""
    return mode in INTEGRATION_AUTH_MODES


def get_all_integration_auth_modes() -> tuple[str, ...]:
    """Return all supported external integration authentication modes."""
    return INTEGRATION_AUTH_MODES


EVIDENCE_VERIFICATION_STATES = (
    "unverified",
    "pending_review",
    "verified",
    "rejected",
)


def is_valid_evidence_verification_state(state: str | None) -> bool:
    """Return True if state matches supported evidence verification lifecycle states."""
    return state in EVIDENCE_VERIFICATION_STATES


def get_all_evidence_verification_states() -> tuple[str, ...]:
    """Return all supported evidence verification lifecycle states."""
    return EVIDENCE_VERIFICATION_STATES













class Bureau(Base):
    """Section 1.2 "Organisation master": Bureau or Cell. Admin-editable
    and versioned in spirit (full version history is a Phase 2+ add —
    see docs/limitations.md); seeded from official pages with
    provenance, never treated as a single source of truth given
    Section 15's documented disagreement between sources."""

    __tablename__ = "bureaus"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    kind: Mapped[str] = mapped_column(String(10), nullable=False)  # 'bureau' | 'cell'
    data_origin: Mapped[str] = mapped_column(String(20), nullable=False, default="user_entered")
    source_name: Mapped[str | None] = mapped_column(String(200))
    source_url: Mapped[str | None] = mapped_column(String(500))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class RegionalOffice(Base):
    __tablename__ = "regional_offices"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    data_origin: Mapped[str] = mapped_column(String(20), nullable=False, default="user_entered")
    source_name: Mapped[str | None] = mapped_column(String(200))
    source_url: Mapped[str | None] = mapped_column(String(500))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String(320), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(300), nullable=False)
    role: Mapped[str] = mapped_column(String(30), nullable=False)
    display_name: Mapped[str] = mapped_column(String(200), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    totp_secret: Mapped[str | None] = mapped_column(String(64))
    totp_enrolled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    # Section 4.1 lockout: 5 failures / 10 minutes, configurable later
    # (Phase 2 admin console) — hardcoded threshold for now, see
    # core/config.py.
    failed_login_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    locked_until: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    assignments: Mapped[list["UserAssignment"]] = relationship(back_populates="user")


class UserAssignment(Base):
    """Section 4.1 `user_assignments`: a user to a Bureau and/or Region
    with a role context. A user may hold more than one assignment (e.g.
    case_officer in RB *and* PGRC is unusual but not forbidden by the
    problem statement, so this is many-to-many, not a single FK on
    `users`)."""

    __tablename__ = "user_assignments"
    __table_args__ = (UniqueConstraint("user_id", "bureau_id", "region_id", name="uq_user_assignment"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    bureau_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("bureaus.id", ondelete="CASCADE"))
    region_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("regional_offices.id", ondelete="CASCADE")
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    user: Mapped["User"] = relationship(back_populates="assignments")


class RefreshTokenFamily(Base):
    """Section 4.1/7.4: 7-day rotating refresh token with family
    revocation. `current_version` increments on every successful
    refresh; a refresh token presenting a stale version means reuse of
    an already-rotated-away token, which revokes the whole family."""

    __tablename__ = "refresh_token_families"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    current_version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    revoked: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    device_label: Mapped[str | None] = mapped_column(String(200))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_used_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class AuditLogEntry(Base):
    """Section 7.4/M14: hash-chained, append-only. `icm_app` is never
    granted UPDATE/DELETE on this table (infra/initdb + the Phase 1
    migration's GRANTs) — a trigger additionally rejects both at the DB
    level so the guarantee doesn't depend solely on the app never doing
    it (Section 6.3's "no code path" discipline applied to audit rows
    too)."""

    __tablename__ = "audit_log"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    # Monotonic ordering key, separate from created_at: Postgres's now()
    # returns the same value for every statement in one transaction, so
    # multiple entries appended together (a real case — e.g. a case
    # action that writes several audit rows atomically, Section 6.3)
    # would tie on created_at and sort unstably, silently breaking the
    # hash chain's "previous row" lookup. A BIGSERIAL is allocated at
    # INSERT time regardless of transaction, so it's always strictly
    # ordered (found via a real failing test, not anticipated in
    # advance — see docs/decision-log.md).
    seq: Mapped[int] = mapped_column(BigInteger, Identity(always=False), nullable=False, unique=True)
    actor_user_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    actor_role: Mapped[str] = mapped_column(String(30), nullable=False)
    action: Mapped[str] = mapped_column(String(100), nullable=False)
    resource_type: Mapped[str] = mapped_column(String(50), nullable=False)
    resource_id: Mapped[str] = mapped_column(String(100), nullable=False)
    request_id: Mapped[str | None] = mapped_column(String(100))
    prev_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    row_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class LoginAttempt(Base):
    """Rate-limit/lockout audit trail, separate from AuditLogEntry
    because this is high-volume and queried differently (by email+time
    window), not part of the tamper-evident chain."""

    __tablename__ = "login_attempts"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String(320), nullable=False)
    success: Mapped[bool] = mapped_column(Boolean, nullable=False)
    reason: Mapped[str | None] = mapped_column(String(100))
    ip_prefix: Mapped[str | None] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


# --- Phase 2: institution reference data + import pipeline (M2, Section
# 1.2/1.3). Every non-user-typed row carries the provenance fields
# Section 1.3 requires (data_origin, source_name, source_url,
# retrieved_at via created_at, source_checksum via the owning
# import_job's source_document, verified_by/verified_at).

PERMANENT_ID_REGEX = r"^1-\d{6,12}$"  # Section 15: configurable, UNVERIFIED exact format


class SourceDocument(Base):
    """Section 6.1: the uploaded file an import job was parsed from.
    `sha256` is the provenance `source_checksum` Section 1.3 requires."""

    __tablename__ = "source_documents"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    filename: Mapped[str] = mapped_column(String(300), nullable=False)
    content_type: Mapped[str] = mapped_column(String(100), nullable=False)
    sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    uploaded_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    source_name: Mapped[str] = mapped_column(String(200), nullable=False)
    source_url: Mapped[str | None] = mapped_column(String(500))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ImportJob(Base):
    """Section 5/M2: one CSV/XLSX upload. `status` moves
    previewed -> committed (or stays previewed/discarded) — rows are
    never written to `institutions` until a human commits, per Section
    1.4's "human-validate before activation"."""

    __tablename__ = "import_jobs"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source_document_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("source_documents.id"), nullable=False
    )
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="previewed")
    row_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    error_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    committed_by: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id"))
    committed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class ImportJobRow(Base):
    """One parsed CSV/XLSX row with its computed diff against any
    existing institution (matched by permanent_id) — this is what the
    review UI's diff view (Phase 2 gate) actually shows."""

    __tablename__ = "import_job_rows"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    import_job_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("import_jobs.id", ondelete="CASCADE"))
    row_number: Mapped[int] = mapped_column(Integer, nullable=False)
    raw_data: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False)
    parsed_permanent_id: Mapped[str | None] = mapped_column(String(20))
    action: Mapped[str] = mapped_column(String(20), nullable=False)  # create|update|unchanged|error
    diff: Mapped[dict[str, Any] | None] = mapped_column(JSONB)
    error_message: Mapped[str | None] = mapped_column(String(500))
    institution_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("institutions.id"))


class Institution(Base):
    """Section 6.1/M2. `status` is `pending_review` until a human
    verifies it (Section 1.4), separate from whether it was just
    created or updated by an import."""

    __tablename__ = "institutions"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    permanent_id: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(300), nullable=False)
    address: Mapped[str | None] = mapped_column(String(500))
    state: Mapped[str | None] = mapped_column(String(100))
    district: Mapped[str | None] = mapped_column(String(100))
    region_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("regional_offices.id"))
    programmes: Mapped[str | None] = mapped_column(String(500))
    approved_intake: Mapped[int | None] = mapped_column(Integer)

    status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending_review")

    data_origin: Mapped[str] = mapped_column(String(20), nullable=False)
    source_name: Mapped[str] = mapped_column(String(200), nullable=False)
    source_url: Mapped[str | None] = mapped_column(String(500))
    import_job_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("import_jobs.id"))
    verified_by: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id"))
    verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class InstitutionAlias(Base):
    """Section 8.1's institution-resolution matching will consume these
    (Phase 4) — created here because Section 5/M2 asks for "alias
    management" as part of the registry itself, not the overlap engine.
    No matching logic reads this table yet; it is simply storage plus a
    minimal add/list endpoint this phase (see docs/limitations.md)."""

    __tablename__ = "institution_aliases"
    __table_args__ = (UniqueConstraint("institution_id", "alias_name", name="uq_institution_alias"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    institution_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("institutions.id", ondelete="CASCADE"), nullable=False
    )
    alias_name: Mapped[str] = mapped_column(String(300), nullable=False)
    added_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


# --- Phase 3: case lifecycle (M3/M4, Section 6.2/6.3). `cases` is a
# deterministic projection of `case_events` — Section 6.3's "no code
# path updates cases.status directly" — rebuilt by
# scripts/rebuild_projection.py and checked against live state by the
# Phase 3 gate's "projection replay equality" test.

# Section 6.1: PGRC's own stated scope, seeded as "matter type" exactly —
# sub-category refinement is an admin-console feature not built this
# phase (Section 6.1, docs/limitations.md).
MATTER_TYPES = (
    "student_faculty_stakeholder_complaint",
    "cpgrams_grievance",
    "ragging",
    "norm_violation",
    "vip_ministry_reference",
    "court_case",
    "parliament_question",
    "rti",
    "miscellaneous",
)


def is_valid_matter_type(matter_type: str) -> bool:
    """Validate whether a matter type is in the canonical PGRC matter types list."""
    return matter_type in MATTER_TYPES


def get_all_matter_types() -> list[str]:
    """Return all canonical PGRC matter types."""
    return list(MATTER_TYPES)


CONFIDENTIAL_MATTER_TYPES = frozenset({"ragging", "vip_ministry_reference"})


def is_confidential_matter_type(matter_type: str) -> bool:
    """Return True if matter type is flagged confidential by policy default."""
    return matter_type in CONFIDENTIAL_MATTER_TYPES


SOURCE_CHANNELS = ("letter", "email", "cpgrams", "walk_in", "phone", "other")


def is_valid_source_channel(source_channel: str) -> bool:
    """Validate whether a channel is in recognized source channels list."""
    return source_channel in SOURCE_CHANNELS


def get_all_source_channels() -> list[str]:
    """Return list of all recognized case source channels."""
    return list(SOURCE_CHANNELS)


PRIORITIES = ("standard", "priority")


def is_valid_priority(priority: str) -> bool:
    """Validate whether priority is one of the recognized priority levels."""
    return priority in PRIORITIES


def get_all_priorities() -> list[str]:
    """Return list of recognized case priority levels."""
    return list(PRIORITIES)





CASE_STATUSES = ("pending", "under_process", "transferred", "escalated", "disposed")

# Section 4.3/6.3's full event vocabulary — Phase 3 implements this
# subset; others (link/unlink, propose-disposal as distinct from
# approve/dispose) are noted in docs/limitations.md.
EVENT_TYPES = (
    "registered",
    "assigned",
    "reassigned",
    "remark_added",
    "transfer_proposed",
    "transfer_accepted",
    "transfer_rejected",
    "escalated",
    "disposed",
    "reopened",
)


class Case(Base):
    """The projection. Every column here is Section 4.3's T1
    "coordination metadata" — no free-text content lives here by
    design, so `cases` can be broadly readable (every authenticated
    official) without a T1/T2 leak; content (remarks) lives in
    `case_events`, which has its own, narrower RLS policy."""

    __tablename__ = "cases"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    seq: Mapped[int] = mapped_column(BigInteger, Identity(always=False), nullable=False, unique=True)
    case_number: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)

    matter_type: Mapped[str] = mapped_column(String(50), nullable=False)
    source_channel: Mapped[str] = mapped_column(String(30), nullable=False)
    priority: Mapped[str] = mapped_column(String(20), nullable=False, default="standard")
    confidential: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    external_refs: Mapped[list[str]] = mapped_column(ARRAY(String), nullable=False, default=list)

    status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending")
    received_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    expected_disposal_date: Mapped[date | None] = mapped_column(Date)
    disposed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    disposal_type: Mapped[str | None] = mapped_column(String(50))

    assigned_bureau_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("bureaus.id"))
    assigned_officer_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id"))

    last_action_type: Mapped[str] = mapped_column(String(30), nullable=False, default="registered")
    last_action_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    next_action_required: Mapped[str | None] = mapped_column(String(300))

    registered_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class CaseInstitutionLink(Base):
    """Section 5/M3: "multi-institution cases" — a case names one or
    more institutions."""

    __tablename__ = "case_institution_links"
    __table_args__ = (UniqueConstraint("case_id", "institution_id", name="uq_case_institution"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    case_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False)
    institution_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("institutions.id", ondelete="CASCADE"), nullable=False
    )


class CaseEvent(Base):
    """Section 6.3: append-only (no UPDATE/DELETE grant + a trigger, same
    discipline as `audit_log`). This is where T2 case *content* actually
    lives (`remark`) — RLS here is the real T1/T2 boundary, not `cases`.
    """

    __tablename__ = "case_events"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    seq: Mapped[int] = mapped_column(BigInteger, Identity(always=False), nullable=False, unique=True)
    case_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False)
    event_type: Mapped[str] = mapped_column(String(30), nullable=False)
    actor_user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    actor_role: Mapped[str] = mapped_column(String(30), nullable=False)
    payload: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False, default=dict)
    remark: Mapped[str | None] = mapped_column(String(4000))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class CaseTransfer(Base):
    """Section 4/M4: propose/accept/reject, a first-class view, not just
    an event payload — so "transfers awaiting acceptance" (Section 9.6
    tile) can be queried directly once that tile is built (Phase 6)."""

    __tablename__ = "case_transfers"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    case_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False)
    from_bureau_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("bureaus.id"), nullable=False)
    to_bureau_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("bureaus.id"), nullable=False)
    state: Mapped[str] = mapped_column(String(20), nullable=False, default="proposed")
    reason: Mapped[str | None] = mapped_column(String(1000))
    proposed_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    proposed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    resolved_by: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id"))
    resolved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


# --- Phase 4: overlap detection + coordination (Section 8). Mirrors the
# T1/T2 split from Phase 3: `overlap_groups`/`overlap_candidates` carry
# only structured, non-sensitive fields (a score, a level, a list of
# short machine-generated reason strings — never raw complaint text),
# so they can be broadly visible like `cases` itself (no RLS) — that is
# the entire point of Section 4.3's "let bureaus see who else is
# handling an institution without exposing complaint content".
# `coordination_messages`/`coordination_decisions` carry real officer
# narrative and get the same bureau-restricted RLS as `case_events`.

OVERLAP_LEVELS = ("info", "potential", "high")
OVERLAP_CANDIDATE_STATUSES = ("pending", "confirmed", "dismissed")
COORDINATION_DECISION_TYPES = ("proceed_in_parallel", "consolidate", "hold")


class OverlapGroup(Base):
    """Section 8.5: "one overlap_group per institution with member
    cases" — a container so the queue shows the institution-level
    picture, not N pairs. Recomputed (never deleted) whenever a new
    candidate pair for the institution appears."""

    __tablename__ = "overlap_groups"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    institution_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("institutions.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class OverlapCandidate(Base):
    """One scored pair within a group — `rules.overlap.score_pair`'s
    output, persisted. `reasons`/`signals` are JSONB but are always
    built from the fixed, structured vocabulary in `rules/rules/
    overlap.py` (never free text pulled from a case) — see that
    module's docstring for why "same complainant"/"same documents"
    signals are absent rather than faked."""

    __tablename__ = "overlap_candidates"
    __table_args__ = (UniqueConstraint("case_a_id", "case_b_id", name="uq_overlap_pair"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    group_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("overlap_groups.id", ondelete="CASCADE"), nullable=False)
    case_a_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False)
    case_b_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False)

    score: Mapped[int] = mapped_column(Integer, nullable=False)
    level: Mapped[str] = mapped_column(String(20), nullable=False)
    reasons: Mapped[list[dict[str, Any]]] = mapped_column(JSONB, nullable=False, default=list)
    signals: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False, default=dict)
    config_version: Mapped[str] = mapped_column(String(30), nullable=False)
    computed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending")
    relationship_type: Mapped[str | None] = mapped_column(String(50))
    dismiss_reason: Mapped[str | None] = mapped_column(String(500))
    decided_by: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id"))
    decided_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class CoordinationThread(Base):
    """Section 8.5's "Start coordination" action, scoped to one
    candidate pair (a deliberate simplification of "one overlap_group
    with member cases" for *actions* — see docs/decision-log.md Phase 4
    entry: grouping-for-display stays institution-level, but an officer
    coordinates about a specific flagged pair, which keeps the RLS
    shape identical to `case_events`'s proven two-case-union pattern).
    Thread *metadata* (lead bureau, status) is T1-safe and unrestricted;
    its messages are not."""

    __tablename__ = "coordination_threads"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    candidate_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("overlap_candidates.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    lead_bureau_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("bureaus.id"))
    created_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="open")


class CoordinationMessage(Base):
    """T2-equivalent content — RLS-restricted the same way as
    `case_events`: the two member cases' handling bureaus, plus
    competent_authority/system/self-authored."""

    __tablename__ = "coordination_messages"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    thread_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("coordination_threads.id", ondelete="CASCADE"), nullable=False
    )
    author_user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    author_role: Mapped[str] = mapped_column(String(30), nullable=False)
    body: Mapped[str] = mapped_column(String(2000), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class CoordinationDecision(Base):
    """Section 8.5/R12: "proceed in parallel needs a reason" — this
    phase requires a reason for every decision type, not just that one,
    since "consolidate"/"hold" deserve the same accountability and a
    uniform NOT NULL is simpler and stricter than a conditional check."""

    __tablename__ = "coordination_decisions"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    thread_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("coordination_threads.id", ondelete="CASCADE"), nullable=False
    )
    decision_type: Mapped[str] = mapped_column(String(30), nullable=False)
    reason: Mapped[str] = mapped_column(String(1000), nullable=False)
    consolidate_bureau_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("bureaus.id"))
    decided_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    decided_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


# --- Phase 5: SLA, alerts, real-time fabric (Section 6.4/7). `holidays`
# and `sla_policies` are reference/config data (like `bureaus`) —
# broadly readable, admin-editable, no RLS. `alerts` carries only
# structured, non-sensitive fields (same discipline as Phase 4's
# `overlap_candidates`: a code, a resource pointer, a short machine-
# generated message, never raw case content), so it is also broadly
# listable — Section 7.3 explicitly routes some alerts (e.g.
# `SLA_POLICY_MISSING`) to `super_admin`, who has no case-content
# access by design, so an alerts table restricted like `case_events`
# would be self-defeating. `outbox_events` is the transactional outbox
# (Section 6.4): one row per real-time-worthy state change, in the same
# transaction as the change itself.


class Holiday(Base):
    """Section 7.1/3's holiday calendar. Seeded from the `holidays`
    Python package (India national holidays) by
    `scripts/seed_holidays.py`; `super_admin` can add AICTE-specific
    closures with their own `source_name` (Section 3's `HolidayCalendar`
    adapter)."""

    __tablename__ = "holidays"
    __table_args__ = (UniqueConstraint("holiday_date", "name", name="uq_holiday_date_name"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    holiday_date: Mapped[date] = mapped_column(Date, nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    region_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("regional_offices.id"))
    data_origin: Mapped[str] = mapped_column(String(20), nullable=False)
    source_name: Mapped[str] = mapped_column(String(200), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class SlaPolicy(Base):
    """Section 7.2: keyed by (source_channel, matter_type, priority) —
    `matter_type=NULL` means "applies to every matter type for this
    source+priority", the only shape Section 7.2's verified CPGRAMS
    numbers actually specify. Versioned: a policy is never edited in
    place, a new row with a higher `version` supersedes it, so a case's
    due date computed under an old policy stays explainable."""

    __tablename__ = "sla_policies"
    __table_args__ = (
        UniqueConstraint("source_channel", "matter_type", "priority", "version", name="uq_sla_policy_key"),
    )

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source_channel: Mapped[str] = mapped_column(String(30), nullable=False)
    matter_type: Mapped[str | None] = mapped_column(String(50))
    priority: Mapped[str] = mapped_column(String(20), nullable=False)
    days: Mapped[int] = mapped_column(Integer, nullable=False)
    warn_at: Mapped[list[int]] = mapped_column(JSONB, nullable=False, default=list)
    escalate_after: Mapped[int | None] = mapped_column(Integer)
    version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    source_name: Mapped[str] = mapped_column(String(200), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


ALERT_CODES = (
    "OVERLAP_DETECTED",
    "OVERLAP_HIGH_CONFIDENCE",
    "INSTITUTION_UNRESOLVED",
    "SLA_POLICY_MISSING",
    "SLA_APPROACHING",
    "SLA_BREACHED",
    "PENDING_REMINDER",
    "CASE_STALE",
    "TRANSFER_UNACCEPTED",
    "ESCALATION_RAISED",
    "IMPORT_COMPLETED",
    "PROJECTION_DRIFT",
    "COUNTER_DRIFT",
)
ALERT_SEVERITIES = ("info", "warning", "critical")


class Alert(Base):
    """Section 7.3. `dedup_key` is what makes "each fires once per
    threshold" real rather than aspirational: `raise_alert()`
    (app/services/alerts.py) only inserts a row when no existing alert
    shares this key, so re-scanning the same case for the same breach
    never duplicates. Acknowledging doesn't delete the row (audit
    trail); `acked_at` is simply set."""

    __tablename__ = "alerts"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    code: Mapped[str] = mapped_column(String(40), nullable=False)
    severity: Mapped[str] = mapped_column(String(20), nullable=False)
    resource_type: Mapped[str] = mapped_column(String(30), nullable=False)
    resource_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    message: Mapped[str] = mapped_column(String(500), nullable=False)
    payload: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False, default=dict)
    dedup_key: Mapped[str] = mapped_column(String(300), unique=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    acked_by: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id"))
    acked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class OutboxEvent(Base):
    """Section 6.4's transactional outbox: written in the same
    transaction as the state change it describes
    (`app/services/realtime.py#publish`), relayed to Valkey Streams by
    `scripts/run_relay.py`, a standalone polling process run alongside
    the API — not a separately-deployed ARQ worker (Section 10's worker
    infra is still unbuilt, see docs/limitations.md), and deliberately
    not an in-process FastAPI background task either (that was tried
    first and caused a real test-suite hang — see docs/decision-log.md).
    `payload` carries T1 data only (Section 6.4: "clients fetch T2 over
    REST with their own authorisation")."""

    __tablename__ = "outbox_events"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    seq: Mapped[int] = mapped_column(BigInteger, Identity(always=False), nullable=False, unique=True)
    channel: Mapped[str] = mapped_column(String(100), nullable=False)
    event_type: Mapped[str] = mapped_column(String(50), nullable=False)
    payload: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    relayed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class SavedView(Base):
    """Section 9.7's "saved views" on the cases table: a named, re-runnable
    filter set (R9). Personal to the user who saved it (`owner_id`) — no
    sharing mechanism yet (see docs/limitations.md); `filters` stores
    exactly the same query-param shape `GET /cases` accepts, so applying
    a saved view is just replaying those params, never a second filter
    language to keep in sync."""

    __tablename__ = "saved_views"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    owner_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    filters: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


AUDIT_EXPORT_FORMATS = (
    "csv",
    "json",
    "jsonl",
    "parquet",
)


def is_valid_audit_export_format(fmt: str | None) -> bool:
    """Return True if fmt matches supported audit export formats."""
    return fmt in AUDIT_EXPORT_FORMATS


def get_all_audit_export_formats() -> tuple[str, ...]:
    """Return all supported audit export formats."""
    return AUDIT_EXPORT_FORMATS


DATA_RETENTION_POLICIES = (
    "standard_1y",
    "extended_3y",
    "regulatory_7y",
    "permanent",
)


def is_valid_data_retention_policy(policy: str | None) -> bool:
    """Return True if policy matches supported data retention policy identifiers."""
    return policy in DATA_RETENTION_POLICIES


def get_all_data_retention_policies() -> tuple[str, ...]:
    """Return all supported data retention policy identifiers."""
    return DATA_RETENTION_POLICIES


WEBHOOK_SIGNATURE_ALGORITHMS = (
    "hmac-sha256",
    "hmac-sha512",
    "ed25519",
)


def is_valid_webhook_signature_algorithm(algorithm: str | None) -> bool:
    """Return True if algorithm matches supported webhook signature algorithms."""
    return algorithm in WEBHOOK_SIGNATURE_ALGORITHMS


def get_all_webhook_signature_algorithms() -> tuple[str, ...]:
    """Return all supported webhook signature algorithms."""
    return WEBHOOK_SIGNATURE_ALGORITHMS


EXPORT_FILE_ENCODINGS = (
    "utf-8",
    "utf-8-sig",
    "iso-8859-1",
    "ascii",
)


def is_valid_export_file_encoding(encoding: str | None) -> bool:
    """Return True if encoding matches supported export file encodings."""
    return encoding in EXPORT_FILE_ENCODINGS


def get_all_export_file_encodings() -> tuple[str, ...]:
    """Return all supported export file encodings."""
    return EXPORT_FILE_ENCODINGS


NOTIFICATION_TEMPLATE_FORMATS = (
    "plain_text",
    "html",
    "markdown",
)


def is_valid_notification_template_format(fmt: str | None) -> bool:
    """Return True if fmt matches supported notification template formats."""
    return fmt in NOTIFICATION_TEMPLATE_FORMATS


def get_all_notification_template_formats() -> tuple[str, ...]:
    """Return all supported notification template formats."""
    return NOTIFICATION_TEMPLATE_FORMATS


CACHE_EVICTION_POLICIES = (
    "lru",
    "lfu",
    "ttl",
    "fifo",
)


def is_valid_cache_eviction_policy(policy: str | None) -> bool:
    """Return True if policy matches supported cache eviction policies."""
    return policy in CACHE_EVICTION_POLICIES


def get_all_cache_eviction_policies() -> tuple[str, ...]:
    """Return all supported cache eviction policies."""
    return CACHE_EVICTION_POLICIES


PASSWORD_HASH_ALGORITHMS = (
    "argon2id",
    "scrypt",
    "bcrypt",
)


def is_valid_password_hash_algorithm(algorithm: str | None) -> bool:
    """Return True if algorithm matches supported password hashing algorithms."""
    return algorithm in PASSWORD_HASH_ALGORITHMS


def get_all_password_hash_algorithms() -> tuple[str, ...]:
    """Return all supported password hashing algorithms."""
    return PASSWORD_HASH_ALGORITHMS


SESSION_STORAGE_BACKENDS = (
    "postgres",
    "redis",
    "memory",
)


def is_valid_session_storage_backend(backend: str | None) -> bool:
    """Return True if backend matches supported session storage backends."""
    return backend in SESSION_STORAGE_BACKENDS


def get_all_session_storage_backends() -> tuple[str, ...]:
    """Return all supported session storage backends."""
    return SESSION_STORAGE_BACKENDS


METRICS_EXPORT_FORMATS = (
    "prometheus",
    "otlp",
    "json",
)


def is_valid_metrics_export_format(fmt: str | None) -> bool:
    """Return True if fmt matches supported metrics export formats."""
    return fmt in METRICS_EXPORT_FORMATS


def get_all_metrics_export_formats() -> tuple[str, ...]:
    """Return all supported metrics export formats."""
    return METRICS_EXPORT_FORMATS


TRACING_PROPAGATORS = (
    "tracecontext",
    "baggage",
    "b3",
)


def is_valid_tracing_propagator(propagator: str | None) -> bool:
    """Return True if propagator matches supported distributed tracing propagators."""
    return propagator in TRACING_PROPAGATORS


def get_all_tracing_propagators() -> tuple[str, ...]:
    """Return all supported distributed tracing propagators."""
    return TRACING_PROPAGATORS


STORAGE_TIER_CLASSES = (
    "hot",
    "warm",
    "cold",
    "archive",
)


def is_valid_storage_tier_class(tier: str | None) -> bool:
    """Return True if tier matches supported storage tier classes."""
    return tier in STORAGE_TIER_CLASSES


def get_all_storage_tier_classes() -> tuple[str, ...]:
    """Return all supported storage tier classes."""
    return STORAGE_TIER_CLASSES


BACKUP_COMPRESSION_MODES = (
    "none",
    "gzip",
    "zstd",
    "lz4",
)


def is_valid_backup_compression_mode(mode: str | None) -> bool:
    """Return True if mode matches supported backup compression modes."""
    return mode in BACKUP_COMPRESSION_MODES


def get_all_backup_compression_modes() -> tuple[str, ...]:
    """Return all supported backup compression modes."""
    return BACKUP_COMPRESSION_MODES


JOB_SCHEDULER_MODES = (
    "cron",
    "interval",
    "one_shot",
    "event_driven",
)


def is_valid_job_scheduler_mode(mode: str | None) -> bool:
    """Return True if mode matches supported job scheduler modes."""
    return mode in JOB_SCHEDULER_MODES


def get_all_job_scheduler_modes() -> tuple[str, ...]:
    """Return all supported job scheduler modes."""
    return JOB_SCHEDULER_MODES


FEATURE_ROLLOUT_STRATEGIES = (
    "all_at_once",
    "percentage",
    "allowlist",
    "canary",
)


def is_valid_feature_rollout_strategy(strategy: str | None) -> bool:
    """Return True if strategy matches supported feature rollout strategies."""
    return strategy in FEATURE_ROLLOUT_STRATEGIES


def get_all_feature_rollout_strategies() -> tuple[str, ...]:
    """Return all supported feature rollout strategies."""
    return FEATURE_ROLLOUT_STRATEGIES


API_KEY_SCOPES = (
    "ingest:write",
    "case:read",
    "audit:read",
    "health:read",
)


def is_valid_api_key_scope(scope: str | None) -> bool:
    """Return True if scope matches supported API key scopes."""
    return scope in API_KEY_SCOPES


def get_all_api_key_scopes() -> tuple[str, ...]:
    """Return all supported API key scopes."""
    return API_KEY_SCOPES


TLS_PROTOCOL_VERSIONS = (
    "TLSv1.2",
    "TLSv1.3",
)


def is_valid_tls_protocol_version(version: str | None) -> bool:
    """Return True if version matches supported TLS protocol versions."""
    return version in TLS_PROTOCOL_VERSIONS


def get_all_tls_protocol_versions() -> tuple[str, ...]:
    """Return all supported TLS protocol versions."""
    return TLS_PROTOCOL_VERSIONS


AUDIT_LOG_TARGETS = (
    "stdout",
    "database",
    "syslog",
    "webhook",
)


def is_valid_audit_log_target(target: str | None) -> bool:
    """Return True if target matches supported audit log sink targets."""
    return target in AUDIT_LOG_TARGETS


def get_all_audit_log_targets() -> tuple[str, ...]:
    """Return all supported audit log sink targets."""
    return AUDIT_LOG_TARGETS


REPORT_REFRESH_INTERVALS = (
    "manual",
    "hourly",
    "daily",
    "weekly",
)


def is_valid_report_refresh_interval(interval: str | None) -> bool:
    """Return True if interval matches supported report refresh intervals."""
    return interval in REPORT_REFRESH_INTERVALS


def get_all_report_refresh_intervals() -> tuple[str, ...]:
    """Return all supported report refresh intervals."""
    return REPORT_REFRESH_INTERVALS


SEARCH_SORT_ORDERS = (
    "relevance",
    "newest",
    "oldest",
    "priority_desc",
)


def is_valid_search_sort_order(order: str | None) -> bool:
    """Return True if order matches supported search sort orders."""
    return order in SEARCH_SORT_ORDERS


def get_all_search_sort_orders() -> tuple[str, ...]:
    """Return all supported search sort orders."""
    return SEARCH_SORT_ORDERS


EXPORT_DELIMITERS = (
    ",",
    ";",
    "\t",
    "|",
)


def is_valid_export_delimiter(delimiter: str | None) -> bool:
    """Return True if delimiter matches supported tabular export delimiters."""
    return delimiter in EXPORT_DELIMITERS


def get_all_export_delimiters() -> tuple[str, ...]:
    """Return all supported tabular export delimiters."""
    return EXPORT_DELIMITERS


NOTIFICATION_DIGEST_DAYS = (
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
)


def is_valid_notification_digest_day(day: str | None) -> bool:
    """Return True if day matches supported notification digest days."""
    return day in NOTIFICATION_DIGEST_DAYS


def get_all_notification_digest_days() -> tuple[str, ...]:
    """Return all supported notification digest days."""
    return NOTIFICATION_DIGEST_DAYS


APPROVAL_DECISION_TYPES = (
    "approved",
    "rejected",
    "deferred",
    "returned",
)


def is_valid_approval_decision_type(decision: str | None) -> bool:
    """Return True if decision matches supported approval decision types."""
    return decision in APPROVAL_DECISION_TYPES


def get_all_approval_decision_types() -> tuple[str, ...]:
    """Return all supported approval decision types."""
    return APPROVAL_DECISION_TYPES
