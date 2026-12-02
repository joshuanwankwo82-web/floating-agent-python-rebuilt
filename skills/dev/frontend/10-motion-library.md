# Motion component library — skills/dev/frontend/motion/

143 drop-in ANIMATED React components (React, motion/react, TSX,
tailwind via cn()). NOT pre-loaded: when the build needs one of
these patterns, READ its .tsx with read_file and ADAPT it -- never
rebuild the motion from scratch or invent these from memory. Every
component respects useReducedMotion; keep that when adapting.

DEPENDENCIES TO PROVIDE: components import helpers from @/lib/*
which are NOT in this folder -- when adapting, provide or stub
exactly what the file imports: cn (@/lib/utils), EASE_OUT and
SPRING_PRESS (@/lib/ease), useMessages (@/lib/i18n), useSound and
@/lib/sounds/*, useHoverCapable, useDismiss, PresenceGate, TextMorph
(@/components/motion/text-morph).

## Single-file components (126) -- read motion/<name>.tsx

action-swap, action-swap-blur, action-swap-cascade, action-swap-roll, adaptive-stepper, add-to-cart
alert, animated-badge, animated-number, arc-picker, aspect-ratio, avatar-group
before-after-slider, bloom-menu, bookmark-button, bookshelf, bottom-sheet, bounce-sidebar
bouncy-accordion, breadcrumb, card, card-dealer, card-folder, center-morph-modal
checkbox, chromatic-text-reveal, click-burst, collapsible, color-picker, color-selector
command-palette, confetti, context-menu, copy-button, cylinder-carousel, delete-button
digit-swap, dock, download-button, drawer, dynamic-island, expandable-action-bar
expandable-control, expandable-tabs, expanding-arrow-button, feedback-widget, file-tree, file-upload
follow-button, hold-action-button, infinite-masonry, input, knockout-bracket, knockout-wheel
like-button, liquid, loader, lock-toggle, magnetic, marquee
message-status, mines, morphing-lightbox, morphing-modal, morphing-search, morphing-search-chips
morphing-tabs, mute-toggle, notification-bell, notification-stack, number-ticker, otp-input
overflow-actions, pagination, parallax, plinko, poll-vote, popover
popover-morph, prediction-market, prediction-market-card, preview-rail, project-folder, pull-to-refresh
qr-code, radio, range-slider, range-slider-bubble, range-slider-fluid, range-slider-inline
range-slider-ruler, range-slider-wave, reaction-picker, refresh-button, scroll-progress, scroll-reveal
scroll-to, select, select-morph, send-button, shader-background, share-button
shared-layout-bg, signup-form, slide-action-button, slide-game, smooth-scroll, sortable-list
sortable-stack, star-rating, status-icon, swipeable-list, switch, tabs
text-cascade, text-morph, text-reveal, text-scramble, text-shimmer, theme-toggle
tilt-card, timeline, tooltip-surface, upvote-button, wave-reveal, wheel-picker

## Multi-part components (17) -- barrel + parts folder

- animated-sidebar: barrel motion/animated-sidebar.tsx + parts: context.ts, menu-button.tsx, menu-sub-button.tsx, mobile-sidebar.tsx, motion.ts, use-is-mobile.ts
- animated-toast-stack: barrel motion/animated-toast-stack.tsx + parts: toast-body.tsx, types.ts, use-animated-toast-stack.ts, use-content-size.ts
- attachment-upload: barrel motion/attachment-upload.tsx + parts: attachment-row.tsx, image-preview-dialog.tsx, image-thumbnail.tsx, messages.ts, row-action.tsx, types.ts, use-controllable-list.ts, utils.ts
- availability-scheduler: parts: copy-menu.tsx, day-row.tsx, icon-button.tsx, index.tsx, messages.ts, time-select.tsx, types.ts
- button: parts: base.tsx, index.tsx, magnetic.tsx, metallic.tsx, stateful.tsx
- casino: parts: game-parts.tsx
- combobox: barrel motion/combobox.tsx + parts: content.tsx, context.tsx, list.tsx, listbox-panel.tsx, messages.ts, trigger.tsx, use-active-option.ts, use-filtered-options.ts
- crash: barrel motion/crash.tsx + parts: crash-balloon.tsx, crash-parts.tsx, crash-tower.tsx, messages.ts, use-crash-game.ts
- date-range-picker: barrel motion/date-range-picker.tsx + parts: calendar-choices.tsx, calendar-presence.tsx, calendar.tsx, clear.tsx, content.tsx, context.ts, date-utils.ts, dropdown.tsx, footer.tsx, formats.ts, grid.tsx, header.tsx, messages.ts, preset.tsx, presets.tsx, root.tsx, selection.tsx, summary.tsx, trigger.tsx, types.ts, use-date-range-picker.ts
- dropdown-menu: barrel motion/dropdown-menu.tsx + parts: context.ts, item-base.tsx, menu-panel.tsx, placement.ts
- menu: parts: menu-item-highlight.tsx, use-menu-navigation.ts
- multi-select: parts: content.tsx, context.tsx, index.tsx, list.tsx, messages.ts, trigger.tsx
- not-found: parts: glitch.tsx, index.tsx, magnetic.tsx, shared.tsx, spotlight.tsx, stacked.tsx, terminal.tsx
- swap: barrel motion/swap.tsx + parts: constants.ts, controls.tsx, data.ts, field.tsx, messages.ts, quote-row.tsx, token-badges.tsx, token-picker.tsx, types.ts, utils.ts
- table: parts: editable-cell.tsx, index.tsx, messages.ts, row-handle.tsx, skeleton-rows.tsx, table-header.tsx, table-menu.tsx, types.ts, use-column-reorder.ts, use-column-resize.ts, use-column-sort.ts, use-row-selection.ts, utils.ts
- tooltip: barrel motion/tooltip.tsx + parts: grace.ts, positioner.tsx, use-position.ts
- wallet-card: parts: account-avatar.tsx, account-switcher.tsx, actions.tsx, balance-delta.tsx, constants.ts, copy-button.tsx, index.tsx, messages.ts, search-bar.tsx, types.ts, utils.ts

