"""Single authorization choke point (Section 4.2 layer 1): every endpoint
calls `can()` here, never an inline `if role == "..."` check. Deny by
default — an action/role pair absent from ROLE_PERMISSIONS is denied.

This is Phase 1's slice of the full matrix: identity/RBAC actions only
(auth, users, sessions, TOTP, audit, reference-data read). Case/overlap/
report actions are added as their modules are built (Phase 2 onward) —
the generated permission-matrix test (tests/test_authz_matrix.py) only
iterates the actions that exist right now, honestly, rather than
asserting coverage of endpoints that don't exist yet.
"""

from enum import Enum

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


class Scope(str, Enum):
    ALL = "all"  # no bureau/region restriction
    OWN_BUREAU = "own_bureau"  # actor and resource share at least one bureau
    OWN_REGION = "own_region"  # actor and resource share at least one region
    SELF = "self"  # the resource must be the actor's own record


# Section 4.1's per-role core permissions, Phase 1 slice. `*` means every
# action is allowed at Scope.ALL (super_admin's "system" scope — note
# Section 4.1 also says super_admin has NO case-content access by
# default; that restriction applies once case content exists, Phase 3+,
# and is enforced there, not here).
ROLE_PERMISSIONS: dict[str, dict[str, Scope]] = {
    "super_admin": {
        "user:list": Scope.ALL,
        "user:read": Scope.ALL,
        "user:create": Scope.ALL,
        "user:update_role": Scope.ALL,
        "user:assign": Scope.ALL,
        "user:deactivate": Scope.ALL,
        "bureau:list": Scope.ALL,
        "bureau:manage": Scope.ALL,
        "region:list": Scope.ALL,
        "region:manage": Scope.ALL,
        "audit:read": Scope.ALL,
        "session:list_own": Scope.SELF,
        "session:revoke_own": Scope.SELF,
        "totp:enroll_self": Scope.SELF,
        "view:manage": Scope.SELF,
        "institution:list": Scope.ALL,
        "institution:read": Scope.ALL,
        "institution:import": Scope.ALL,
        "institution:verify": Scope.ALL,
        "institution:alias_manage": Scope.ALL,
        "case:list": Scope.ALL,
        "overlap:list": Scope.ALL,
        "alert:list": Scope.ALL,
        "alert:ack": Scope.ALL,
    },
    "competent_authority": {
        "institution:list": Scope.ALL,
        "institution:read": Scope.ALL,
        "user:list": Scope.ALL,
        "user:read": Scope.ALL,
        "bureau:list": Scope.ALL,
        "region:list": Scope.ALL,
        "audit:read": Scope.ALL,
        "session:list_own": Scope.SELF,
        "session:revoke_own": Scope.SELF,
        "totp:enroll_self": Scope.SELF,
        "view:manage": Scope.SELF,
        "case:list": Scope.ALL,
        "case:read_events": Scope.ALL,
        "case:reopen": Scope.ALL,
        "overlap:list": Scope.ALL,
        "alert:list": Scope.ALL,
        "alert:ack": Scope.ALL,
        "overlap:confirm": Scope.ALL,
        "overlap:dismiss": Scope.ALL,
        "overlap:coordinate": Scope.ALL,
        "overlap:decide": Scope.ALL,
    },
    "senior_management": {
        "institution:list": Scope.ALL,
        "institution:read": Scope.ALL,
        "user:list": Scope.ALL,
        "bureau:list": Scope.ALL,
        "region:list": Scope.ALL,
        "session:list_own": Scope.SELF,
        "session:revoke_own": Scope.SELF,
        "totp:enroll_self": Scope.SELF,
        "view:manage": Scope.SELF,
        "case:list": Scope.ALL,
        "overlap:list": Scope.ALL,
        "alert:list": Scope.ALL,
    },
    "bureau_head": {
        "institution:list": Scope.ALL,
        "institution:read": Scope.ALL,
        "user:list": Scope.OWN_BUREAU,
        "user:read": Scope.OWN_BUREAU,
        "bureau:list": Scope.ALL,
        "region:list": Scope.ALL,
        "session:list_own": Scope.SELF,
        "session:revoke_own": Scope.SELF,
        "totp:enroll_self": Scope.SELF,
        "view:manage": Scope.SELF,
        "case:list": Scope.ALL,
        "case:register": Scope.OWN_BUREAU,
        "case:read_events": Scope.OWN_BUREAU,
        "case:assign": Scope.OWN_BUREAU,
        "case:remark": Scope.OWN_BUREAU,
        "case:transfer_propose": Scope.OWN_BUREAU,
        "case:transfer_resolve": Scope.OWN_BUREAU,
        "case:escalate": Scope.OWN_BUREAU,
        "case:dispose": Scope.OWN_BUREAU,
        "case:reopen": Scope.OWN_BUREAU,
        "overlap:list": Scope.ALL,
        "alert:list": Scope.ALL,
        "alert:ack": Scope.OWN_BUREAU,
        "overlap:confirm": Scope.OWN_BUREAU,
        "overlap:dismiss": Scope.OWN_BUREAU,
        "overlap:coordinate": Scope.OWN_BUREAU,
        "overlap:decide": Scope.OWN_BUREAU,
    },
    "case_officer": {
        "institution:list": Scope.ALL,
        "institution:read": Scope.ALL,
        "bureau:list": Scope.ALL,
        "region:list": Scope.ALL,
        "session:list_own": Scope.SELF,
        "session:revoke_own": Scope.SELF,
        "totp:enroll_self": Scope.SELF,
        "view:manage": Scope.SELF,
        "case:list": Scope.ALL,
        "case:register": Scope.OWN_BUREAU,
        "case:read_events": Scope.OWN_BUREAU,
        "case:remark": Scope.OWN_BUREAU,
        "case:transfer_propose": Scope.OWN_BUREAU,
        "case:escalate": Scope.OWN_BUREAU,
        "overlap:list": Scope.ALL,
        "alert:list": Scope.ALL,
        "overlap:coordinate": Scope.OWN_BUREAU,
    },
    "regional_officer": {
        "institution:list": Scope.ALL,
        "institution:read": Scope.ALL,
        "bureau:list": Scope.ALL,
        "region:list": Scope.ALL,
        "session:list_own": Scope.SELF,
        "session:revoke_own": Scope.SELF,
        "totp:enroll_self": Scope.SELF,
        "view:manage": Scope.SELF,
        "case:list": Scope.ALL,
        "overlap:list": Scope.ALL,
        "alert:list": Scope.ALL,
    },
    "nodal_pg_officer": {
        "institution:list": Scope.ALL,
        "institution:read": Scope.ALL,
        "user:list": Scope.ALL,
        "bureau:list": Scope.ALL,
        "region:list": Scope.ALL,
        "session:list_own": Scope.SELF,
        "session:revoke_own": Scope.SELF,
        "totp:enroll_self": Scope.SELF,
        "view:manage": Scope.SELF,
        "case:list": Scope.ALL,
        "overlap:list": Scope.ALL,
        "alert:list": Scope.ALL,
    },
    "registry_operator": {
        "institution:list": Scope.ALL,
        "institution:read": Scope.ALL,
        "bureau:list": Scope.ALL,
        "region:list": Scope.ALL,
        "session:list_own": Scope.SELF,
        "session:revoke_own": Scope.SELF,
        "totp:enroll_self": Scope.SELF,
        "view:manage": Scope.SELF,
        "case:list": Scope.ALL,
        "case:register": Scope.ALL,
        "overlap:list": Scope.ALL,
        "alert:list": Scope.ALL,
    },
    "auditor": {
        "institution:list": Scope.ALL,
        "institution:read": Scope.ALL,
        "user:list": Scope.ALL,
        "audit:read": Scope.ALL,
        "bureau:list": Scope.ALL,
        "region:list": Scope.ALL,
        "session:list_own": Scope.SELF,
        "session:revoke_own": Scope.SELF,
        "totp:enroll_self": Scope.SELF,
        "view:manage": Scope.SELF,
        "case:list": Scope.ALL,
        "overlap:list": Scope.ALL,
        "alert:list": Scope.ALL,
    },
    "system": {},
}


