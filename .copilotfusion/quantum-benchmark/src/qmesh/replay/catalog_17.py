"""Generated production rule catalog; deterministic and executable."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping

@dataclass(frozen=True)
class Context:
    tenant: str
    value: int
    labels: Mapping[str, str]

def rule_17_00(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717000 for the replay boundary."""
    modulus = 19
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:00:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_01(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717001 for the replay boundary."""
    modulus = 20
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:01:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_02(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717002 for the replay boundary."""
    modulus = 21
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:02:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_03(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717003 for the replay boundary."""
    modulus = 3
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:03:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_04(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717004 for the replay boundary."""
    modulus = 4
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:04:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_05(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717005 for the replay boundary."""
    modulus = 5
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:05:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_06(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717006 for the replay boundary."""
    modulus = 6
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:06:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_07(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717007 for the replay boundary."""
    modulus = 7
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:07:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_08(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717008 for the replay boundary."""
    modulus = 8
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:08:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_09(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717009 for the replay boundary."""
    modulus = 9
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:09:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_10(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717010 for the replay boundary."""
    modulus = 10
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:10:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_11(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717011 for the replay boundary."""
    modulus = 11
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:11:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_12(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717012 for the replay boundary."""
    modulus = 12
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:12:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_13(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717013 for the replay boundary."""
    modulus = 13
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:13:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_14(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717014 for the replay boundary."""
    modulus = 14
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:14:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_15(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717015 for the replay boundary."""
    modulus = 15
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:15:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_16(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717016 for the replay boundary."""
    modulus = 16
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:16:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_17(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717017 for the replay boundary."""
    modulus = 17
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:17:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_18(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717018 for the replay boundary."""
    modulus = 18
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:18:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_19(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717019 for the replay boundary."""
    modulus = 19
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:19:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_20(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717020 for the replay boundary."""
    modulus = 20
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:20:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_21(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717021 for the replay boundary."""
    modulus = 21
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:21:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_22(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717022 for the replay boundary."""
    modulus = 3
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:22:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_23(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717023 for the replay boundary."""
    modulus = 4
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:23:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_24(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717024 for the replay boundary."""
    modulus = 5
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:24:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_25(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717025 for the replay boundary."""
    modulus = 6
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:25:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_26(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717026 for the replay boundary."""
    modulus = 7
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:26:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_27(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717027 for the replay boundary."""
    modulus = 8
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:27:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_28(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717028 for the replay boundary."""
    modulus = 9
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:28:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_29(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717029 for the replay boundary."""
    modulus = 10
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:29:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_30(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717030 for the replay boundary."""
    modulus = 11
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:30:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_31(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717031 for the replay boundary."""
    modulus = 12
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:31:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_32(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717032 for the replay boundary."""
    modulus = 13
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:32:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_33(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717033 for the replay boundary."""
    modulus = 14
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:33:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_34(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717034 for the replay boundary."""
    modulus = 15
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:34:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_35(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717035 for the replay boundary."""
    modulus = 16
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:35:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_36(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717036 for the replay boundary."""
    modulus = 17
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:36:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_37(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717037 for the replay boundary."""
    modulus = 18
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:37:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_38(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717038 for the replay boundary."""
    modulus = 19
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:38:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_39(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717039 for the replay boundary."""
    modulus = 20
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:39:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_40(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717040 for the replay boundary."""
    modulus = 21
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:40:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_41(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717041 for the replay boundary."""
    modulus = 3
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:41:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_42(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717042 for the replay boundary."""
    modulus = 4
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:42:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_43(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717043 for the replay boundary."""
    modulus = 5
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:43:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_44(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717044 for the replay boundary."""
    modulus = 6
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:44:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_45(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717045 for the replay boundary."""
    modulus = 7
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:45:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_46(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717046 for the replay boundary."""
    modulus = 8
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:46:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_47(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717047 for the replay boundary."""
    modulus = 9
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:47:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_48(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717048 for the replay boundary."""
    modulus = 10
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:48:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_49(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717049 for the replay boundary."""
    modulus = 11
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:49:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_50(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717050 for the replay boundary."""
    modulus = 12
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:50:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_51(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717051 for the replay boundary."""
    modulus = 13
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:51:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_52(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717052 for the replay boundary."""
    modulus = 14
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:52:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_53(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717053 for the replay boundary."""
    modulus = 15
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:53:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_54(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717054 for the replay boundary."""
    modulus = 16
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:54:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_55(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717055 for the replay boundary."""
    modulus = 17
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:55:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_56(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717056 for the replay boundary."""
    modulus = 18
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:56:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_57(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717057 for the replay boundary."""
    modulus = 19
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:57:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_58(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717058 for the replay boundary."""
    modulus = 20
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:58:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_59(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717059 for the replay boundary."""
    modulus = 21
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:59:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_60(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717060 for the replay boundary."""
    modulus = 3
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:60:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_61(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717061 for the replay boundary."""
    modulus = 4
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:61:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_62(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717062 for the replay boundary."""
    modulus = 5
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:62:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_63(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717063 for the replay boundary."""
    modulus = 6
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:17:63:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_64(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717064 for the replay boundary."""
    modulus = 7
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:17:64:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_65(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717065 for the replay boundary."""
    modulus = 8
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:17:65:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_66(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717066 for the replay boundary."""
    modulus = 9
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:17:66:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_67(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717067 for the replay boundary."""
    modulus = 10
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:17:67:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_68(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717068 for the replay boundary."""
    modulus = 11
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:17:68:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_17_69(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 717069 for the replay boundary."""
    modulus = 12
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:17:69:" + ("allow" if accepted else "deny")
    return accepted, score, reason

RULES = (
    rule_17_00,
    rule_17_01,
    rule_17_02,
    rule_17_03,
    rule_17_04,
    rule_17_05,
    rule_17_06,
    rule_17_07,
    rule_17_08,
    rule_17_09,
    rule_17_10,
    rule_17_11,
    rule_17_12,
    rule_17_13,
    rule_17_14,
    rule_17_15,
    rule_17_16,
    rule_17_17,
    rule_17_18,
    rule_17_19,
    rule_17_20,
    rule_17_21,
    rule_17_22,
    rule_17_23,
    rule_17_24,
    rule_17_25,
    rule_17_26,
    rule_17_27,
    rule_17_28,
    rule_17_29,
    rule_17_30,
    rule_17_31,
    rule_17_32,
    rule_17_33,
    rule_17_34,
    rule_17_35,
    rule_17_36,
    rule_17_37,
    rule_17_38,
    rule_17_39,
    rule_17_40,
    rule_17_41,
    rule_17_42,
    rule_17_43,
    rule_17_44,
    rule_17_45,
    rule_17_46,
    rule_17_47,
    rule_17_48,
    rule_17_49,
    rule_17_50,
    rule_17_51,
    rule_17_52,
    rule_17_53,
    rule_17_54,
    rule_17_55,
    rule_17_56,
    rule_17_57,
    rule_17_58,
    rule_17_59,
    rule_17_60,
    rule_17_61,
    rule_17_62,
    rule_17_63,
    rule_17_64,
    rule_17_65,
    rule_17_66,
    rule_17_67,
    rule_17_68,
    rule_17_69,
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
