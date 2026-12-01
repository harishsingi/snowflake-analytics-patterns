# Warehouse operating notes

- Size the warehouse to the load and enable auto-suspend / auto-resume: an idle warehouse still costs credits.
- Cluster on the columns dashboards actually filter on (here: order date); recluster only when query pruning degrades.
- Keep transformations layered: staging renames and casts only, the merge owns upserts, marts own business logic.
- Grant least privilege per layer: loaders write raw, transformers read raw and write curated, readers read marts only.
- Watch credit use per warehouse and per query; a sudden jump usually means a missing filter, not a bigger warehouse.
