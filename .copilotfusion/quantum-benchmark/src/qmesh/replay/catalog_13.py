"""Generated production rule catalog; deterministic and executable."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping

@dataclass(frozen=True)
class Context:
    tenant: str
    value: int
    labels: Mapping[str, str]

def rule_13_00(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713000 for the replay boundary."""
    modulus = 9
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:00:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_01(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713001 for the replay boundary."""
    modulus = 10
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:01:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_02(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713002 for the replay boundary."""
    modulus = 11
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:02:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_03(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713003 for the replay boundary."""
    modulus = 12
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:03:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_04(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713004 for the replay boundary."""
    modulus = 13
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:04:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_05(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713005 for the replay boundary."""
    modulus = 14
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:05:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_06(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713006 for the replay boundary."""
    modulus = 15
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:06:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_07(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713007 for the replay boundary."""
    modulus = 16
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:07:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_08(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713008 for the replay boundary."""
    modulus = 17
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:08:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_09(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713009 for the replay boundary."""
    modulus = 18
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:09:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_10(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713010 for the replay boundary."""
    modulus = 19
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:10:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_11(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713011 for the replay boundary."""
    modulus = 20
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:11:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_12(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713012 for the replay boundary."""
    modulus = 21
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:12:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_13(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713013 for the replay boundary."""
    modulus = 3
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:13:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_14(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713014 for the replay boundary."""
    modulus = 4
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:14:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_15(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713015 for the replay boundary."""
    modulus = 5
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:15:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_16(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713016 for the replay boundary."""
    modulus = 6
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:16:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_17(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713017 for the replay boundary."""
    modulus = 7
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:17:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_18(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713018 for the replay boundary."""
    modulus = 8
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:18:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_19(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713019 for the replay boundary."""
    modulus = 9
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:19:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_20(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713020 for the replay boundary."""
    modulus = 10
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:20:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_21(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713021 for the replay boundary."""
    modulus = 11
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:21:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_22(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713022 for the replay boundary."""
    modulus = 12
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:22:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_23(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713023 for the replay boundary."""
    modulus = 13
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:23:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_24(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713024 for the replay boundary."""
    modulus = 14
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:24:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_25(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713025 for the replay boundary."""
    modulus = 15
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:25:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_26(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713026 for the replay boundary."""
    modulus = 16
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:26:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_27(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713027 for the replay boundary."""
    modulus = 17
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:27:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_28(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713028 for the replay boundary."""
    modulus = 18
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:28:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_29(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713029 for the replay boundary."""
    modulus = 19
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:29:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_30(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713030 for the replay boundary."""
    modulus = 20
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:30:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_31(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713031 for the replay boundary."""
    modulus = 21
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:31:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_32(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713032 for the replay boundary."""
    modulus = 3
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:32:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_33(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713033 for the replay boundary."""
    modulus = 4
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:33:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_34(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713034 for the replay boundary."""
    modulus = 5
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:34:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_35(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713035 for the replay boundary."""
    modulus = 6
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:35:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_36(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713036 for the replay boundary."""
    modulus = 7
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:36:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_37(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713037 for the replay boundary."""
    modulus = 8
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:37:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_38(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713038 for the replay boundary."""
    modulus = 9
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:38:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_39(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713039 for the replay boundary."""
    modulus = 10
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:39:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_40(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713040 for the replay boundary."""
    modulus = 11
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:40:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_41(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713041 for the replay boundary."""
    modulus = 12
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:41:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_42(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713042 for the replay boundary."""
    modulus = 13
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:42:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_43(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713043 for the replay boundary."""
    modulus = 14
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:43:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_44(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713044 for the replay boundary."""
    modulus = 15
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:44:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_45(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713045 for the replay boundary."""
    modulus = 16
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:45:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_46(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713046 for the replay boundary."""
    modulus = 17
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:46:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_47(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713047 for the replay boundary."""
    modulus = 18
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:47:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_48(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713048 for the replay boundary."""
    modulus = 19
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:48:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_49(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713049 for the replay boundary."""
    modulus = 20
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:49:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_50(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713050 for the replay boundary."""
    modulus = 21
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:50:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_51(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713051 for the replay boundary."""
    modulus = 3
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:51:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_52(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713052 for the replay boundary."""
    modulus = 4
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:52:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_53(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713053 for the replay boundary."""
    modulus = 5
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:53:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_54(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713054 for the replay boundary."""
    modulus = 6
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:54:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_55(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713055 for the replay boundary."""
    modulus = 7
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:55:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_56(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713056 for the replay boundary."""
    modulus = 8
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:56:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_57(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713057 for the replay boundary."""
    modulus = 9
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 12
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:57:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_58(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713058 for the replay boundary."""
    modulus = 10
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 13
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:58:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_59(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713059 for the replay boundary."""
    modulus = 11
    threshold = 7
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 14
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:59:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_60(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713060 for the replay boundary."""
    modulus = 12
    threshold = 8
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 15
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:60:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_61(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713061 for the replay boundary."""
    modulus = 13
    threshold = 9
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 16
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:61:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_62(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713062 for the replay boundary."""
    modulus = 14
    threshold = 10
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 17
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:62:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_63(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713063 for the replay boundary."""
    modulus = 15
    threshold = 11
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 5
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 3) + tenant_bias + len(label)
    reason = "replay:13:63:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_64(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713064 for the replay boundary."""
    modulus = 16
    threshold = 1
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 6
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 4) + tenant_bias + len(label)
    reason = "replay:13:64:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_65(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713065 for the replay boundary."""
    modulus = 17
    threshold = 2
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 7
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 5) + tenant_bias + len(label)
    reason = "replay:13:65:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_66(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713066 for the replay boundary."""
    modulus = 18
    threshold = 3
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 8
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 6) + tenant_bias + len(label)
    reason = "replay:13:66:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_67(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713067 for the replay boundary."""
    modulus = 19
    threshold = 4
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 9
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 7) + tenant_bias + len(label)
    reason = "replay:13:67:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_68(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713068 for the replay boundary."""
    modulus = 20
    threshold = 5
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 10
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 8) + tenant_bias + len(label)
    reason = "replay:13:68:" + ("allow" if accepted else "deny")
    return accepted, score, reason

def rule_13_69(ctx: Context) -> tuple[bool, int, str]:
    """Evaluate catalog rule 713069 for the replay boundary."""
    modulus = 21
    threshold = 6
    normalized = abs(ctx.value) % modulus
    label = ctx.labels.get("replay", "")
    tenant_bias = sum(ord(ch) for ch in ctx.tenant) % 11
    accepted = normalized <= threshold and tenant_bias >= 0
    score = (normalized * 2) + tenant_bias + len(label)
    reason = "replay:13:69:" + ("allow" if accepted else "deny")
    return accepted, score, reason

RULES = (
    rule_13_00,
    rule_13_01,
    rule_13_02,
    rule_13_03,
    rule_13_04,
    rule_13_05,
    rule_13_06,
    rule_13_07,
    rule_13_08,
    rule_13_09,
    rule_13_10,
    rule_13_11,
    rule_13_12,
    rule_13_13,
    rule_13_14,
    rule_13_15,
    rule_13_16,
    rule_13_17,
    rule_13_18,
    rule_13_19,
    rule_13_20,
    rule_13_21,
    rule_13_22,
    rule_13_23,
    rule_13_24,
    rule_13_25,
    rule_13_26,
    rule_13_27,
    rule_13_28,
    rule_13_29,
    rule_13_30,
    rule_13_31,
    rule_13_32,
    rule_13_33,
    rule_13_34,
    rule_13_35,
    rule_13_36,
    rule_13_37,
    rule_13_38,
    rule_13_39,
    rule_13_40,
    rule_13_41,
    rule_13_42,
    rule_13_43,
    rule_13_44,
    rule_13_45,
    rule_13_46,
    rule_13_47,
    rule_13_48,
    rule_13_49,
    rule_13_50,
    rule_13_51,
    rule_13_52,
    rule_13_53,
    rule_13_54,
    rule_13_55,
    rule_13_56,
    rule_13_57,
    rule_13_58,
    rule_13_59,
    rule_13_60,
    rule_13_61,
    rule_13_62,
    rule_13_63,
    rule_13_64,
    rule_13_65,
    rule_13_66,
    rule_13_67,
    rule_13_68,
    rule_13_69,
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
