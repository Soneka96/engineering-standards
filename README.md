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
- **Base:** rules for every project (docs, Git, testing). Each profile brings it.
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
| Write docs or a changelog | [Documentation](workflows/documentation.md) |
| Name a branch or PR | [Git](workflows/git.md) |
| Make an exception to a rule | [Governance](GOVERNANCE.md) |
| Change or add a rule | [Writing rules](workflows/writing-rules.md) |
| Know why a rule exists | [Decisions](docs/decisions/README.md) |
| Work on this repository | [Development](docs/development.md) |
| See what is missing | [Roadmap](docs/roadmap.md) |

## Licence

MIT, see [LICENSE](LICENSE). The rules contain no customer data, secrets or private project details.
