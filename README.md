# Engineering Standards

One place for the engineering rules that projects share, written for people and AI agents.

## Why it exists

Each project had its own rules, docs and changelog style. Copies drifted apart and contradicted each other.

Here there is one copy. A project chooses what it needs and stays on that version until it decides to update.

## How it works

```text
this repository  -->  sync tool  -->  your-project/ai/standards/
   (the rules)        (copies)          (read-only copy)
```

- **Profile:** the rules for one kind of code, such as Flutter or a Minecraft mod.
- **Layers:** generic, architecture, language and framework. A profile lists the ones it needs.
- **Rule ID:** every rule has a name, such as `ENG-001`, so you can point to it.

## Choose a profile

| Your code | Profile |
| --- | --- |
| Flutter app | `profiles/flutter.md` |
| React app | `profiles/typescript-react.md` |
| Content website | `profiles/typescript-content.md` |
| TypeScript backend | `profiles/typescript-backend.md` |
| ASP.NET Core | `profiles/dotnet-aspnetcore.md` |
| C++ / native | `profiles/cpp-native.md` |
| Minecraft NeoForge mod | `profiles/java-neoforge.md` |

## Use it in a project

You need Git and Python 3.11 or newer.

**1.** In this folder, get the version to use:

```powershell
git rev-parse HEAD
```

**2.** In your project, create `.engineering-standards.json`:

```json
{
  "repository": "https://github.com/Soneka96/engineering-standards.git",
  "ref": "PASTE_THE_40_CHARACTER_VERSION",
  "modules": ["profiles/java-neoforge.md"]
}
```

**3.** Copy the rules into the project:

```powershell
python tooling/sync.py --repo ../my-project --source .
```

**4.** In your project's `AGENTS.md`, link to the files in `ai/standards/`.

**5.** Check that nobody edited the copy:

```powershell
python tooling/sync.py --repo ../my-project --check
```

The [adoption guide](docs/adoption.md) covers existing projects, CI and updates.

## Find things

| You want to | Read |
| --- | --- |
| See all profiles | [Profiles](profiles/README.md) |
| Write docs or a changelog | [Documentation](generic/documentation.md) |
| Name a branch or PR | [Git](generic/git.md) |
| Review a change | [Review](generic/review.md) |
| Shape an AI agent's messages | [Answers](generic/answers.md) |
| Make an exception to a rule | [Governance](GOVERNANCE.md) |
| Change or add a rule | [Writing rules](generic/writing-rules.md) |
| Know why a rule exists | [Decisions](docs/decisions/README.md) |
| Work on this repository | [Development](docs/development.md) |
| See what is missing | [Roadmap](docs/roadmap.md) |

## Python commit hook

The hook formats the staged Python files with `ruff`, then runs `ruff check` and `mypy`.

1. Pin a Python profile in the project's manifest.
2. Run `python tooling/hooks/install.py --repo PATH` from a clone of this repository. Each developer runs it once.
3. In CI, run `install.py --repo . --check`.

## Licence

MIT, see [LICENSE](LICENSE). The rules contain no customer data, secrets or private project details.
