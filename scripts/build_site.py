"""
Build script for Oğuz Taşdemir Website Portfolyo.
Assembles static frontend code (frontend/) and structured media/content (content/)
into dist/ for GitHub Pages and local serving.
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = ROOT / "frontend"
CONTENT_DIR = ROOT / "data"
DIST_DIR = ROOT / "dist"


def build() -> None:
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)

    # 1. Copy frontend code (HTML, CSS, JS)
    shutil.copytree(FRONTEND_DIR, DIST_DIR)

    assets_out = DIST_DIR / "assets"
    assets_out.mkdir(parents=True, exist_ok=True)

    # 2. Copy profile assets
    profile_dir = CONTENT_DIR / "profile"
    if profile_dir.exists():
        for item in profile_dir.iterdir():
            if item.is_file() and item.suffix.lower() != ".md":
                shutil.copy2(item, assets_out / item.name)

    # 3. Copy certificate assets
    certs_src = CONTENT_DIR / "certificates"
    certs_dst = assets_out / "certificates"
    if certs_src.exists():
        certs_dst.mkdir(parents=True, exist_ok=True)
        for item in certs_src.iterdir():
            if item.is_file() and item.suffix.lower() != ".md":
                shutil.copy2(item, certs_dst / item.name)

    # 4. Copy per-project assets (content/projects/<slug>/assets/* -> dist/assets/projects/<slug>/*)
    projects_src = CONTENT_DIR / "projects"
    projects_dst = assets_out / "projects"
    project_count = 0
    if projects_src.exists():
        projects_dst.mkdir(parents=True, exist_ok=True)
        for proj_dir in sorted(projects_src.iterdir()):
            if not proj_dir.is_dir():
                continue
            src_assets = proj_dir / "assets"
            if src_assets.exists():
                shutil.copytree(src_assets, projects_dst / proj_dir.name, dirs_exist_ok=True)
                project_count += 1

    print(f"[build_site] Built dist/ successfully ({project_count} project asset folders).")


if __name__ == "__main__":
    build()
