#!/usr/bin/env python3
"""
DaVinci Resolve Helper Script for donkeysliveatthehalloct2026_06_Autumn_Leaves.
Run inside DaVinci Resolve (Workspace -> Scripts) or via external scripting after prepare_nle_paths.py.
"""
from pathlib import Path


def main():
    try:
        import DaVinciResolveScript as dvr
    except ImportError:
        print("DaVinciResolveScript not found. Open DaVinci Resolve -> Import Timeline -> donkeysliveatthehalloct2026_06_Autumn_Leaves_Resolve_Premiere_LOCAL.xml")
        return
    resolve = dvr.scriptapp("Resolve")
    pm = resolve.GetProjectManager()
    proj = pm.GetCurrentProject() or pm.CreateProject("donkeysliveatthehalloct2026_06_Autumn_Leaves_autoTube")
    mp = proj.GetMediaPool()
    here = Path(__file__).resolve().parent
    xml_local = here / "donkeysliveatthehalloct2026_06_Autumn_Leaves_Resolve_Premiere_LOCAL.xml"
    otio_local = here / "donkeysliveatthehalloct2026_06_Autumn_Leaves_Timeline_LOCAL.otio"
    target = xml_local if xml_local.exists() else otio_local
    if target.exists():
        tl = mp.ImportTimelineFromFile(str(target))
        print("Imported timeline:", tl.GetName() if tl else target.name)
    else:
        print("Run prepare_nle_paths.py first to generate *_LOCAL files.")


if __name__ == "__main__":
    main()
