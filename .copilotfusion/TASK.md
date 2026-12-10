# TASK: Restore Coordinated Historical Decisions

A transported model-mesh deployment produces divergent historical decisions after a policy update and topology reorder. Live routing must use current health and capability signals, while replay must use the persisted policy, canonical topology identity, and original coordination epoch. The cache currently conflates contexts, critique evidence can be attached to the wrong candidate, and the final coordinator may accept a quorum produced under a different licensing boundary.

Fix the architecture without disabling cache, critique, policy enforcement, or provenance checks. Preserve public operations and add regression tests.