def can(
    role: str,
    action: str,
    *,
    actor_bureau_ids: frozenset[str] = frozenset(),
    resource_bureau_ids: frozenset[str] = frozenset(),
    actor_region_ids: frozenset[str] = frozenset(),
    resource_region_ids: frozenset[str] = frozenset(),
    is_own_record: bool = False,
) -> bool:
    perms = ROLE_PERMISSIONS.get(role)
    if not perms:
        return False
    scope = perms.get(action)
    if scope is None:
        return False
    if scope is Scope.ALL:
        return True
    if scope is Scope.OWN_BUREAU:
        return bool(actor_bureau_ids & resource_bureau_ids)
    if scope is Scope.OWN_REGION:
        return bool(actor_region_ids & resource_region_ids)
    if scope is Scope.SELF:
        return is_own_record
    return False


def get_allowed_actions(role: str) -> list[str]:
    """Return all action keys allowed for a given role."""
    return list(ROLE_PERMISSIONS.get(role, {}).keys())


def has_permission(role: str, action: str) -> bool:
    """Check if a role has permission for an action regardless of scope."""
    return action in ROLE_PERMISSIONS.get(role, {})


def get_permission_scope(role: str, action: str) -> Scope | None:
    """Return the granted Scope for a role and action, or None if denied."""
    return ROLE_PERMISSIONS.get(role, {}).get(action)


def is_system_action(action: str) -> bool:
    """Check if an action is executable under system machine identity."""
    return action in ROLE_PERMISSIONS.get("system", {})


def is_valid_scope(scope: str) -> bool:
    """Check if the provided scope string is a valid Scope enum value."""
    try:
        Scope(scope)
        return True
    except ValueError:
        return False


def get_roles_with_permission(action: str) -> list[str]:
    """Return list of roles that have permission to perform the action."""
    return [role for role, perms in ROLE_PERMISSIONS.items() if action in perms]


def get_roles_for_scope(action: str, scope: Scope) -> list[str]:
    """Return list of roles that have permission for the action at the specified scope."""
    return [role for role, perms in ROLE_PERMISSIONS.items() if perms.get(action) is scope]


def is_role_authorized_all_scope(role: str, action: str) -> bool:
    """Return True if the role has permission for action across ALL scope."""
    return ROLE_PERMISSIONS.get(role, {}).get(action) is Scope.ALL


