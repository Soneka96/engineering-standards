# Development

How to check a change to this repository. You need Git and Python 3.11 or newer.

```powershell
python -m unittest discover -s tooling/tests
```

```powershell
python tooling/check_docs.py --repo .
```

| Folder | Holds |
| --- | --- |
| `generic/`, `architectures/`, `languages/`, `frameworks/`, `domains/` | Shared rules, one folder for each layer |
| `profiles/` | The list of layers for one kind of code |
| `tooling/` | The sync tool, the changelog check and their tests |
| `templates/` | Starting files for a manifest and a decision record |
| `docs/` | Guides, decisions and the roadmap |

CI runs the tests on every pull request.
