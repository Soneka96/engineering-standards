# Flutter — presentation

[Profile index](../flutter.md)

**FLUTTER-018 — Screens and widgets, without mandatory sections (MUST).** A `Screen` is a coherent top-level presentation destination or screen-sized content owner; a `Widget` is a focused part of a screen, whether it is small, substantial, reusable, or independently Redux-connected. Do not prescribe a separate `Section` class/category or `sections/` directory. When a screen needs substantial composition, use descriptive widgets and meaningful nested widget folders. A screen can use widgets directly and can itself own its `StoreConnector` and ViewModel when appropriate; independently Redux-connected child widgets still own their own ViewModels as previously approved.

**FLUTTER-023 — Stable widget keys for interaction (MUST).** Give every authored interactive UI element a stable, meaningful `Key`: actions such as buttons, inputs, toggles, selectable list items, and interactive controls. Use predictable kebab-case `ValueKey` / `Key` identifiers (with stable item identity where repeated). Also key non-interactive containers when tests need to target their specific appearance or geometry. Do not assign arbitrary index-based keys for reordered lists or require keys on purely decorative UI. Keys support tests and identity, but do not replace Flutter semantics and accessible labels.

```dart
ElevatedButton(
  key: const Key('save-user'),
  onPressed: save,
  child: const Text('Save'),
)
```

**FLUTTER-061 — Theme-first styling with justified local styles (MUST).** Use Flutter `ThemeData` and `TextTheme` as the primary design-system source for typography, color and component treatment; use `ThemeExtension` or centrally owned tokens where needed for app-specific semantics. Local `TextStyle` or color overrides are allowed for genuine exceptional presentation requirements, rather than banned in favor of a separate `TextStyles.*` library. Reuse existing theme values and `copyWith()` for small adjustments, and avoid repeated arbitrary hardcoded styles across screens. This applies to every opted-in Flutter app, not only Material-oriented management UIs.

```dart
Text(
  'Profile',
  style: Theme.of(context).textTheme.titleLarge,
);
```

**FLUTTER-064 — Extract widgets by cohesive responsibility (MUST).** Keep the approved `Screen` and `Widget` categories, **without** an obligatory Section category. Extract a named Widget when it owns substantial presentation composition, its own state/interaction (such as a form's draft/validation), an independent Redux connection or a genuinely reusable contract. Do not generate trivial wrappers for each label, padding element or visual row. Keep related controllers, validation, focus and widget-local draft state together unless a child has an independent interaction responsibility. Parent widgets pass only needed typed values/callbacks—not another widget's full ViewModel.

```text
ProfileScreen
  ├─ ProfileFormWidget (draft/validation ownership)
  ├─ AvatarWidget (reusable)
  └─ title Text (inline; no pointless wrapper)
```

**FLUTTER-067 — Static UI copy stays outside ViewModels (MUST).** Redux-connected ViewModels expose only application-state projections and action callbacks needed by their owning widget. Fixed titles, headings, action labels, icons' accessible labels and other authored static UI copy are obtained from the approved Flutter localization catalog in the widget, not stored as arbitrary ViewModel fields. State-derived display values and formatted domain values may still be exposed through selectors/ViewModels; presentation formatting that depends on local `BuildContext` or locale remains at the correct presentation boundary. Do not hardcode a static English label merely because it is not in the ViewModel.

```dart
Text(AppLocalizations.of(context)!.profileTitle);
// ProfileViewModel exposes state-derived name and onSave, not profileTitle.
```

**FLUTTER-086 — Native components first (MUST).** Prefer Flutter components and theme configuration. Extract custom widgets for genuine reusable behavior or visual contracts, not blanket wrappers.

**FLUTTER-087 — Responsive implementation by default (MUST).** Share screen behavior and adapt layout to constraints; separate platform layouts only when materially different requirements justify it.
