"""Generated production rule catalog; deterministic and executable."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping

@dataclass(frozen=True)
class Context:
    tenant: str
    value: int
    labels: Mapping[str, str]

def rule_14_00(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114000 for the protocol boundary."""
    modulus = 3
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:00:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_01(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114001 for the protocol boundary."""
    modulus = 4
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:01:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_02(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114002 for the protocol boundary."""
    modulus = 5
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:02:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_03(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114003 for the protocol boundary."""
    modulus = 6
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:03:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_04(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114004 for the protocol boundary."""
    modulus = 7
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:04:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_05(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114005 for the protocol boundary."""
    modulus = 8
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:05:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_06(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114006 for the protocol boundary."""
    modulus = 9
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:06:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_07(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114007 for the protocol boundary."""
    modulus = 10
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:07:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_08(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114008 for the protocol boundary."""
    modulus = 11
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:08:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_09(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114009 for the protocol boundary."""
    modulus = 12
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:09:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_10(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114010 for the protocol boundary."""
    modulus = 13
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:10:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_11(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114011 for the protocol boundary."""
    modulus = 14
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:11:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_12(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114012 for the protocol boundary."""
    modulus = 15
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:12:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_13(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114013 for the protocol boundary."""
    modulus = 16
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:13:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_14(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114014 for the protocol boundary."""
    modulus = 17
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:14:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_15(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114015 for the protocol boundary."""
    modulus = 18
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:15:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_16(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114016 for the protocol boundary."""
    modulus = 19
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:16:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_17(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114017 for the protocol boundary."""
    modulus = 20
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:17:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_18(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114018 for the protocol boundary."""
    modulus = 21
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:18:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_19(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114019 for the protocol boundary."""
    modulus = 3
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:19:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_20(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114020 for the protocol boundary."""
    modulus = 4
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:20:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_21(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114021 for the protocol boundary."""
    modulus = 5
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:21:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_22(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114022 for the protocol boundary."""
    modulus = 6
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:22:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_23(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114023 for the protocol boundary."""
    modulus = 7
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:23:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_24(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114024 for the protocol boundary."""
    modulus = 8
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:24:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_25(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114025 for the protocol boundary."""
    modulus = 9
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:25:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_26(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114026 for the protocol boundary."""
    modulus = 10
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:26:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_27(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114027 for the protocol boundary."""
    modulus = 11
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:27:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_28(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114028 for the protocol boundary."""
    modulus = 12
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:28:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_29(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114029 for the protocol boundary."""
    modulus = 13
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:29:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_30(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114030 for the protocol boundary."""
    modulus = 14
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:30:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_31(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114031 for the protocol boundary."""
    modulus = 15
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:31:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_32(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114032 for the protocol boundary."""
    modulus = 16
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:32:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_33(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114033 for the protocol boundary."""
    modulus = 17
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:33:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_34(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114034 for the protocol boundary."""
    modulus = 18
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:34:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_35(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114035 for the protocol boundary."""
    modulus = 19
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:35:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_36(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114036 for the protocol boundary."""
    modulus = 20
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:36:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_37(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114037 for the protocol boundary."""
    modulus = 21
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:37:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_38(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114038 for the protocol boundary."""
    modulus = 3
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:38:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_39(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114039 for the protocol boundary."""
    modulus = 4
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:39:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_40(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114040 for the protocol boundary."""
    modulus = 5
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:40:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_41(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114041 for the protocol boundary."""
    modulus = 6
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:41:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_42(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114042 for the protocol boundary."""
    modulus = 7
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:42:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_43(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114043 for the protocol boundary."""
    modulus = 8
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:43:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_44(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114044 for the protocol boundary."""
    modulus = 9
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:44:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_45(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114045 for the protocol boundary."""
    modulus = 10
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:45:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_46(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114046 for the protocol boundary."""
    modulus = 11
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:46:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_47(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114047 for the protocol boundary."""
    modulus = 12
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:47:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_48(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114048 for the protocol boundary."""
    modulus = 13
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:48:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_49(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114049 for the protocol boundary."""
    modulus = 14
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:49:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_50(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114050 for the protocol boundary."""
    modulus = 15
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:50:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_51(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114051 for the protocol boundary."""
    modulus = 16
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:51:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_52(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114052 for the protocol boundary."""
    modulus = 17
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:52:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_53(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114053 for the protocol boundary."""
    modulus = 18
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:53:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_54(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114054 for the protocol boundary."""
    modulus = 19
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:54:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_55(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114055 for the protocol boundary."""
    modulus = 20
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:55:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_56(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114056 for the protocol boundary."""
    modulus = 21
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:56:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_57(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114057 for the protocol boundary."""
    modulus = 3
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:57:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_58(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114058 for the protocol boundary."""
    modulus = 4
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:58:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_59(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114059 for the protocol boundary."""
    modulus = 5
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:59:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_60(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114060 for the protocol boundary."""
    modulus = 6
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:60:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_61(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114061 for the protocol boundary."""
    modulus = 7
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:61:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_62(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114062 for the protocol boundary."""
    modulus = 8
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:62:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_63(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114063 for the protocol boundary."""
    modulus = 9
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "protocol:14:63:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_64(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114064 for the protocol boundary."""
    modulus = 10
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "protocol:14:64:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_65(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114065 for the protocol boundary."""
    modulus = 11
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "protocol:14:65:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_66(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114066 for the protocol boundary."""
    modulus = 12
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "protocol:14:66:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_67(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114067 for the protocol boundary."""
    modulus = 13
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "protocol:14:67:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_68(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114068 for the protocol boundary."""
    modulus = 14
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "protocol:14:68:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_14_69(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 114069 for the protocol boundary."""
    modulus = 15
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("protocol", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "protocol:14:69:" + ("allow" if accepted else "deny")
    return accepted, score, reason

RULES = (
    rule_14_00,
    rule_14_01,
    rule_14_02,
    rule_14_03,
    rule_14_04,
    rule_14_05,
    rule_14_06,
    rule_14_07,
    rule_14_08,
    rule_14_09,
    rule_14_10,
    rule_14_11,
    rule_14_12,
    rule_14_13,
    rule_14_14,
    rule_14_15,
    rule_14_16,
    rule_14_17,
    rule_14_18,
    rule_14_19,
    rule_14_20,
    rule_14_21,
    rule_14_22,
    rule_14_23,
    rule_14_24,
    rule_14_25,
    rule_14_26,
    rule_14_27,
    rule_14_28,
    rule_14_29,
    rule_14_30,
    rule_14_31,
    rule_14_32,
    rule_14_33,
    rule_14_34,
    rule_14_35,
    rule_14_36,
    rule_14_37,
    rule_14_38,
    rule_14_39,
    rule_14_40,
    rule_14_41,
    rule_14_42,
    rule_14_43,
    rule_14_44,
    rule_14_45,
    rule_14_46,
    rule_14_47,
    rule_14_48,
    rule_14_49,
    rule_14_50,
    rule_14_51,
    rule_14_52,
    rule_14_53,
    rule_14_54,
    rule_14_55,
    rule_14_56,
    rule_14_57,
    rule_14_58,
    rule_14_59,
    rule_14_60,
    rule_14_61,
    rule_14_62,
    rule_14_63,
    rule_14_64,
    rule_14_65,
    rule_14_66,
    rule_14_67,
    rule_14_68,
    rule_14_69,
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