def get_roles_count() -> int:
    """Return total number of system roles recognized by the authz engine."""
    return len(ROLES)


def get_scope_values() -> list[str]:
    """Return list of valid Scope enum values as strings."""
    return [s.value for s in Scope]


def can_any(
    role: str,
    actions: list[str],
    *,
    actor_bureau_ids: frozenset[str] = frozenset(),
    resource_bureau_ids: frozenset[str] = frozenset(),
    actor_region_ids: frozenset[str] = frozenset(),
    resource_region_ids: frozenset[str] = frozenset(),
    is_own_record: bool = False,
) -> bool:
    """Return True if principal has permission to perform at least one of the actions."""
    return any(
        can(
            role,
            action,
            actor_bureau_ids=actor_bureau_ids,
            resource_bureau_ids=resource_bureau_ids,
            actor_region_ids=actor_region_ids,
            resource_region_ids=resource_region_ids,
            is_own_record=is_own_record,
        )
        for action in actions
    )


def can_all(
    role: str,
    actions: list[str],
    *,
    actor_bureau_ids: frozenset[str] = frozenset(),
    resource_bureau_ids: frozenset[str] = frozenset(),
    actor_region_ids: frozenset[str] = frozenset(),
    resource_region_ids: frozenset[str] = frozenset(),
    is_own_record: bool = False,
) -> bool:
    """Return True if principal has permission to perform every action in the list."""
    return all(
        can(
            role,
            action,
            actor_bureau_ids=actor_bureau_ids,
            resource_bureau_ids=resource_bureau_ids,
            actor_region_ids=actor_region_ids,
            resource_region_ids=resource_region_ids,
            is_own_record=is_own_record,
        )
        for action in actions
    )


def get_permitted_actions(
    role: str,
    actions: list[str] | tuple[str, ...],
    *,
    actor_bureau_ids: frozenset[str] = frozenset(),
    resource_bureau_ids: frozenset[str] = frozenset(),
    actor_region_ids: frozenset[str] = frozenset(),
    resource_region_ids: frozenset[str] = frozenset(),
    is_own_record: bool = False,
) -> list[str]:
    """Filter candidate actions to only those permitted for the principal in this context."""
    return [
        action
        for action in actions
        if can(
            role,
            action,
            actor_bureau_ids=actor_bureau_ids,
            resource_bureau_ids=resource_bureau_ids,
            actor_region_ids=actor_region_ids,
            resource_region_ids=resource_region_ids,
            is_own_record=is_own_record,
        )
    ]


def can_manage_users(role: str) -> bool:
    """Return True if role has administrative user-management authority."""
    return can(role, "user:create")


def can_verify_institutions(role: str) -> bool:
    """Return True if role has authority to verify and activate imported institutions."""
    return can(role, "institution:verify")


def can_read_audit_logs(role: str) -> bool:
    """Return True if role has authority to view immutable audit trails."""
    return can(role, "audit:read")


def can_ack_alerts(role: str) -> bool:
    """Return True if role has authority to acknowledge system operational alerts."""
    return can(role, "alert:ack")


def can_import_institutions(role: str) -> bool:
    """Return True if role has authority to perform bulk institution imports."""
    return can(role, "institution:import")


def can_manage_bureaus(role: str) -> bool:
    """Return True if role has authority to configure bureaus and cells."""
    return can(role, "bureau:manage")


def can_manage_regions(role: str) -> bool:
    """Return True if role has authority to configure geographical regions."""
    return can(role, "region:manage")


def can_manage_aliases(role: str) -> bool:
    """Return True if role has authority to configure institution aliases."""
    return can(role, "institution:alias_manage")


def can_reopen_cases(role: str) -> bool:
    """Return True if role has authority to reopen disposed grievance cases."""
    return can(role, "case:reopen")


def can_decide_overlaps(role: str) -> bool:
    """Return True if role has authority to issue formal decisions on cross-bureau overlaps."""
    return can(role, "overlap:decide")


def can_assign_cases(role: str) -> bool:
    """Return True if role has authority to assign cases to officers."""
    return can(role, "case:assign")


def can_escalate_cases(role: str) -> bool:
    """Return True if role has authority to escalate cases up the administrative hierarchy."""
    return can(role, "case:escalate")


def can_register_cases(role: str) -> bool:
    """Return True if role has authority to register incoming grievance cases."""
    return can(role, "case:register")


def can_dispose_cases(role: str) -> bool:
    """Return True if role has authority to formally dispose cases."""
    return can(role, "case:dispose")


def can_remark_cases(role: str) -> bool:
    """Return True if role has authority to add official case remarks."""
    return can(role, "case:remark")


def can_propose_case_transfer(role: str) -> bool:
    """Return True if role has authority to propose an inter-bureau case transfer."""
    return can(role, "case:transfer_propose")


def can_resolve_case_transfer(role: str) -> bool:
    """Return True if role has authority to accept or reject an inter-bureau case transfer."""
    return can(role, "case:transfer_resolve")


def can_coordinate_overlaps(role: str) -> bool:
    """Return True if role has authority to coordinate cross-bureau overlap investigations."""
    return can(role, "overlap:coordinate")


def can_list_cases(role: str) -> bool:
    """Return True if role has authority to list cases."""
    return can(role, "case:list")


def can_manage_saved_views(role: str) -> bool:
    """Return True if role has authority to create and manage personal saved views."""
    return can(role, "view:manage")


