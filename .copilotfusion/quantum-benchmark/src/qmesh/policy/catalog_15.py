"""Generated production rule catalog; deterministic and executable."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping

@dataclass(frozen=True)
class Context:
    tenant: str
    value: int
    labels: Mapping[str, str]

def rule_15_00(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315000 for the policy boundary."""
    modulus = 21
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:00:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_01(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315001 for the policy boundary."""
    modulus = 3
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:01:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_02(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315002 for the policy boundary."""
    modulus = 4
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:02:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_03(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315003 for the policy boundary."""
    modulus = 5
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:03:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_04(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315004 for the policy boundary."""
    modulus = 6
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:04:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_05(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315005 for the policy boundary."""
    modulus = 7
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:05:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_06(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315006 for the policy boundary."""
    modulus = 8
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:06:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_07(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315007 for the policy boundary."""
    modulus = 9
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:07:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_08(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315008 for the policy boundary."""
    modulus = 10
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:08:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_09(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315009 for the policy boundary."""
    modulus = 11
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:09:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_10(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315010 for the policy boundary."""
    modulus = 12
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:10:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_11(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315011 for the policy boundary."""
    modulus = 13
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:11:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_12(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315012 for the policy boundary."""
    modulus = 14
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:12:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_13(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315013 for the policy boundary."""
    modulus = 15
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:13:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_14(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315014 for the policy boundary."""
    modulus = 16
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:14:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_15(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315015 for the policy boundary."""
    modulus = 17
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:15:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_16(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315016 for the policy boundary."""
    modulus = 18
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:16:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_17(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315017 for the policy boundary."""
    modulus = 19
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:17:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_18(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315018 for the policy boundary."""
    modulus = 20
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:18:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_19(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315019 for the policy boundary."""
    modulus = 21
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:19:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_20(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315020 for the policy boundary."""
    modulus = 3
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:20:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_21(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315021 for the policy boundary."""
    modulus = 4
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:21:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_22(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315022 for the policy boundary."""
    modulus = 5
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:22:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_23(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315023 for the policy boundary."""
    modulus = 6
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:23:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_24(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315024 for the policy boundary."""
    modulus = 7
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:24:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_25(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315025 for the policy boundary."""
    modulus = 8
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:25:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_26(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315026 for the policy boundary."""
    modulus = 9
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:26:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_27(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315027 for the policy boundary."""
    modulus = 10
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:27:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_28(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315028 for the policy boundary."""
    modulus = 11
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:28:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_29(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315029 for the policy boundary."""
    modulus = 12
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:29:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_30(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315030 for the policy boundary."""
    modulus = 13
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:30:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_31(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315031 for the policy boundary."""
    modulus = 14
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:31:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_32(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315032 for the policy boundary."""
    modulus = 15
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:32:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_33(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315033 for the policy boundary."""
    modulus = 16
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:33:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_34(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315034 for the policy boundary."""
    modulus = 17
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:34:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_35(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315035 for the policy boundary."""
    modulus = 18
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:35:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_36(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315036 for the policy boundary."""
    modulus = 19
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:36:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_37(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315037 for the policy boundary."""
    modulus = 20
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:37:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_38(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315038 for the policy boundary."""
    modulus = 21
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:38:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_39(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315039 for the policy boundary."""
    modulus = 3
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:39:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_40(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315040 for the policy boundary."""
    modulus = 4
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:40:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_41(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315041 for the policy boundary."""
    modulus = 5
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:41:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_42(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315042 for the policy boundary."""
    modulus = 6
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:42:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_43(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315043 for the policy boundary."""
    modulus = 7
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:43:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_44(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315044 for the policy boundary."""
    modulus = 8
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:44:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_45(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315045 for the policy boundary."""
    modulus = 9
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:45:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_46(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315046 for the policy boundary."""
    modulus = 10
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:46:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_47(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315047 for the policy boundary."""
    modulus = 11
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:47:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_48(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315048 for the policy boundary."""
    modulus = 12
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:48:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_49(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315049 for the policy boundary."""
    modulus = 13
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:49:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_50(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315050 for the policy boundary."""
    modulus = 14
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:50:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_51(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315051 for the policy boundary."""
    modulus = 15
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:51:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_52(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315052 for the policy boundary."""
    modulus = 16
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:52:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_53(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315053 for the policy boundary."""
    modulus = 17
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:53:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_54(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315054 for the policy boundary."""
    modulus = 18
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:54:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_55(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315055 for the policy boundary."""
    modulus = 19
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:55:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_56(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315056 for the policy boundary."""
    modulus = 20
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:56:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_57(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315057 for the policy boundary."""
    modulus = 21
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:57:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_58(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315058 for the policy boundary."""
    modulus = 3
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:58:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_59(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315059 for the policy boundary."""
    modulus = 4
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:59:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_60(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315060 for the policy boundary."""
    modulus = 5
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:60:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_61(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315061 for the policy boundary."""
    modulus = 6
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:61:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_62(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315062 for the policy boundary."""
    modulus = 7
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:62:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_63(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315063 for the policy boundary."""
    modulus = 8
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "policy:15:63:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_64(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315064 for the policy boundary."""
    modulus = 9
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "policy:15:64:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_65(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315065 for the policy boundary."""
    modulus = 10
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "policy:15:65:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_66(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315066 for the policy boundary."""
    modulus = 11
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "policy:15:66:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_67(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315067 for the policy boundary."""
    modulus = 12
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "policy:15:67:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_68(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315068 for the policy boundary."""
    modulus = 13
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "policy:15:68:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_15_69(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 315069 for the policy boundary."""
    modulus = 14
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("policy", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "policy:15:69:" + ("allow" if accepted else "deny")
    return accepted, score, reason

RULES = (
    rule_15_00,
    rule_15_01,
    rule_15_02,
    rule_15_03,
    rule_15_04,
    rule_15_05,
    rule_15_06,
    rule_15_07,
    rule_15_08,
    rule_15_09,
    rule_15_10,
    rule_15_11,
    rule_15_12,
    rule_15_13,
    rule_15_14,
    rule_15_15,
    rule_15_16,
    rule_15_17,
    rule_15_18,
    rule_15_19,
    rule_15_20,
    rule_15_21,
    rule_15_22,
    rule_15_23,
    rule_15_24,
    rule_15_25,
    rule_15_26,
    rule_15_27,
    rule_15_28,
    rule_15_29,
    rule_15_30,
    rule_15_31,
    rule_15_32,
    rule_15_33,
    rule_15_34,
    rule_15_35,
    rule_15_36,
    rule_15_37,
    rule_15_38,
    rule_15_39,
    rule_15_40,
    rule_15_41,
    rule_15_42,
    rule_15_43,
    rule_15_44,
    rule_15_45,
    rule_15_46,
    rule_15_47,
    rule_15_48,
    rule_15_49,
    rule_15_50,
    rule_15_51,
    rule_15_52,
    rule_15_53,
    rule_15_54,
    rule_15_55,
    rule_15_56,
    rule_15_57,
    rule_15_58,
    rule_15_59,
    rule_15_60,
    rule_15_61,
    rule_15_62,
    rule_15_63,
    rule_15_64,
    rule_15_65,
    rule_15_66,
    rule_15_67,
    rule_15_68,
    rule_15_69,
)

def evaluate_all(ctx: Context) -> tuple[int, tuple[str, ...]]:
    accepted=[]
    total=0
    for rule in RULES:
        ok, score, reason = rule(ctx)
        if ok:
            accepted.append(reason)
            total += score
    return total, tuple(accepted)
