# nautilus-copy-location

Adds **Copy location** to Nautilus' right-click menu.

## What it does

Right-click a file or folder and choose **Copy location** to put its full path on the clipboard. With several items selected, you get one path per line.

## What's in here

| File | Purpose |
|---|---|
| `copy_location.py` | The Nautilus extension (uses `nautilus-python` and `wl-copy`) |

## Setup

```sh
sudo pacman -S nautilus-python wl-clipboard
mkdir -p ~/.local/share/nautilus-python/extensions
cp copy_location.py ~/.local/share/nautilus-python/extensions/
nautilus -q   # restart Nautilus
```

The script pins `gi.require_version("Nautilus", "4.1")`, which is what Nautilus 51.2 loads. Asking for `"4.0"` there fails with `Namespace Nautilus is already loaded with version 4.1`; on an older Nautilus you may need `"4.0"` (untested).

Wayland only (it uses `wl-copy`).
