"""Copy the published portfolio export after rejecting error pages/partial files."""
import pathlib
import sys

source = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
if not source.startswith("# u.software\n") or "\n## Projects\n" not in source:
    raise SystemExit("Refusing to replace the profile: invalid portfolio export")
if len(source) < 1000 or len(source) > 200000 or "\n### " not in source:
    raise SystemExit("Refusing to replace the profile: incomplete/unexpected export")
if "https://u.software/llms.txt" not in source:
    raise SystemExit("Refusing to replace the profile: missing official overview link")
pathlib.Path("profile/README.md").write_text(source, encoding="utf-8")
print("Updated profile/README.md from the published portfolio export")
