#!/usr/bin/env python3

from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "write-360-review-cn"
ARCHIVE = ROOT / "dist" / "write-360-review-cn-v0.1.1.zip"


def require_file(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"missing file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


readme = require_file(ROOT / "README.md")
skill = require_file(SKILL_DIR / "SKILL.md")
quality_bar = require_file(SKILL_DIR / "references" / "quality-bar.md")
require_file(SKILL_DIR / "agents" / "openai.yaml")
require_file(ROOT / "tests" / "quality-regression.md")

required_skill_phrases = [
    "references/quality-bar.md",
    "精简版、丰满版，还是两版都要",
    "需要几个字节范",
    "是否需要撰写“待改进的”",
    "会改变结论",
    "不主动保存、上传、记录、转发或遥测",
    "段落末尾不加中文句号或英文句号",
]

for phrase in required_skill_phrases:
    if phrase not in skill:
        raise AssertionError(f"missing behavior contract: {phrase}")

for heading in ["不合格：像成果摘要", "合格：先评价，再选证据", "精简版与丰满版", "追问质量", "字节范质量"]:
    if heading not in quality_bar:
        raise AssertionError(f"missing quality anchor: {heading}")

public_text = "\n".join([readme, skill, quality_bar])
for forbidden in [
    "bytedance.larkoffice.com",
    "bytedance.feishu.cn",
    "中南万象",
    "誉之泽",
    "广州天蓝",
    "TEMU",
]:
    if forbidden in public_text:
        raise AssertionError(f"public-content leak marker found: {forbidden}")

for placeholder in ["OWNER/REPO", "YOUR_USERNAME", "YOUR_REPO"]:
    if placeholder in public_text:
        raise AssertionError(f"unresolved publishing placeholder: {placeholder}")

if not ARCHIVE.is_file():
    raise AssertionError(f"missing release archive: {ARCHIVE.relative_to(ROOT)}")

with ZipFile(ARCHIVE) as archive:
    archived_files = {
        name: archive.read(name)
        for name in archive.namelist()
        if not name.endswith("/")
    }

source_files = {
    str(path.relative_to(ROOT)): path.read_bytes()
    for path in SKILL_DIR.rglob("*")
    if path.is_file()
}

if archived_files != source_files:
    missing = sorted(source_files.keys() - archived_files.keys())
    extra = sorted(archived_files.keys() - source_files.keys())
    changed = sorted(
        name
        for name in source_files.keys() & archived_files.keys()
        if source_files[name] != archived_files[name]
    )
    raise AssertionError(
        f"archive mismatch; missing={missing}, extra={extra}, changed={changed}"
    )

print("PASS: behavior contract, privacy scan, quality anchors, and release archive")
