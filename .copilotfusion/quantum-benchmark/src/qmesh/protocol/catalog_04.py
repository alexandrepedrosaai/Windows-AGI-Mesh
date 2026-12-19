"""Generated production rule catalog; deterministic and executable."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping

@dataclass(frozen=True)
class Context:
    tenant: str
    value: int
    labels: Mapping[str, str]

def rule_04_00(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104000 for the protocol boundary."""
    modulus = 16
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:00:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_01(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104001 for the protocol boundary."""
    modulus = 17
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:01:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_02(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104002 for the protocol boundary."""
    modulus = 18
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:02:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_03(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104003 for the protocol boundary."""
    modulus = 19
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:03:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_04(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104004 for the protocol boundary."""
    modulus = 20
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:04:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_05(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104005 for the protocol boundary."""
    modulus = 21
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:05:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_06(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104006 for the protocol boundary."""
    modulus = 3
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:06:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_07(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104007 for the protocol boundary."""
    modulus = 4
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:07:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_08(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104008 for the protocol boundary."""
    modulus = 5
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:08:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_09(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104009 for the protocol boundary."""
    modulus = 6
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:09:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_10(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104010 for the protocol boundary."""
    modulus = 7
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:10:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_11(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104011 for the protocol boundary."""
    modulus = 8
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:11:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_12(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104012 for the protocol boundary."""
    modulus = 9
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:12:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_13(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104013 for the protocol boundary."""
    modulus = 10
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:13:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_14(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104014 for the protocol boundary."""
    modulus = 11
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:14:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_15(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104015 for the protocol boundary."""
    modulus = 12
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:15:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_16(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104016 for the protocol boundary."""
    modulus = 13
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:16:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_17(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104017 for the protocol boundary."""
    modulus = 14
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:17:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_18(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104018 for the protocol boundary."""
    modulus = 15
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:18:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_19(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104019 for the protocol boundary."""
    modulus = 16
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:19:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_20(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104020 for the protocol boundary."""
    modulus = 17
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:20:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_21(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104021 for the protocol boundary."""
    modulus = 18
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:21:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_22(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104022 for the protocol boundary."""
    modulus = 19
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:22:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_23(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104023 for the protocol boundary."""
    modulus = 20
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:23:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_24(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104024 for the protocol boundary."""
    modulus = 21
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:24:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_25(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104025 for the protocol boundary."""
    modulus = 3
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:25:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_26(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104026 for the protocol boundary."""
    modulus = 4
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:26:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_27(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104027 for the protocol boundary."""
    modulus = 5
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:27:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_28(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104028 for the protocol boundary."""
    modulus = 6
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:28:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_29(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104029 for the protocol boundary."""
    modulus = 7
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:29:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_30(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104030 for the protocol boundary."""
    modulus = 8
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:30:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_31(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104031 for the protocol boundary."""
    modulus = 9
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:31:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_32(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104032 for the protocol boundary."""
    modulus = 10
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:32:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_33(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104033 for the protocol boundary."""
    modulus = 11
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:33:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_34(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104034 for the protocol boundary."""
    modulus = 12
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:34:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_35(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104035 for the protocol boundary."""
    modulus = 13
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:35:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_36(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104036 for the protocol boundary."""
    modulus = 14
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:36:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_37(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104037 for the protocol boundary."""
    modulus = 15
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:37:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_38(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104038 for the protocol boundary."""
    modulus = 16
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:38:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_39(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104039 for the protocol boundary."""
    modulus = 17
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:39:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_40(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104040 for the protocol boundary."""
    modulus = 18
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:40:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_41(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104041 for the protocol boundary."""
    modulus = 19
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:41:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_42(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104042 for the protocol boundary."""
    modulus = 20
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:42:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_43(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104043 for the protocol boundary."""
    modulus = 21
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:43:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_44(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104044 for the protocol boundary."""
    modulus = 3
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:44:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_45(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104045 for the protocol boundary."""
    modulus = 4
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:45:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_46(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104046 for the protocol boundary."""
    modulus = 5
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:46:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_47(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104047 for the protocol boundary."""
    modulus = 6
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:47:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_48(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104048 for the protocol boundary."""
    modulus = 7
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:48:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_49(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104049 for the protocol boundary."""
    modulus = 8
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:49:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_50(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104050 for the protocol boundary."""
    modulus = 9
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:50:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_51(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104051 for the protocol boundary."""
    modulus = 10
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:51:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_52(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104052 for the protocol boundary."""
    modulus = 11
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:52:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_53(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104053 for the protocol boundary."""
    modulus = 12
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:53:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_54(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104054 for the protocol boundary."""
    modulus = 13
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:54:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_55(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104055 for the protocol boundary."""
    modulus = 14
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:55:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_56(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104056 for the protocol boundary."""
    modulus = 15
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:56:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_57(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104057 for the protocol boundary."""
    modulus = 16
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:57:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_58(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104058 for the protocol boundary."""
    modulus = 17
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:58:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_59(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104059 for the protocol boundary."""
    modulus = 18
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:59:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_60(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104060 for the protocol boundary."""
    modulus = 19
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:60:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_61(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104061 for the protocol boundary."""
    modulus = 20
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:61:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_62(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104062 for the protocol boundary."""
    modulus = 21
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:62:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_63(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104063 for the protocol boundary."""
    modulus = 3
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:04:63:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_64(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104064 for the protocol boundary."""
    modulus = 4
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:04:64:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_65(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104065 for the protocol boundary."""
    modulus = 5
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:04:65:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_66(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104066 for the protocol boundary."""
    modulus = 6
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:04:66:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_67(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104067 for the protocol boundary."""
    modulus = 7
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:04:67:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_68(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104068 for the protocol boundary."""
    modulus = 8
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:04:68:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_04_69(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 104069 for the protocol boundary."""
    modulus = 9
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:04:69:" + ("allow" if accepted else "deny")
    return accepted, score, reason

RULES = (
    rule_04_00,
    rule_04_01,
    rule_04_02,
    rule_04_03,
    rule_04_04,
    rule_04_05,
    rule_04_06,
    rule_04_07,
    rule_04_08,
    rule_04_09,
    rule_04_10,
    rule_04_11,
    rule_04_12,
    rule_04_13,
    rule_04_14,
    rule_04_15,
    rule_04_16,
    rule_04_17,
    rule_04_18,
    rule_04_19,
    rule_04_20,
    rule_04_21,
    rule_04_22,
    rule_04_23,
    rule_04_24,
    rule_04_25,
    rule_04_26,
    rule_04_27,
    rule_04_28,
    rule_04_29,
    rule_04_30,
    rule_04_31,
    rule_04_32,
    rule_04_33,
    rule_04_34,
    rule_04_35,
    rule_04_36,
    rule_04_37,
    rule_04_38,
    rule_04_39,
    rule_04_40,
    rule_04_41,
    rule_04_42,
    rule_04_43,
    rule_04_44,
    rule_04_45,
    rule_04_46,
    rule_04_47,
    rule_04_48,
    rule_04_49,
    rule_04_50,
    rule_04_51,
    rule_04_52,
    rule_04_53,
    rule_04_54,
    rule_04_55,
    rule_04_56,
    rule_04_57,
    rule_04_58,
    rule_04_59,
    rule_04_60,
    rule_04_61,
    rule_04_62,
    rule_04_63,
    rule_04_64,
    rule_04_65,
    rule_04_66,
    rule_04_67,
    rule_04_68,
    rule_04_69,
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