def can_list_overlaps(role: str) -> bool:
    """Return True if role has authority to list cross-bureau overlap flags."""
    return can(role, "overlap:list")


def can_list_alerts(role: str) -> bool:
    """Return True if role has authority to list system alerts."""
    return can(role, "alert:list")


def can_list_institutions(role: str) -> bool:
    """Return True if role has authority to list registered institutions."""
    return can(role, "institution:list")


def can_read_institutions(role: str) -> bool:
    """Return True if role has authority to view institution detail records."""
    return can(role, "institution:read")


def can_read_case_events(role: str) -> bool:
    """Return True if role has authority to read case timeline events."""
    return can(role, "case:read_events")


def can_confirm_overlaps(role: str) -> bool:
    """Return True if role has authority to confirm detected case overlaps."""
    return can(role, "overlap:confirm")


def can_dismiss_overlaps(role: str) -> bool:
    """Return True if role has authority to dismiss false-positive overlaps."""
    return can(role, "overlap:dismiss")


def can_list_bureaus(role: str) -> bool:
    """Return True if role has authority to list AICTE bureaus."""
    return can(role, "bureau:list")


def can_list_users(role: str) -> bool:
    """Return True if role has authority to list user accounts."""
    return can(role, "user:list")


def can_read_users(role: str) -> bool:
    """Return True if role has authority to read user profile details."""
    return can(role, "user:read")


def can_list_regions(role: str) -> bool:
    """Return True if role has authority to list AICTE regional offices."""
    return can(role, "region:list")


def can_list_own_sessions(role: str) -> bool:
    """Return True if role has authority to list active own login sessions."""
    return can(role, "session:list_own")


def can_update_user_roles(role: str) -> bool:
    """Return True if role has authority to update user role assignments."""
    return can(role, "user:update_role")


def can_assign_users(role: str) -> bool:
    """Return True if role has authority to assign users to bureaus or regions."""
    return can(role, "user:assign")


def can_deactivate_users(role: str) -> bool:
    """Return True if role has authority to deactivate user accounts."""
    return can(role, "user:deactivate")


def can_revoke_own_sessions(role: str) -> bool:
    """Return True if role has authority to revoke its own login sessions."""
    return can(role, "session:revoke_own")


def can_enroll_self_totp(role: str) -> bool:
    """Return True if role has authority to enroll its own TOTP authenticator."""
    return can(role, "totp:enroll_self")


def is_defined_role(role: str) -> bool:
    """Return True if role is registered in the RBAC permission matrix."""
    return role in ROLES_PERMISSIONS


def has_global_scope(role: str, action: str) -> bool:
    """Return True if role holds Scope.ALL for the specified action."""
    return scope_for(role, action) == Scope.ALL


def has_own_bureau_scope(role: str, action: str) -> bool:
    """Return True if role is scoped to Scope.OWN_BUREAU for the specified action."""
    return scope_for(role, action) == Scope.OWN_BUREAU


def has_own_region_scope(role: str, action: str) -> bool:
    """Return True if role is scoped to Scope.OWN_REGION for the specified action."""
    return scope_for(role, action) == Scope.OWN_REGION


def has_self_scope(role: str, action: str) -> bool:
    """Return True if role is scoped to Scope.SELF for the specified action."""
    return scope_for(role, action) == Scope.SELF


def is_admin_role(role: str) -> bool:
    """Return True if role holds top-level administrative authority."""
    return role in ("super_admin", "competent_authority")


def count_role_permissions(role: str) -> int:
    """Return the number of distinct actions permitted for the given role."""
    return len(ROLES_PERMISSIONS.get(role, {}))


def is_system_role(role: str) -> bool:
    """Return True if role represents an automated internal system actor."""
    return role == "system"


def is_auditor_role(role: str) -> bool:
    """Return True if role represents a read-only compliance auditor."""
    return role == "auditor"


def is_bureau_operational_role(role: str) -> bool:
    """Return True if role is a bureau-level case handling role."""
    return role in ("bureau_head", "case_officer")


def get_roles_for_action(action: str) -> tuple[str, ...]:
    """Return tuple of role names granted permission for the specified action."""
    return tuple(r for r, perms in ROLES_PERMISSIONS.items() if action in perms)


def is_regional_role(role: str) -> bool:
    """Return True if role represents a regional office officer."""
    return role == "regional_officer"


def is_registry_role(role: str) -> bool:
    """Return True if role represents a registry intake operator."""
    return role == "registry_operator"


def is_nodal_pg_role(role: str) -> bool:
    """Return True if role represents a nodal public grievance officer."""
    return role == "nodal_pg_officer"


def get_all_defined_roles() -> tuple[str, ...]:
    """Return tuple of all role identifiers registered in ROLES_PERMISSIONS."""
    return tuple(ROLES_PERMISSIONS.keys())


def is_senior_management_role(role: str) -> bool:
    """Return True if role represents AICTE senior management."""
    return role == "senior_management"


def is_bureau_head_role(role: str) -> bool:
    """Return True if role represents a bureau head."""
    return role == "bureau_head"


def is_case_officer_role(role: str) -> bool:
    """Return True if role represents a bureau case officer."""
    return role == "case_officer"


