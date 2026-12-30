# Provenance ledger (M0.6 shell preview)

This application branch was created as a fresh orphan branch with an
empty root tree (no parent commit). Every file on it was authored
newly for Lythora under the clean-room rule (approved Authorization
Boundary Addendum, section G; M0.4 Clean-Room Implementation
Governance).

## Controls used in this milestone

1. **No inherited source inspected or copied.** The inherited Glint
   tree, the inherited local `main`, and the documentation `review`
   branch were not opened for implementation content. M0.4
   architecture and platform documents were used as specification
   inputs only.
2. **Blob-disjointness.** The root tree is empty; the scaffold commit
   introduces only files written in this milestone. A post-commit
   check compares the new tree's blob hashes against the inherited
   blob set recorded in the M0.3 audit (224 identical pairs); the
   scaffold must have zero overlap.
3. **Identity sweep.** The tree is searched for `glint`, `lumen`,
   `app.glint`, and inherited storage keys; the only permitted hits
   are this ledger and governance references to the historical
   project.
4. **Dependency ledger.** See `docs/DEPENDENCIES.md`. Direct
   dependencies are permissive only; lockfiles are committed.
5. **Icons are original.** `scripts/generate-icons.py` draws the
   Lythora mark with Pillow; no Glint asset was used.

## Historical record (not misrepresented)

The M0.2/M0.3 audits did inspect inherited Glint source for
provenance and replacement planning. That history is documented on
the `review` branch and is not undone by this boundary. This ledger
governs prospective implementation work only. Legal clean-room
completion is not claimed; it requires the later provenance
verification gates (M0.4 governance report, section 5).
