#!/usr/bin/env python3
"""S5 claude_skill (未发布) 教程: 与其他包比较的说法与 ZIP 名改为 v1.6. 只跑一次."""
from pathlib import Path
R = Path("releases/v1.6/self_deploy/claude_skill")
E = {
 "zh": [("是 v1.5 各部署包中最新的内容；其他四个平台的部署包仍为 2026-05-22 版。", "与 v1.6 其他四个平台的部署包版本相同。")],
 "en": [("the newest content among the v1.5 bundles; the bundles for the other four platforms remain at the 2026-05-22 version.", "the same version as the other four v1.6 bundles.")],
 "ja": [("v1.5 の各パッケージの中で最新の内容です。他の 4 プラットフォーム向けパッケージは 2026-05-22 版のままです。", "v1.6 の他の 4 プラットフォーム向けパッケージと同じバージョンです。")],
}
for lang, pairs in E.items():
    p = R / f"tutorial.{lang}.md"; s = p.read_text()
    for a, b in pairs + [("sdtm-pedia-skill_v1.5.zip", "sdtm-pedia-skill_v1.6.zip")]:
        n = 2 if a.endswith(".zip") else 1
        assert s.count(a) == n, (lang, a); s = s.replace(a, b)
    p.write_text(s); print("edited", p)
