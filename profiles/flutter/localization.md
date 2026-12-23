# Flutter — localization

[Profile index](../flutter.md)

**FLUTTER-069 — ARB localization for all visible application text (MUST).** Every opted-in Flutter app uses centralized authored ARB catalogs and generated Flutter localization APIs for **all user-visible application text**, including headers, labels, buttons, visible error strings, empty/loading states, and accessibility announcements. Do not exempt internal tools, prototypes or single-language production experiences from this catalog requirement; a single-language app can still have one ARB locale. Keep static copy in widget/localization rather than Redux ViewModels, and supply interpolated values with typed placeholders. Do not put user-visible strings in Redux actions or domain classes merely to localize them; map typed failures/state to localized presentation text at the UI boundary. Test localized meaningful UI contracts without mechanically asserting every string in every locale.

```json
{"saveUser": "Save user", "@saveUser": {"description": "Label for saving a user"}}
```
```dart
Text(AppLocalizations.of(context)!.saveUser)
```

**FLUTTER-070 — Mandatory ARB locale parity (MUST).** Every supported application locale must have the same complete set of authored ARB translation keys and compatible ICU placeholder names, types and interpolation contracts. The canonical template locale defines the contract; adding, modifying or removing a key must update every supported locale in the same complete change. Verify parity through a deterministic CI/test check, failing verification for missing/mismatched keys and placeholders. A single-locale application still uses ARB per Decision 067, with parity checks applying when more locales are enabled. Platform-native localization resources (such as permissions/notifications) must remain consistent with each platform's actual localization mechanisms and supported locale set.

```text
lib/l10n/app_en.arb  → saveUser, confirmDelete
lib/l10n/app_pt.arb  → saveUser, confirmDelete
CI parity check     → fail if a key or placeholder is missing/mismatched
```

**FLUTTER-071 — Semantic camelCase ARB keys (MUST).** Name authored Flutter ARB message keys with descriptive semantic `lowerCamelCase` identifiers that communicate user-facing meaning and context, for example `forgotPasswordTitle`, `invalidEmailError`, `confirmDeleteDialogTitle`. Do not impose another codebase's local category prefixes, PascalCase segments or arbitrary numbered suffixes (`msg_...`, `err_..._1`). Avoid duplicate keys for identical shared text merely to encode feature ownership; qualify ambiguous keys contextually. Keep `@<key>` ARB metadata, descriptions and placeholder specifications consistent across locales and compatible with Flutter's generator. This specializes the already-approved centralized ARB contract.

```json
{
  "invalidEmailError": "Enter a valid email address.",
  "@invalidEmailError": {"description": "Email validation error"}
}
```

**FLUTTER-079 — Complete localized ICU messages (MUST).** Author complete user-visible utterances—including sentence structure, punctuation, plural/select branches and dynamic placeholders—in semantic-camelCase ARB messages. Widgets pass properly typed values to generated localization methods; they do not concatenate independently translated words, add question marks or build grammatical sentences using string interpolation. Keep ICU placeholder metadata and message grammar valid for every supported locale under the mandatory ARB parity check. Use separate complete keys when a sentence's linguistic context differs; ordinary nonlinguistic visual layout remains widget-owned.

```json
{
  "deleteUserConfirmation": "Delete {name}?",
  "@deleteUserConfirmation": {
    "description": "Confirms deletion of the named user.",
    "placeholders": {"name": {"type": "String"}}
  }
}
```
```dart
Text(AppLocalizations.of(context)!.deleteUserConfirmation(user.name))
```

**FLUTTER-081 — Platform-native strings with synchronized locale coverage (MUST).** Flutter-rendered text continues to use generated ARB localization, while Android/iOS OS-facing permission, notification, entitlement and similar native-resource strings use the platform's supported localization files (`strings.xml`, `InfoPlist.strings`, `Localizable.strings` as applicable). For the locale set supported by each shipped platform, maintain corresponding native localizations whenever that platform presents those strings, and verify updates to existing/native keys across supported locales alongside ARB changes where applicable. Do not attempt to replace OS-required native resources with ARB-only strings. Keep technical identifiers out of translated display text.

```text
Flutter → lib/l10n/app_en.arb, app_pt.arb, ...
Android → res/values*/strings.xml
iOS → *.lproj/InfoPlist.strings or Localizable.strings
```


