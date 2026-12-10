"""S16: Gemini reference files date from v1.3 (KB 2026-05-20), not v1.4 — fix every statement."""
from pathlib import Path
import json, re
def edit(p, pairs):
    p = Path(p); s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in s, (str(p), a[:60]); s = s.replace(a, b, 1)
    p.write_text(s, encoding="utf-8")
R = "releases/v1.5"; SD = R + "/self_deploy"
edit(f"{SD}/gemini/tutorial.zh.md", [("本包的参考文件随 v1.4 生成，对应 2026-05-22 版知识库，尚未包含", "本包的参考文件生成于 v1.3（2026-05-20 版知识库），v1.4 未重新生成，因此不含 v1.4 对 PP 示例的补充，也尚未包含")])
edit(f"{SD}/gemini/tutorial.en.md", [("the reference files in this bundle were generated for v1.4 from the knowledge base as of 2026-05-22. They do not yet include", "the reference files in this bundle were generated for v1.3 from the knowledge base as of 2026-05-20 and were not regenerated in v1.4, so they lack the v1.4 addition to the PP examples. They also do not yet include")])
edit(f"{SD}/gemini/tutorial.ja.md", [("本パッケージの参照ファイルは v1.4 向けに 2026-05-22 時点のナレッジベースから生成したものです。", "本パッケージの参照ファイルは v1.3 向けに 2026-05-20 時点のナレッジベースから生成したもので、v1.4 では再生成していないため、v1.4 で追加した PP の例の補足も含みません。")])
for f, lang in (("CHANGELOG.md","en"),("CHANGELOG.en.md","en"),("CHANGELOG.zh.md","zh"),("CHANGELOG.ja.md","ja")):
    a = {"en": "| Gemini | Gem | Gemini skill (`sdtm-pedia` folder) | 2026-05-22 (files from v1.4, unchanged) |",
         "zh": "| Gemini | Gem | Gemini skill（`sdtm-pedia` 文件夹） | 2026-05-22（沿用 v1.4 文件，未改动） |",
         "ja": "| Gemini | Gem | Gemini skill（`sdtm-pedia` フォルダ） | 2026-05-22（v1.4 のファイルを変更なしで使用） |"}[lang]
    b = {"en": "| Gemini | Gem | Gemini skill (`sdtm-pedia` folder) | 2026-05-20 (files from v1.4, generated in v1.3; unchanged) |",
         "zh": "| Gemini | Gem | Gemini skill（`sdtm-pedia` 文件夹） | 2026-05-20（沿用 v1.4 文件，该文件生成于 v1.3；未改动） |",
         "ja": "| Gemini | Gem | Gemini skill（`sdtm-pedia` フォルダ） | 2026-05-20（v1.4 のファイルを変更なしで使用。生成は v1.3） |"}[lang]
    edit(f"{R}/{f}", [(a, b)])
edit(f"{R}/KNOWN_LIMITATIONS.zh.md", [("四个包沿用 v1.4 生成的文件（2026-05-22 版知识库）", "四个包沿用 v1.4 发布包中的文件（2026-05-22 版知识库；其中 Gemini 的参考文件生成于 v1.3，为 2026-05-20 版）")])
edit(f"{R}/KNOWN_LIMITATIONS.en.md", [("bundles reuse the files generated for v1.4 (knowledge base as of 2026-05-22)", "bundles reuse the files shipped in v1.4 (knowledge base as of 2026-05-22; the Gemini reference files were generated in v1.3 and reflect 2026-05-20)")])
edit(f"{R}/KNOWN_LIMITATIONS.ja.md", [("v1.4 で生成したファイル（2026-05-22 時点のナレッジベース）", "v1.4 リリースのファイル（2026-05-22 時点のナレッジベース。ただし Gemini の参照ファイルは v1.3 で生成した 2026-05-20 時点のもの）")])
edit(f"{R}/README.zh.md", [("其余四个平台的包沿用 v1.4 生成的文件（2026-05-22 版知识库）", "其余四个平台的包沿用 v1.4 发布包中的文件（2026-05-22 版知识库；Gemini 参考文件为 2026-05-20 版）")])
edit(f"{R}/README.en.md", [("reuse the files generated for v1.4 (knowledge base as of 2026-05-22)", "reuse the files shipped in v1.4 (knowledge base as of 2026-05-22; the Gemini reference files reflect 2026-05-20)")])
edit(f"{R}/README.ja.md", [("v1.4 で生成したファイル（2026-05-22 時点のナレッジベース）", "v1.4 リリースのファイル（2026-05-22 時点のナレッジベース。Gemini の参照ファイルは 2026-05-20 時点）")])
for lang in ("zh","en","ja"):
    p = f"{R}/PLATFORM_COMPARISON.{lang}.md"; s = Path(p).read_text()
    s = re.sub(r"(\| Gemini Skills \|[^\n]*?\| )2026-05-22( \|)", r"\g<1>2026-05-20\2", s, count=1)
    s = s.replace("「2026-05-22」版的四个包", "2026-05 版的四个包").replace("The four bundles at the 2026-05-22 version", "The four bundles at the 2026-05 versions").replace("2026-05-22 版の 4 パッケージ", "2026-05 版の 4 パッケージ")
    Path(p).write_text(s)
p = Path(f"{SD}/KB_VERSIONS.json"); d = json.loads(p.read_text())
for k in ("claude","chatgpt","notebooklm"): d[k]["kb"] = "2026-05-22 (knowledge files shipped in v1.4, byte-identical)"
d["gemini"]["kb"] = "2026-05-20 (reference files shipped in v1.4 but generated in v1.3, byte-identical; lack the v1.4 PP/examples addition)"
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
p = Path("web/src/data/platforms.json"); d = json.loads(p.read_text())
g = [x for x in d if x["key"]=="gemini"][0]
g["kb"] = {"zh": "知识库 2026-05-20 版（未含 11-28 补修）", "en": "Knowledge base 2026-05-20 (without the 11-28 repair)", "ja": "ナレッジベース 2026-05-20 版（11-28 の補修は未反映）"}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
p = Path("web/src/data/compare-dimensions.json"); dims = json.loads(p.read_text())
kv = [x for x in dims if x["key"]=="kb-version"][0]
kv["values"]["gemini"] = {"zh": "2026-05-20（未含 11-28 补修）", "en": "2026-05-20 (without the 11-28 repair)", "ja": "2026-05-20（11-28 の補修は未反映）"}
p.write_text(json.dumps(dims, ensure_ascii=False, indent=2) + "\n")
for lang, a, b in [("zh","其余四种方式的部署资料仍为 2026-05-22 版","其余四种方式的部署资料仍为 2026-05 版（Gemini 为 05-20，其余为 05-22）"),
                   ("en","the material for the other four options is still the 2026-05-22 version","the material for the other four options is still from May 2026 (Gemini 05-20, the others 05-22)"),
                   ("ja","他の 4 つの方法の資料は 2026-05-22 版のままで","他の 4 つの方法の資料は 2026 年 5 月版（Gemini は 05-20、その他は 05-22）のままで")]:
    p = Path(f"web/src/i18n/ui.{lang}.json"); d = json.loads(p.read_text())
    assert a in d["platforms.notice"], lang; d["platforms.notice"] = d["platforms.notice"].replace(a, b)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
edit("web/src/data/schemas.test.ts", [("toMatch(/2026-(05-22|11-28)/)", "toMatch(/2026-(05-20|05-22|11-28)/)")])
print("done")
