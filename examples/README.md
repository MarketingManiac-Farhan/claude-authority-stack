# Examples

Everything here is fictional: Harbourline Plumbing Co. and Fernwood Tea Co. do not exist, and their addresses, phone numbers and domains (`.example`) are made up.

| File | What it is |
|---|---|
| `example_config.json` | Local stack config for a Halifax plumber |
| `Harbourline_AuthorityStack.xlsx` | The 17-sheet tracker built from it (`country: CA`, so Canadian citations are added) |
| `example_global_config.json` | Global stack detection profile for an online tea shop |
| `example_directory.json` | A small researched directory, including one rejected candidate |
| `Fernwood_GlobalAuthorityStack.xlsx` | The tracker built from those two files |

Rebuild them from the repo root:
```bash
python3 skills/local-authority-stack/scripts/build_tracker.py --config examples/example_config.json --out examples/Harbourline_AuthorityStack.xlsx
python3 skills/global-authority-stack/scripts/build_tracker.py --config examples/example_global_config.json --directory examples/example_directory.json --out examples/Fernwood_GlobalAuthorityStack.xlsx
```
