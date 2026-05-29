# Issue Analysis Knowledge Base

This file stores reusable domain knowledge for issue analysis runs.

## ID Network: Prune and HHID baseline

### Confirmed facts

- Prune configuration for identity mapping is stored in DB table `graph_meta.identity_mapping_config`.
- Two key prune thresholds:
  - `id_alias_max_partner_linkages`
  - `partner_linkage_max_id_alias`
- In code, mapping prune is applied in `MappingPruner.pruneBoth` and used by `ExtendGraph` when loading mapping edges.
- There is another prune path in graph reconstruction (`gog_prune_rules`) that is separate from mapping prune thresholds above.

### Primary hypothesis for similar incidents

When a ticket mentions missing HHID (for example in V4 logs) and context includes cc_mac / bgid / pruning:

1. First suspect mapping prune thresholds and effective mapping edge drops.
2. Verify whether affected IDs were pruned due to high linkage cardinality.
3. Distinguish mapping prune impact from other pipeline issues (AIC/AM priority, ADS logging path, reporting joins).

### Code anchors (for manual validation)

- id-network/metaserver/migrations/20250127235809_create_identity_mapping_config_table.sql
- id-network/metaserver/model/identity_mapping.go
- id-network/graph-processor/src/main/scala/tv/freewheel/identity/processors/MappingPruner.scala
- id-network/graph-processor/src/main/scala/tv/freewheel/identity/processors/ExtendGraph.scala
- id-network/graph-processor/src/main/scala/tv/freewheel/identity/processors/GenericGraphConstructor.scala
- id-network/common/src/main/scala/tv/freewheel/identity/common/GraphMetaServiceUtils/GeneralResponse.scala

### How to use this knowledge

- Use these facts as baseline, not final conclusion.
- Re-rank hypotheses by Jira recency-weighted comments and code evidence.
- If current evidence contradicts baseline, prioritize evidence and document why.
