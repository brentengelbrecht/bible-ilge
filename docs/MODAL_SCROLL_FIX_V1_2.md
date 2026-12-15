# Modal scroll fix v1.2

## Problem addressed
The previous reader version attempted to lock the page by setting inline overflow and fixed positioning, but did not robustly stop touch/wheel scroll chaining from the dialog backdrop and dialog chrome. This could allow the underlying page to move, particularly on touch devices or when a scrollable pane reached its boundary.

## Changes
- Added `modal-open` classes to both the root element and body, with `!important` overflow rules.
- Preserved and restored body positioning, offsets, width, and overflow when dialogs open/close.
- Made each dialog content area an explicit flex child with `min-height: 0` and independent vertical scrolling.
- Added non-passive touch and wheel guards to prevent gestures on the backdrop/header/footer, or beyond the scroll limits of dialog content, from scrolling the page.
- Kept the morphology and lexicon content panes independently scrollable.

## Manual verification still required
Test on desktop and a touch device: open each dialog while the page is scrolled, attempt to scroll the dimmed page, scroll the dialog content, reach both ends of the dialog content, close the dialog, and confirm the page returns to its original scroll position.
