# Flutter localization

ARB catalogs and platform strings.

<!-- standards-requires: frameworks/flutter/app.md -->

**FLUTTER-026 — ARB localization for all visible application text (MUST).**
- Every opted-in Flutter app uses centralized authored ARB catalogs and generated Flutter localization APIs for all user-visible text: headers, labels, buttons, visible errors, empty/loading states and accessibility announcements.
- Internal tools, prototypes and single-language production apps are not exempt; a single-language app can have one ARB locale.
- Keep static copy in widget/localization, not Redux ViewModels.
- Supply interpolated values with typed placeholders.
- Do not put user-visible strings in Redux actions or domain classes to localize them; map typed failures/state to localized text at the UI boundary.
- Test meaningful localized UI contracts without mechanically asserting every string in every locale.

```json
{"saveUser": "Save user", "@saveUser": {"description": "Label for saving a user"}}
```
```dart
Text(AppLocalizations.of(context)!.saveUser)
```

**FLUTTER-027 — Mandatory ARB locale parity (MUST).**
- Every supported locale has the same complete set of authored ARB keys, with compatible ICU placeholder names, types and interpolation contracts.
- The canonical template locale defines the contract.
- Adding, modifying or removing a key updates every supported locale in the same change.
- A deterministic CI/test check fails on missing or mismatched keys and placeholders.
- A single-locale app still uses ARB (FLUTTER-026); parity checks apply when more locales are enabled.
- Platform-native localization resources (such as permissions/notifications) stay consistent with each platform's localization mechanisms and supported locales.

```text
lib/l10n/app_en.arb  → saveUser, confirmDelete
lib/l10n/app_pt.arb  → saveUser, confirmDelete
CI parity check     → fail if a key or placeholder is missing/mismatched
```

**FLUTTER-028 — Semantic camelCase ARB keys (MUST).**
- Name ARB message keys with descriptive semantic `lowerCamelCase` identifiers that convey meaning and context, e.g. `forgotPasswordTitle`, `invalidEmailError`, `confirmDeleteDialogTitle`.
- Do not use category prefixes, PascalCase segments or arbitrary numbered suffixes (`msg_...`, `err_..._1`).
- Avoid duplicate keys for identical shared text just to encode feature ownership; qualify ambiguous keys contextually.
- Keep `@<key>` metadata, descriptions and placeholder specifications consistent across locales and compatible with Flutter's generator.
- This specializes FLUTTER-026.

```json
{
  "invalidEmailError": "Enter a valid email address.",
  "@invalidEmailError": {"description": "Email validation error"}
}
```

**FLUTTER-029 — Complete localized ICU messages (MUST).**
- Author complete user-visible utterances in semantic-camelCase ARB messages: sentence structure, punctuation, plural/select branches and dynamic placeholders.
- Widgets pass typed values to generated localization methods; they do not concatenate translated words, add question marks or build sentences by string interpolation.
- Keep ICU placeholder metadata and message grammar valid for every supported locale under the ARB parity check.
- Use separate complete keys when a sentence's linguistic context differs.
- Ordinary nonlinguistic visual layout stays widget-owned.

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

**FLUTTER-030 — Platform-native strings with synchronized locale coverage (MUST).**
- Flutter-rendered text uses generated ARB localization.
- Android/iOS OS-facing permission, notification, entitlement and similar native strings use the platform's localization files (`strings.xml`, `InfoPlist.strings`, `Localizable.strings` as applicable).
- For each shipped platform's locale set, maintain native localizations wherever the platform presents those strings.
- Verify native key updates across supported locales alongside ARB changes where applicable.
- Do not replace OS-required native resources with ARB-only strings.
- Keep technical identifiers out of translated text.

```text
Flutter → lib/l10n/app_en.arb, app_pt.arb, ...
Android → res/values*/strings.xml
iOS → *.lproj/InfoPlist.strings or Localizable.strings
```