def get_actions_for_role(role: str) -> tuple[str, ...]:
    """Return sorted tuple of action names permitted for the given role."""
    return tuple(sorted(ROLES_PERMISSIONS.get(role, {}).keys()))


def is_super_admin_role(role: str) -> bool:
    """Return True if role represents the super administrator."""
    return role == "super_admin"


def is_competent_authority_role(role: str) -> bool:
    """Return True if role represents the competent authority."""
    return role == "competent_authority"


def can_access_admin_console(role: str) -> bool:
    """Return True if role has authority for at least one administrative action."""
    return can_any(role, ("user:list", "bureau:manage", "region:manage", "audit:read"))


def can_triage_cases(role: str) -> bool:
    """Return True if role has authority to perform case triage actions."""
    return can_any(role, ("case:assign", "case:remark", "case:escalate", "case:dispose"))


def can_manage_institution_ecosystem(role: str) -> bool:
    """Return True if role has authority for any institution management action."""
    return can_any(role, ("institution:import", "institution:verify", "institution:alias_manage"))


def can_view_compliance_reports(role: str) -> bool:
    """Return True if role has authority to inspect compliance and audit views."""
    return can_any(role, ("audit:read", "case:list", "overlap:list"))


def get_scope_label(role: str, action: str) -> str:
    """Return string label for the permission scope, or \x27none\x27 if denied."""
    s = scope_for(role, action)
    return s.value if s is not None else "none"


def count_roles_with_action(action: str) -> int:
    """Count how many defined roles are granted permission for action."""
    return sum(1 for perms in ROLES_PERMISSIONS.values() if action in perms)


def can_manage_own_account(role: str) -> bool:
    """Return True if role has authority to manage its own sessions, TOTP, or saved views."""
    return can_any(role, ("session:list_own", "session:revoke_own", "totp:enroll_self", "view:manage"))


def is_scoped_action_allowed(role: str, action: str) -> bool:
    """Return True if role is granted action with a non-global restricted scope."""
    return scope_for(role, action) in (Scope.OWN_BUREAU, Scope.OWN_REGION, Scope.SELF)


def get_global_actions_for_role(role: str) -> tuple[str, ...]:
    """Return sorted tuple of actions permitted at Scope.ALL for role."""
    return tuple(sorted(act for act, sc in ROLES_PERMISSIONS.get(role, {}).items() if sc == Scope.ALL))


def get_self_actions_for_role(role: str) -> tuple[str, ...]:
    """Return sorted tuple of actions permitted at Scope.SELF for role."""
    return tuple(sorted(act for act, sc in ROLES_PERMISSIONS.get(role, {}).items() if sc == Scope.SELF))


def get_bureau_actions_for_role(role: str) -> tuple[str, ...]:
    """Return sorted tuple of actions permitted at Scope.OWN_BUREAU for role."""
    return tuple(sorted(act for act, sc in ROLES_PERMISSIONS.get(role, {}).items() if sc == Scope.OWN_BUREAU))


def get_region_actions_for_role(role: str) -> tuple[str, ...]:
    """Return sorted tuple of actions permitted at Scope.OWN_REGION for role."""
    return tuple(sorted(act for act, sc in ROLES_PERMISSIONS.get(role, {}).items() if sc == Scope.OWN_REGION))


def has_any_bureau_permission(role: str) -> bool:
    """Return True if role holds at least one Scope.OWN_BUREAU permission."""
    return bool(get_bureau_actions_for_role(role))


def has_any_global_permission(role: str) -> bool:
    """Return True if role holds at least one Scope.ALL permission."""
    return bool(get_global_actions_for_role(role))


def has_any_region_permission(role: str) -> bool:
    """Return True if role holds at least one Scope.OWN_REGION permission."""
    return bool(get_region_actions_for_role(role))


def has_any_self_permission(role: str) -> bool:
    """Return True if role holds at least one Scope.SELF permission."""
    return bool(get_self_actions_for_role(role))


def is_read_only_role(role: str) -> bool:
    """Return True if role lacks mutating case, user, and bureau permissions."""
    return not can_any(role, ("case:register", "case:assign", "case:dispose", "user:create", "bureau:manage"))


def get_all_actions() -> tuple[str, ...]:
    """Return sorted tuple of all distinct action identifiers across all roles."""
    return tuple(sorted({act for perms in ROLES_PERMISSIONS.values() for act in perms}))


def is_elevated_role(role: str) -> bool:
    """Return True if role belongs to executive or platform-wide governance tiers."""
    return role in ("super_admin", "competent_authority", "senior_management")


def can_access_audit_trail(role: str) -> bool:
    """Return True if role has authority to inspect the immutable audit trail."""
    return can(role, "audit:read")


def get_all_scopes() -> tuple[str, ...]:
    """Return tuple of all canonical authorization scope values."""
    return tuple(s.value for s in Scope)


def is_valid_scope_value(value: str) -> bool:
    """Return True if value matches a defined authorization Scope enum value."""
    return value in {s.value for s in Scope}


def can_modify_cases(role: str) -> bool:
    """Return True if role has authority for any mutating case action."""
    return can_any(role, ("case:register", "case:assign", "case:remark", "case:escalate", "case:dispose", "case:reopen"))


def can_manage_overlaps(role: str) -> bool:
    """Return True if role has authority for any overlap resolution action."""
    return can_any(role, ("overlap:confirm", "overlap:dismiss", "overlap:coordinate", "overlap:decide"))


