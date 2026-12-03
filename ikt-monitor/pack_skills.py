"""Packt jeden Skill-Ordner unter skills/ als ZIP nach dist/ (Upload in Copilot Agent Builder).

Aufruf:  python pack_skills.py
Struktur im ZIP:  <skill-name>/SKILL.md, <skill-name>/references/*.txt
"""
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"


def main() -> None:
    DIST.mkdir(exist_ok=True)
    for skill_dir in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        if not (skill_dir / "SKILL.md").is_file():
            print(f"übersprungen (keine SKILL.md): {skill_dir.name}")
            continue
        target = DIST / f"{skill_dir.name}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(skill_dir.rglob("*")):
                if f.is_file():
                    zf.write(f, f.relative_to(SKILLS).as_posix())
        print(f"erstellt: {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
