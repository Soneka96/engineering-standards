# Dart and Flutter profile

- Preserve project-approved state management (such as Redux and GetIt); do not introduce a second state architecture in one feature without approval.
- Feature-owned domain entities, repositories/use cases, presentation state and views follow the shared dependency direction. Create layers only where they own actual behavior.
- Redux-based projects: middleware or an application coordinator owns effects; reducers stay pure; selectors and ViewModels derive presentation state. Project rules determine action, file and type naming.
- Compose dependency registration at the application root or feature-owned registration point. Do not resolve global service locators deep inside business methods.
- Use typed navigation contracts and localization; theme values should own presentation styling rather than duplicate magic colors.
- Test pure domain logic, asynchronous state transitions and user-facing widget behavior. Avoid tests tied exclusively to internal implementation.
- Project-level Flutter architecture owns exact directory layout, supported platforms, persistence, framework libraries and UI design contracts.