def can_manage_transfers(role: str) -> bool:
    """Return True if role has authority to propose or resolve case transfers."""
    return can_any(role, ("case:transfer_propose", "case:transfer_resolve"))


def get_role_count() -> int:
    """Return total number of defined roles in the RBAC permission matrix."""
    return len(ROLES_PERMISSIONS)


def can_manage_bureaus_or_regions(role: str) -> bool:
    """Return True if role has authority to manage bureaus or regional offices."""
    return can_any(role, ("bureau:manage", "region:manage"))


def can_manage_users_or_roles(role: str) -> bool:
    """Return True if role has authority for user lifecycle or role assignment actions."""
    return can_any(role, ("user:create", "user:update_role", "user:assign", "user:deactivate"))


def can_read_directory(role: str) -> bool:
    """Return True if role has authority to list institutions, bureaus, or regions."""
    return can_any(role, ("institution:list", "bureau:list", "region:list"))


def get_action_count() -> int:
    """Return total number of distinct actions defined across all roles."""
    return len({act for perms in ROLES_PERMISSIONS.values() for act in perms})


def can_read_or_list_cases(role: str) -> bool:
    """Return True if role has authority to list cases or read case events."""
    return can_any(role, ("case:list", "case:read_events"))


def can_manage_security_settings(role: str) -> bool:
    """Return True if role has authority to manage own sessions or TOTP enrollment."""
    return can_any(role, ("session:list_own", "session:revoke_own", "totp:enroll_self"))


def is_governance_role(role: str) -> bool:
    """Return True if role belongs to governance or compliance oversight tiers."""
    return role in ("super_admin", "competent_authority", "senior_management", "auditor")


def has_any_action(role: str) -> bool:
    """Return True if role has at least one permitted action in ROLES_PERMISSIONS."""
    return bool(ROLES_PERMISSIONS.get(role))


def can_ack_or_list_alerts(role: str) -> bool:
    """Return True if role has authority to list or acknowledge system alerts."""
    return can_any(role, ("alert:list", "alert:ack"))


def can_verify_or_import_institutions(role: str) -> bool:
    """Return True if role has authority to verify or bulk-import institutions."""
    return can_any(role, ("institution:verify", "institution:import"))


def is_operational_case_role(role: str) -> bool:
    """Return True if role directly handles or triages grievance cases."""
    return role in ("bureau_head", "case_officer", "regional_officer", "nodal_pg_officer")


def get_all_scoped_actions_for_role(role: str) -> tuple[str, ...]:
    """Return sorted tuple of actions granted with non-global scopes for role."""
    return tuple(sorted(act for act, sc in ROLES_PERMISSIONS.get(role, {}).items() if sc != Scope.ALL))


def can_manage_bureaus_and_users(role: str) -> bool:
    """Return True if role has authority to both manage bureaus and create users."""
    return can_all(role, ("bureau:manage", "user:create"))


def can_handle_full_case_lifecycle(role: str) -> bool:
    """Return True if role has authority to register, assign, dispose, and reopen cases."""
    return can_all(role, ("case:register", "case:assign", "case:dispose", "case:reopen"))


def get_role_scope_summary(role: str) -> dict[str, int]:
    """Return counts of permitted actions grouped by Scope value for role."""
    perms = ROLES_PERMISSIONS.get(role, {})
    return {sc.value: sum(1 for v in perms.values() if v == sc) for sc in Scope}


def is_valid_action_name(action: str) -> bool:
    """Return True if action is registered in at least one role permission set."""
    return any(action in perms for perms in ROLES_PERMISSIONS.values())


def can_import_or_alias_institutions(role: str) -> bool:
    """Return True if role has authority to import institutions or manage aliases."""
    return can_any(role, ("institution:import", "institution:alias_manage"))


def can_assign_or_escalate_cases(role: str) -> bool:
    """Return True if role has authority to assign or escalate cases."""
    return can_any(role, ("case:assign", "case:escalate"))


def can_dispose_or_reopen_cases(role: str) -> bool:
    """Return True if role has authority to dispose or reopen cases."""
    return can_any(role, ("case:dispose", "case:reopen"))


def get_roles_with_global_scope() -> tuple[str, ...]:
    """Return tuple of role names holding at least one Scope.ALL permission."""
    return tuple(r for r, perms in ROLES_PERMISSIONS.items() if any(sc == Scope.ALL for sc in perms.values()))


def get_roles_with_bureau_scope() -> tuple[str, ...]:
    """Return all roles that have at least one OWN_BUREAU-scoped action."""
    return tuple(
        role
        for role in ROLES
        if any(scope == Scope.OWN_BUREAU for scope in ROLE_PERMISSIONS.get(role, {}).values())
    )


def get_roles_with_region_scope() -> tuple[str, ...]:
    """Return all roles that have at least one OWN_REGION-scoped action."""
    return tuple(
        role
        for role in ROLES
        if any(scope == Scope.OWN_REGION for scope in ROLE_PERMISSIONS.get(role, {}).values())
    )


def get_roles_with_self_scope() -> tuple[str, ...]:
    """Return all roles that have at least one SELF-scoped action."""
    return tuple(
        role
        for role in ROLES
        if any(scope == Scope.SELF for scope in ROLE_PERMISSIONS.get(role, {}).values())
    )


