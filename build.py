#!/usr/bin/env python3
"""원본 → 한글 결과 → 차분 패치(IPS zip) + HTML 한 장 패처.

    python build.py --source <원본 zip 또는 ROM> [<추가 zip> ...] [--version v1.0]

산출물은 work/out/ (git 제외). 배포는 release.py 가 이 스크립트를 불러서 한다.
같은 입력이면 같은 바이트가 나와야 한다: 시각·난수·집합 순서를 결과에 넣지 않는다.
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
sys.dont_write_bytecode = True
import patchlib as P  # noqa: E402

# =============================================================================
# [게임별 1] 설정. 새 게임마다 전부 채운다.
# =============================================================================
TITLE_EN = "Mortal Kombat Trilogy"
TITLE_KO = "모탈 컴뱃 트릴로지"
SLUG = "Mortal_Kombat_Trilogy_Arcade_rc3"
SYSTEM = "Arcade"
ROM_VERSION = "arcadepatches.com MK Trilogy 아케이드 백포트 rc3 (FBNeo mk3trlgy.zip)"
SOURCE_KIND = "zip"
TARGETS: list[str] = [
    "mk3trlgy.u54", "mk3trlgy.u63",
    "mk3trlgy.u102", "mk3trlgy.u103", "mk3trlgy.u104", "mk3trlgy.u105",
    "umk-u110.bin", "umk-u111.bin", "umk-u112.bin", "umk-u113.bin",
]
OUTPUT_NAME = "mk3trlgy.zip"
STRICT_CRC = True                    # 위치를 옮겨 넣는 패치라 rc3 가 아닌 원본에는 적용하지 않는다
# rc2 한글 패치를 옮겨 만들었지만, 백포트 판의 한글화는 공개 게시한다 (저장소 소유자 결정 2027-01-02)
DERIVED_FROM_THIRD_PARTY = False
# 고를 수 있는 추가 기능: 한글 결과 위에 meta/ez/*.ips 를 덧붙인다
OPTION = "easyfatality"
OPTION_TARGETS = ["mk3trlgy.u54", "mk3trlgy.u63"]
OPTION_OUTPUT = "mk3trlgy_easyfatality.zip"

HEADLINE = ("Mortal Kombat Trilogy", "")
INTRO = "플레이스테이션판 모탈 컴뱃 트릴로지를 아케이드 기판으로 옮긴 백포트(rc3)의 비공식 한국어 패치입니다."
FACTS: list[tuple[str, str]] = [("원작", "Midway"), ("백포트", "arcadepatches.com"), ("기판", "Midway Wolf Unit"), ("장르", "대전 격투")]
SCOPE = "오프닝 이야기, 캐릭터 소개, 엔딩 글 등을 한글화했습니다. 타이틀 로고와 메뉴 제목, rc3 에 새로 생긴 메뉴는 영어 그대로입니다."
SHOT_CAPTIONS: list[str] = ["오프닝 이야기", "카멜레온 소개"]
THEME = {"bg": "#0f0b0a", "panel": "#1a1210", "line": "#40261c", "text": "#f3ece6", "muted": "#b09c92",
         "head1": "#2a0f08", "head2": "#6b2a10", "title": "#ffd36a", "shadow": "#1c0803",
         "accent": "#d9561f", "accent2": "#8a3b9a", "chip": "#8f2416"}


# =============================================================================
# [게임별 2] 글자 → 게임 코드
# =============================================================================
def encode(text: str) -> bytes:
    """기본: meta/charmap.json({"가": "8140", ...}, 16진수)이 있으면 그 표, 없으면 ASCII."""
    table_path = ROOT / "meta" / "charmap.json"
    if not table_path.exists():
        return text.encode("ascii")
    table = json.loads(table_path.read_text(encoding="utf-8-sig"))
    try:
        return b"".join(bytes.fromhex(table[ch]) for ch in text)
    except KeyError as e:
        raise P.PatchError(f"charmap 에 없는 글자: {e.args[0]!r} ({text!r})") from None


# =============================================================================
# [게임별 3] 원본 파일들을 받아 한글 파일들을 돌려준다
# =============================================================================
def patch_files(roms: dict[str, bytes]) -> dict[str, bytes]:
    """순정 rc3 -> (1) rc2 한글 패치를 옮긴 차분 meta/port/*.ips -> (2) 소개 글 두 편 추가."""
    import profiles

    out = {name: bytearray(P.apply_ips(data, (ROOT / "meta" / "port" / f"{name}.ips").read_bytes()))
           for name, data in roms.items()}
    size = len(out["mk3trlgy.u54"])
    prog = bytearray(2 * size)
    prog[0::2], prog[1::2] = out["mk3trlgy.u54"], out["mk3trlgy.u63"]
    gfx_names = ("umk-u113.bin", "umk-u112.bin", "umk-u111.bin", "umk-u110.bin")  # 바이트 0 이 u113
    gfx = bytearray(4 * size)
    for k, name in enumerate(gfx_names):
        gfx[k::4] = out[name]
    profiles.apply(prog, gfx)
    out["mk3trlgy.u54"], out["mk3trlgy.u63"] = prog[0::2], prog[1::2]
    for k, name in enumerate(gfx_names):
        out[name] = gfx[k::4]
    return {name: bytes(data) for name, data in out.items()}


# =============================================================================
# 아래는 공통. 보통 고치지 않는다.
# =============================================================================
def load_strings() -> list[dict]:
    return json.loads((ROOT / "meta" / "strings.json").read_text(encoding="utf-8-sig"))


def load_translation() -> dict[str, str]:
    texts: dict[str, str] = {}
    for path in sorted((ROOT / "translation").glob("*.jsonl")):
        for no, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            if not line.strip():
                continue
            row = json.loads(line)
            if row["id"] in texts:
                raise P.PatchError(f"{path.name}:{no} 중복 id {row['id']}")
            texts[row["id"]] = row["tgt"]
    return texts


def load_manifest() -> dict:
    return json.loads((ROOT / "release_manifest.json").read_text(encoding="utf-8-sig"))


def load_originals(sources: list[Path], base: dict) -> tuple[dict[str, bytes], dict[str, str]]:
    """(출력에 들어갈 모든 파일, {대상 이름: 그 파일의 키})."""
    if SOURCE_KIND == "file":
        if len(sources) != 1 or len(TARGETS) != 1:
            raise P.PatchError('SOURCE_KIND="file" 은 원본 하나, TARGETS 하나여야 한다')
        return {OUTPUT_NAME: sources[0].read_bytes()}, {TARGETS[0]: OUTPUT_NAME}
    if SOURCE_KIND != "zip":
        raise P.PatchError(f"SOURCE_KIND 값이 잘못됐다: {SOURCE_KIND}")
    files = P.merge_entries([P.read_zip(s) for s in sources], base)
    return files, {name: P.resolve(files, name, base.get(name)) for name in TARGETS}


def data_url(path: Path) -> str:
    mime = "image/jpeg" if path.suffix.lower() in (".jpg", ".jpeg") else "image/png"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def render_html(version: str, patches: list[dict], ips_name: str, ips_readme: str) -> str:
    page = (ROOT / "html" / "template.html").read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    data = {
        "title": TITLE_EN, "version": version, "kind": SOURCE_KIND, "output": OUTPUT_NAME,
        "strict": STRICT_CRC, "option": OPTION, "files": patches, "ipsName": ips_name, "ipsReadme": ips_readme,
    }
    images = sorted((ROOT / "html").glob("poster.*"))
    poster = f'<img class="poster" alt="타이틀" src="{data_url(images[0])}">' if images else ""
    pictures = sorted(p for p in (ROOT / "html" / "shots").glob("*") if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    shots = ""
    for i, p in enumerate(pictures):
        caption = html.escape(SHOT_CAPTIONS[i] if i < len(SHOT_CAPTIONS) else f"한글 화면 {i + 1}")
        shots += f'<figure><img alt="{caption}" src="{data_url(p)}"><figcaption>{caption}</figcaption></figure>'
    decor_file = ROOT / "html" / "decor.svg"
    decor = decor_file.read_text(encoding="utf-8").strip() if decor_file.exists() else ""
    facts = "".join(f"<div><dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd></div>" for k, v in FACTS)
    headline = html.escape(HEADLINE[0]) + (f"<small>{html.escape(HEADLINE[1])}</small>" if HEADLINE[1] else "")
    values = {
        "__THEME__": "".join(f"--{k}:{v};" for k, v in THEME.items()), "__HEADLINE__": headline,
        "__INTRO__": html.escape(INTRO), "__SCOPE__": html.escape(SCOPE),
        "__HERO_CLASS__": "" if images else " noposter",
        "__TITLE_EN__": html.escape(TITLE_EN), "__TITLE_KO__": html.escape(TITLE_KO),
        "__VERSION__": html.escape(version), "__SYSTEM__": html.escape(SYSTEM),
        "__ROM_VERSION__": html.escape(ROM_VERSION),
        "__INPUT_HINT__": "원본 ROM ZIP 을 여기에 놓거나 눌러서 선택 (분할 세트는 여러 개를 함께)" if SOURCE_KIND == "zip" else "원본 ROM 파일 선택",
    }
    for token, value in values.items():
        page = page.replace(token, value)
    # 큰 데이터는 마지막에 넣는다 (데이터 안의 글자가 토큰으로 바뀌지 않게).
    for token, value in (
        ("__PATCH_DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")),
        ("__SHOTS__", shots), ("__POSTER__", poster), ("__DECOR__", decor), ("__FACTS__", facts),
    ):
        if token not in page:
            raise P.PatchError(f"html/template.html 에 {token} 이 없다")
        page = page.replace(token, value)
    return page


def add_option(patches: list[dict], ips_entries: dict[str, bytes], option_ips: dict[str, bytes],
               option_info: dict) -> None:
    """옵션을 넣은 IPS 묶음(파일 전부, 한 폴더만 적용하면 된다)과 HTML 용 데이터를 덧붙인다."""
    for p in patches:
        name = p["name"]
        if name in option_ips:
            p["option"] = {"newcrc": option_info[name]["crc32"], "ips": base64.b64encode(option_ips[name]).decode()}
        ips_entries[f"ips_{OPTION}/{name}.ips"] = option_ips.get(name, ips_entries[f"ips/{name}.ips"])


def write_assets(version: str, out_dir: Path, patches: list[dict], ips_entries: dict[str, bytes],
                 source_info: dict, result_info: dict, option_info: dict) -> dict:
    """첨부 둘(IPS zip, HTML 패처)을 만든다. 원본 파일 없이 차분과 해시만 쓴다."""
    out_dir.mkdir(parents=True, exist_ok=True)
    ips_path = out_dir / f"{SLUG}_KR_{version}_IPS.zip"
    table = "\n".join(f"- ips/{p['name']}.ips -> {p['name']}  (원본 CRC32 {p['crc']}, "
                      f"{source_info[p['name']]['size']:,} 바이트 / 적용 후 {result_info[p['name']]['crc32']})" for p in patches)
    option_table = "\n".join(f"- {n} 적용 후 {h['crc32']}" for n, h in option_info.items())
    readme = (f"{TITLE_EN} 한글패치 {version}\n대상: {ROM_VERSION}\n\n"
              f"둘 중 한 폴더만 골라, 그 안의 IPS 를 같은 이름의 순정 파일에 적용합니다. 원본은 따로 보관하세요.\n"
              f"- ips/                한글화만\n"
              f"- ips_{OPTION}/   한글화 + 이지 페이탈리티\n\n"
              f"[한글화만]\n{table}\n\n"
              f"[한글화 + 이지 페이탈리티] 아래 파일만 결과가 다릅니다\n{option_table}\n\n"
              f"IPS 도구는 CRC 를 검사하지 않습니다. 적용 전에 위 CRC32 를 확인하세요.\n"
              f"게임 원본 데이터는 들어 있지 않습니다.\n")
    P.write_zip(ips_path, {"README.txt": readme.encode("utf-8"), **ips_entries})
    # HTML 은 IPS 묶음의 이름과 안내문을 담으므로 그 뒤에 만든다.
    html_path = out_dir / f"{SLUG}_KR_{version}.html"
    html_path.write_bytes(render_html(version, patches, ips_path.name, readme).encode("utf-8"))
    return {p.name: {"size": p.stat().st_size, "sha256": P.hashes(p.read_bytes())["sha256"]}
            for p in (html_path, ips_path)}


def package(version: str, out_dir: Path, manifest: dict, patch_dir: Path) -> dict:
    """원본 없이 patch/*.ips 와 manifest 로 첨부를 다시 만든다 (GitHub Actions 용)."""
    if manifest.get("version") != version:
        raise P.PatchError(f"release_manifest.json 은 {manifest.get('version')} 인데 {version} 을 만들려 한다")
    source_info, result_info = manifest["source"]["files"], manifest["result"]["files"]
    names = [n for n in TARGETS if n in result_info]
    if set(names) != set(result_info):
        raise P.PatchError("manifest 의 파일 목록이 TARGETS 와 맞지 않는다")
    patches, ips_entries = [], {}
    for name in names:
        ips = (patch_dir / f"{name}.ips").read_bytes()
        ips_entries[f"ips/{name}.ips"] = ips
        patches.append({"name": name, "size": source_info[name]["size"], "crc": source_info[name]["crc32"],
                        "newcrc": result_info[name]["crc32"], "ips": base64.b64encode(ips).decode()})
    option_info = manifest["result"][OPTION]
    option_ips = {name: (patch_dir / OPTION / f"{name}.ips").read_bytes() for name in OPTION_TARGETS}
    add_option(patches, ips_entries, option_ips, option_info)
    return write_assets(version, out_dir, patches, ips_entries, source_info, result_info, option_info)


def build(sources: list[Path], version: str, out_dir: Path) -> dict:
    if not TARGETS:
        raise P.PatchError("build.py 의 [게임별 1] TARGETS 가 비어 있다")
    base = load_manifest().get("source", {}).get("files", {})
    files, keys = load_originals(sources, base)
    originals = {name: files[key] for name, key in keys.items()}
    results = patch_files(dict(originals))
    if set(results) != set(originals):
        raise P.PatchError(f"patch_files 는 TARGETS 와 같은 이름을 돌려줘야 한다: {sorted(results)}")
    changed = [name for name in TARGETS if results[name] != originals[name]]
    if not changed:
        raise P.PatchError("바뀐 파일이 없다. patch_files / meta / translation 을 확인한다")

    out_dir.mkdir(parents=True, exist_ok=True)
    patches, ips_entries, source_info, result_info = [], {}, {}, {}
    for name in changed:
        old, new = originals[name], results[name]
        ips = P.make_ips(old, new)
        if P.apply_ips(old, ips) != new:
            raise P.PatchError(f"IPS 재적용 결과가 다르다: {name}")
        source_info[name], result_info[name] = P.hashes(old), P.hashes(new)
        if name in base and base[name]["crc32"] != source_info[name]["crc32"]:
            print(f"경고: {name} 원본 CRC {source_info[name]['crc32']} != 기준 {base[name]['crc32']}")
        ips_entries[f"ips/{name}.ips"] = ips
        patches.append({"name": name, "size": len(old), "crc": source_info[name]["crc32"],
                        "newcrc": result_info[name]["crc32"], "ips": base64.b64encode(ips).decode()})
        files[keys[name]] = new

    output = out_dir / OUTPUT_NAME
    if SOURCE_KIND == "zip":
        P.write_zip(output, files)
    else:
        output.write_bytes(files[OUTPUT_NAME])

    option_ips, option_info, option_files = {}, {}, dict(files)
    for name in OPTION_TARGETS:
        new = P.apply_ips(results[name], (ROOT / "meta" / "ez" / f"{name}.ips").read_bytes())
        option_ips[name] = P.make_ips(originals[name], new)
        if new == results[name] or P.apply_ips(originals[name], option_ips[name]) != new:
            raise P.PatchError(f"옵션 IPS 가 잘못됐다: {name}")
        option_info[name] = P.hashes(new)
        option_files[keys[name]] = new
    P.write_zip(out_dir / OPTION_OUTPUT, option_files)
    add_option(patches, ips_entries, option_ips, option_info)

    assets = write_assets(version, out_dir, patches, ips_entries, source_info, result_info, option_info)

    info = {
        "version": version,
        "game": f"{TITLE_EN} / {SYSTEM} / {ROM_VERSION}",
        "source": {"kind": SOURCE_KIND, "files": source_info},
        "result": {"files": result_info, OPTION: option_info},
        "output": OUTPUT_NAME,
        "assets": assets,
        "output_hash": P.hashes(output.read_bytes()),
    }
    (out_dir / "build_info.json").write_text(json.dumps(info, ensure_ascii=False, indent=1) + "\n",
                                             encoding="utf-8", newline="\n")
    return info


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", nargs="+", required=True, type=Path, help="원본 (읽기만 한다)")
    ap.add_argument("--version", default="v0.0-dev")
    ap.add_argument("--out", type=Path, default=ROOT / "work" / "out")
    a = ap.parse_args()
    try:
        info = build(a.source, a.version, a.out.resolve())
    except (P.PatchError, OSError, ValueError, KeyError) as e:
        print(f"빌드 실패: {type(e).__name__}: {e}", file=sys.stderr)
        return 1
    for kind, key in (("원본", "source"), ("결과", "result")):
        for name, h in info[key]["files"].items():
            print(f"{kind} {name}: {h['size']:,} B  crc32 {h['crc32']}  sha1 {h['sha1']}")
    for name, h in info["assets"].items():
        print(f"배포 {name}: {h['size']:,} B  sha256 {h['sha256']}")
    print(f"산출물: {a.out.resolve()}")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
