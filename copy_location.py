import subprocess

import gi

gi.require_version("Nautilus", "4.1")
from gi.repository import GObject, Nautilus


class CopyLocationExtension(GObject.GObject, Nautilus.MenuProvider):
    """Clic derecho en archivos o carpetas -> Copiar ubicación."""

    def _copy(self, _menu, files):
        paths = []
        for f in files:
            loc = f.get_location()
            path = loc.get_path() if loc else None
            if path:
                paths.append(path)
        if not paths:
            return
        # wl-copy se queda en segundo plano manteniendo el portapapeles.
        proc = subprocess.Popen(["wl-copy"], stdin=subprocess.PIPE)
        proc.stdin.write("\n".join(paths).encode("utf-8"))
        proc.stdin.close()

    def get_file_items(self, files):
        if not files:
            return []
        label = "Copiar ubicación" if len(files) == 1 else "Copiar ubicaciones"
        item = Nautilus.MenuItem(
            name="CopyLocationExtension::copy_location",
            label=label,
        )
        item.connect("activate", self._copy, files)
        return [item]