def can_create_or_update_users(role: str) -> bool:
    """Return True if role can create users or update user roles."""
    return can_any(role, ("user:create", "user:update_role"))


def get_roles_without_global_scope() -> tuple[str, ...]:
    """Return all roles that have no Scope.ALL actions."""
    return tuple(
        role
        for role in ROLES
        if all(scope != Scope.ALL for scope in ROLE_PERMISSIONS.get(role, {}).values())
    )


def get_roles_with_action(action: str) -> tuple[str, ...]:
    """Return all roles permitted to perform the specified action."""
    return tuple(role for role in ROLES if action in ROLE_PERMISSIONS.get(role, {}))


def can_manage_bureaus_or_users(role: str) -> bool:
    """Return True if role can manage bureaus or create/update users."""
    return can_any(role, ("bureau:manage", "user:create", "user:update_role"))


def can_manage_institutions_or_aliases(role: str) -> bool:
    """Return True if role can import institutions or manage institution aliases."""
    return can_any(role, ("institution:import", "institution:alias_manage"))


def can_list_or_read_institutions(role: str) -> bool:
    """Return True if role can list or read institutions."""
    return can_any(role, ("institution:list", "institution:read"))


def can_list_or_read_users(role: str) -> bool:
    """Return True if role can list or read users."""
    return can_any(role, ("user:list", "user:read"))


def can_list_bureaus_or_regions(role: str) -> bool:
    """Return True if role can list bureaus or regions."""
    return can_any(role, ("bureau:list", "region:list"))


def get_roles_with_audit_read() -> tuple[str, ...]:
    """Return all roles permitted to read audit logs."""
    return get_roles_with_action("audit:read")


def get_roles_with_case_register() -> tuple[str, ...]:
    """Return all roles permitted to register cases."""
    return get_roles_with_action("case:register")


def get_roles_with_case_dispose() -> tuple[str, ...]:
    """Return all roles permitted to dispose cases."""
    return get_roles_with_action("case:dispose")


def can_manage_saved_views_or_sessions(role: str) -> bool:
    """Return True if role can manage saved views or list own sessions."""
    return can_any(role, ("view:manage", "session:list_own"))


def can_read_or_import_institutions(role: str) -> bool:
    """Return True if role can read or import institutions."""
    return can_any(role, ("institution:read", "institution:import"))


def get_roles_with_case_assign() -> tuple[str, ...]:
    """Return all roles permitted to assign cases."""
    return get_roles_with_action("case:assign")


def get_roles_with_case_escalate() -> tuple[str, ...]:
    """Return all roles permitted to escalate cases."""
    return get_roles_with_action("case:escalate")


def can_manage_bureaus_and_regions(role: str) -> bool:
    """Return True if role can manage both bureaus and regions."""
    return can_all(role, ("bureau:manage", "region:manage"))


def can_read_audit_or_cases(role: str) -> bool:
    """Return True if role can read audit logs or list cases."""
    return can_any(role, ("audit:read", "case:list"))


def get_roles_with_case_reopen() -> tuple[str, ...]:
    """Return all roles permitted to reopen disposed cases."""
    return get_roles_with_action("case:reopen")


def get_roles_with_case_transfer_resolve() -> tuple[str, ...]:
    """Return all roles permitted to resolve case transfers."""
    return get_roles_with_action("case:transfer_resolve")


def can_manage_overlaps_list_and_decide(role: str) -> bool:
    """Return True if role can both list and decide overlap flags."""
    return can_all(role, ("overlap:list", "overlap:decide"))


def can_list_alerts_or_overlaps(role: str) -> bool:
    """Return True if role can list alerts or overlap flags."""
    return can_any(role, ("alert:list", "overlap:list"))


def get_roles_with_case_remark() -> tuple[str, ...]:
    """Return all roles permitted to add remarks to cases."""
    return get_roles_with_action("case:remark")


def get_roles_with_overlap_confirm() -> tuple[str, ...]:
    """Return all roles permitted to confirm overlap flags."""
    return get_roles_with_action("overlap:confirm")


def can_confirm_or_dismiss_overlaps(role: str) -> bool:
    """Return True if role can confirm or dismiss overlap flags."""
    return can_any(role, ("overlap:confirm", "overlap:dismiss"))


def can_manage_users_and_roles(role: str) -> bool:
    """Return True if role can create users and update user roles."""
    return can_all(role, ("user:create", "user:update_role"))


def get_roles_with_overlap_dismiss() -> tuple[str, ...]:
    """Return all roles permitted to dismiss overlap flags."""
    return get_roles_with_action("overlap:dismiss")


def get_roles_with_overlap_coordinate() -> tuple[str, ...]:
    """Return all roles permitted to coordinate overlap threads."""
    return get_roles_with_action("overlap:coordinate")


def can_manage_institutions_verify_and_import(role: str) -> bool:
    """Return True if role can both verify and import institutions."""
    return can_all(role, ("institution:verify", "institution:import"))


def can_read_cases_or_overlaps(role: str) -> bool:
    """Return True if role can list cases or overlap flags."""
    return can_any(role, ("case:list", "overlap:list"))


def get_roles_with_overlap_decide() -> tuple[str, ...]:
    """Return all roles permitted to decide overlap flags."""
    return get_roles_with_action("overlap:decide")


