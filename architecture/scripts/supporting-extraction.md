# Supporting extraction prototype

Run from repository root: `python3 architecture/scripts/extract-supporting.py --out architecture/evidence/generated-supporting`.

Reads immutable Git objects; never executes analysed scripts. First-pass regex candidates only. Multiline imports, inline comments, strings, shell expansions, macro conditions, configuration consumers and ROOT object contents require further verification. No dependency resolution or lifecycle inference is implemented. No claim of complete relationship recall. Prototype not executed or syntax tested in this session. Generated output must be reviewed before publication.
