//! `raku-core` - GTK-free logic of the Raku built-in apps.
//!
//! Phase GM2 of `docs/design/raku.md`: the portable core behind the
//! home-grid apps. Every module is deterministic (callers inject time, paths
//! and command output) so it is unit-tested on any host; the GTK view layer in
//! `apps/glaze-shell/src/mobile_apps.rs` only binds it to widgets.
//!
//! - [`apps`]     - built-in app catalogue, icon plates (design tokens), launchers.
//! - [`nav`]      - app stack / switcher / back state machine and gestures.
//! - [`calc`]     - calculator keypad state machine.
//! - [`clock`]    - stopwatch, timer, alarms, world clocks, civil time.
//! - [`notes`]    - persisted notes store.
//! - [`files`]    - directory listing, places, human sizes.
//! - [`weather`]  - offline-safe weather cache (no network, no invented data).
//! - [`phone`]    - dialer, vCard contacts, modem probe, call log.
//! - [`messages`] - conversations store and ModemManager SMS parsing.
//! - [`settings`] - persisted mobile settings and read-only system info.
//! - [`store`]    - atomic JSON persistence helpers.

pub mod apps;
pub mod calc;
pub mod clock;
// Not yet implemented:
// pub mod files;
// pub mod messages;
pub mod nav;
// pub mod notes;
// pub mod phone;
// pub mod settings;
pub mod store;
// pub mod weather;