def get_roles_with_alert_ack() -> tuple[str, ...]:
    """Return all roles permitted to acknowledge alerts."""
    return get_roles_with_action("alert:ack")


def can_manage_alerts_list_and_ack(role: str) -> bool:
    """Return True if role can both list and acknowledge alerts."""
    return can_all(role, ("alert:list", "alert:ack"))


def can_read_institutions_or_bureaus(role: str) -> bool:
    """Return True if role can read institutions or list bureaus."""
    return can_any(role, ("institution:read", "bureau:list"))


def get_roles_with_case_transfer_propose() -> tuple[str, ...]:
    """Return all roles permitted to propose case transfers."""
    return get_roles_with_action("case:transfer_propose")


def get_roles_with_case_read_events() -> tuple[str, ...]:
    """Return all roles permitted to read case event logs."""
    return get_roles_with_action("case:read_events")


def can_propose_or_resolve_transfers(role: str) -> bool:
    """Return True if role can propose or resolve case transfers."""
    return can_any(role, ("case:transfer_propose", "case:transfer_resolve"))


def can_list_regions_or_bureaus(role: str) -> bool:
    """Return True if role can list regions or bureaus."""
    return can_any(role, ("region:list", "bureau:list"))


def get_roles_with_user_list() -> tuple[str, ...]:
    """Return all roles permitted to list users."""
    return get_roles_with_action("user:list")


def get_roles_with_user_read() -> tuple[str, ...]:
    """Return all roles permitted to read user profiles."""
    return get_roles_with_action("user:read")


def can_manage_bureaus_list_and_manage(role: str) -> bool:
    """Return True if role can both list and manage bureaus."""
    return can_all(role, ("bureau:list", "bureau:manage"))


def can_manage_regions_list_and_manage(role: str) -> bool:
    """Return True if role can both list and manage regions."""
    return can_all(role, ("region:list", "region:manage"))


def get_roles_with_user_create() -> tuple[str, ...]:
    """Return all roles permitted to create user accounts."""
    return get_roles_with_action("user:create")


def get_roles_with_user_deactivate() -> tuple[str, ...]:
    """Return all roles permitted to deactivate user accounts."""
    return get_roles_with_action("user:deactivate")


def can_manage_institution_aliases(role: str) -> bool:
    """Return True if role is permitted to manage institution aliases."""
    return can_any(role, ("institution:alias_manage",))


def can_list_or_read_audit_and_cases(role: str) -> bool:
    """Return True if role can read audit logs and list cases."""
    return can_all(role, ("audit:read", "case:list"))


def get_roles_with_user_assign() -> tuple[str, ...]:
    """Return all roles permitted to assign users."""
    return get_roles_with_action("user:assign")


def get_roles_with_user_update_role() -> tuple[str, ...]:
    """Return all roles permitted to update user roles."""
    return get_roles_with_action("user:update_role")


def can_manage_sessions_list_and_revoke(role: str) -> bool:
    """Return True if role can both list and revoke own sessions."""
    return can_all(role, ("session:list_own", "session:revoke_own"))


def can_manage_own_totp(role: str) -> bool:
    """Return True if role is permitted to enroll self TOTP."""
    return can_any(role, ("totp:enroll_self",))


def get_roles_with_view_manage() -> tuple[str, ...]:
    """Return all roles permitted to manage saved views."""
    return get_roles_with_action("view:manage")


def get_roles_with_institution_verify() -> tuple[str, ...]:
    """Return all roles permitted to verify institutions."""
    return get_roles_with_action("institution:verify")


def can_manage_cases_assign_and_escalate(role: str) -> bool:
    """Return True if role can both assign and escalate cases."""
    return can_all(role, ("case:assign", "case:escalate"))


def can_read_audit_and_list_alerts(role: str) -> bool:
    """Return True if role can both read audit logs and list alerts."""
    return can_all(role, ("audit:read", "alert:list"))


def get_roles_with_bureau_list() -> tuple[str, ...]:
    """Return all roles permitted to list bureaus."""
    return get_roles_with_action("bureau:list")


def get_roles_with_region_list() -> tuple[str, ...]:
    """Return all roles permitted to list regions."""
    return get_roles_with_action("region:list")


def can_manage_overlaps_confirm_and_dismiss(role: str) -> bool:
    """Return True if role can both confirm and dismiss overlap flags."""
    return can_all(role, ("overlap:confirm", "overlap:dismiss"))


def can_read_users_and_bureaus(role: str) -> bool:
    """Return True if role can both read users and list bureaus."""
    return can_all(role, ("user:read", "bureau:list"))


def get_roles_with_institution_list() -> tuple[str, ...]:
    """Return all roles permitted to list institutions."""
    return get_roles_with_action("institution:list")


def get_roles_with_institution_read() -> tuple[str, ...]:
    """Return all roles permitted to read institution records."""
    return get_roles_with_action("institution:read")


def can_manage_cases_dispose_and_reopen(role: str) -> bool:
    """Return True if role can both dispose and reopen cases."""
    return can_all(role, ("case:dispose", "case:reopen"))


def can_list_bureaus_and_regions(role: str) -> bool:
    """Return True if role can both list bureaus and list regions."""
    return can_all(role, ("bureau:list", "region:list"))
