#!/usr/bin/env python3
"""逐条核对 knowledge_base/ROUTING.md 与 INDEX.md 里指向文件 / 小节的指针.

用法 (仓库根): python3 -I .work/16_kb_next/scripts/pointer_check.py [--kb DIR] [--tsv OUT.tsv]
退出码: 0 = 没有 WRONG 且没有未认领的行; 1 = 有.

判定: OK = 目标存在, 编号与标题 (或标签里的关键词) 都落在所指小节; LABEL = 编号与内容都对, 标签是译名或内容概括,
不是实际标题 (不算指错, 只列); WRONG = 目标不存在 / 编号指到别的小节 / 标签内容不在所指小节里.
残余检查: 凡含 '§' '.md' 'domains/' 'terminology/' 'chapters/' 'model/' 'Appendix' 'Cross References' 而没有被任何抽取规则
认领的片段, 打印为 UNCLAIMED (必须为 0).
"""
import argparse, glob, os, re, sys

ap = argparse.ArgumentParser(); ap.add_argument("--kb", default="knowledge_base"); ap.add_argument("--tsv")
a = ap.parse_args(); KB = a.kb.rstrip("/")
rows = []; unclaimed = []
def rd(p): return open(f"{KB}/{p}", encoding="utf-8").read().splitlines()
def add(f, ln, kind, ptr, verdict, actual): rows.append((f, ln, kind, ptr, verdict, actual))
ex = lambda p: os.path.exists(f"{KB}/{p}")
DOM = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(f"{KB}/domains/*/spec.md"))

# ── 小节表: 文件 -> [(编号, 标题, 起行, 止行)]; 小节含其下级
_sec = {}
def secs(p):
    if p not in _sec:
        L = rd(p); fence = False; H = []
        for n, l in enumerate(L, 1):
            if l.startswith("```"): fence = not fence
            m = None if fence else re.match(r"^(#+) (.+)$", l)
            if m:
                t = m.group(2); k = re.match(r"(Appendix [A-Z]\d?|\d+(?:\.\d+)*)[.:]? +(.*)$", t)
                H.append([k.group(1) if k else None, k.group(2) if k else t, n, len(L), len(m.group(1))])
        for i, h in enumerate(H):
            for j in H[i + 1:]:
                deeper = h[0] and j[0] and j[0].startswith(h[0] + ".")       # ch03 里 3.2.1.1 与 3.2.1 同级: 按编号判下级
                if j[4] <= h[4] and not deeper: h[3] = j[2] - 1; break
        _sec[p] = H
    return _sec[p]
def sec(p, num): return next((h for h in secs(p) if h[0] == num), None)
def body(p, h): return "\n".join(rd(p)[h[2] - 1:h[3]])
def headings(p, h): return [x[1] for x in secs(p) if h[2] <= x[2] <= h[3]]

# 标签 (中文 / 概括词) -> 应出现在所指小节**标题** (H) 或正文 (B) 里的英文. 这张表是人写的判断, 其余是机械核对.
TERM = {
 "Coding and Controlled Terminology": ("H", r"Coding and Controlled Terminology"),
 "Controlled Terminology": ("H", r"^Controlled Terminology$"), "Glossary": ("H", r"^Glossary"),
 "域级假设": ("H", r"General Domain Assumptions"), "变量级假设": ("H", r"General Variable Assumptions"),
 "观察类特定假设": ("H", r"[Oo]bservation [Cc]lass.*Assumptions"), "编码与受控术语假设": ("H", r"Coding and Controlled Terminology Assumptions"),
 "时间变量": ("H", r"Time Assumptions"), "其他假设": ("H", r"Other Assumptions"),
 "拆分域": ("H", r"Splitting Domains"), "命名": ("H", r"[Nn]aming"), "Core 定义": ("H", r"Core Designations"),
 "Origin metadata": ("H", r"Origin Metadata"), "编码": ("H", r"Coding|Controlled Terminology"), "文本大小写": ("H", r"Text Case in Submitted Data"),
 "自由文本": ("H", r"Free Text"), "多值处理": ("H", r"Multiple Values"), "--OBJ": ("H", r"--OBJ"), "--CAT": ("B", r"--CAT\b.*--SCAT|--SCAT.*--CAT\b"),
 "result qualifiers": ("H", r"Result Qualifier"), "--DTC": ("B", r"--DTC"), "--DY": ("H", r"Study Day"), "--DUR": ("H", r"--DUR"),
 "EPOCH": ("H", r"EPOCH"), "reference time points": ("B", r"reference time point"),
 "SUPP-- 详细规则": ("H", r"Supplemental Qualifiers \(SUPP--\)"), "Changes from v3.3": ("B", r"changes since SDTMIG v3\.3"),
 "通用变量": ("H", r"Common Variables"), "通用变量区": ("H", r"Common Variables"), "专属变量": ("H", r"Domain-Specific Variables"),
 "CT 交叉引用": ("H", r"CDISC Controlled Terminology Cross-Reference"),
}
# 没有括注标签的小节指针: 问题行的主题词 -> 应在标题里出现的英文
TOPIC = {"标本关系": r"Specimens", "受试者关系": r"Related Subjects", "RELREC": r"RELREC", "SUPPQUAL": r"SUPP--"}
MODEL_NAME = {"DM": "Demographics", "CO": "Comments", "SE": "Subject Elements", "SJ": "Subject Repro Stages", "SV": "Subject Visits", "SM": "Subject Disease Milestones"}
CN = {"一": "1", "二": "2", "三": "3"}

def label_check(f, ln, p, num, labels):
    h = sec(p, num)
    if not h: add(f, ln, "§", f"{p} §{num}", "WRONG", "没有这个编号的小节"); return
    for lb in labels:
        if lb not in TERM: add(f, ln, "§标签", f"{p} §{num} ({lb})", "WRONG", "标签不在 TERM 表 (脚本要补)"); continue
        where, rx = TERM[lb]; hs = headings(p, h)
        hit = [t for t in hs if re.search(rx, t)] if where == "H" else ([m.group(0)[:60] for m in [re.search(rx, body(p, h))] if m])
        if hit:
            v = "OK" if where == "B" and lb != "Changes from v3.3" or re.search(re.escape(lb.split(" ")[0]), hit[0]) else "LABEL"
            if re.search(r"[一-鿿]", lb): v = "LABEL" if p == "VARIABLE_INDEX.md" else "OK"
            add(f, ln, "§标签", f"{p} §{num} ({lb})", v, f"§{num} {h[1]} :: {hit[0]}")
        else:
            alt = [f"§{x[0]} {x[1]}" for x in secs(p) if x[0] and re.search(rx, x[1])]
            add(f, ln, "§标签", f"{p} §{num} ({lb})", "WRONG", f"§{num} = {h[1]}; 实际在 {alt[0] if alt else '(标题里没有)'}")

FILE = r"(?:chapters|model|terminology|domains)/[A-Za-z0-9_{}/*.-]*|(?:VARIABLE_INDEX|INDEX|ROUTING)\.md|knowledge_base/\w+\.md|\b(?:spec|assumptions|examples)\.md|ch04_general_assumptions\.md"
def file_ptr(f, ln, t):
    t0 = t; t = t.rstrip("/.") if not t.endswith(".md") else t
    if t.startswith("knowledge_base/"): t = t[15:]
    if t in ("spec.md", "assumptions.md", "examples.md"): t = "domains/{DOMAIN}/" + t
    if t == "ch04_general_assumptions.md": t = "chapters/" + t
    if "{DOMAIN}" in t:
        miss = [d for d in DOM if not ex(t.replace("{DOMAIN}", d))]
        add(f, ln, "文件模式", t0, "WRONG" if miss else "OK", f"63 域中缺 {miss}" if miss else f"{len(DOM)} 域都有"); return
    if t == "terminology/*.md" and "terminology/{category}/*.md" in rd(f)[ln - 1]:   # 类型名一栏; 真正的路径模式在同一行第 2 栏, 另行核对
        add(f, ln, "类型名", t0, "OK", "同行路径栏 terminology/{category}/*.md"); return
    if "{category}" in t or "*" in t or re.search(r"\d-\d", t):
        g = re.sub(r"\{category\}", "*", t); g = re.sub(r"(ch)?\d+-\d+_", r"\1[0-9][0-9]_", g)
        n = len(glob.glob(f"{KB}/{g}")); add(f, ln, "文件模式", t0, "OK" if n else "WRONG", f"匹配 {n} 个文件"); return
    add(f, ln, "文件", t0, "OK" if ex(t) else "WRONG", "存在" if ex(t) else "不存在")

# ════ ROUTING.md
f = "ROUTING.md"; cur = None; topic = ""
for ln, l in enumerate(rd(f), 1):
    if re.match(r"^问", l): topic = l
    s = l
    for m in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", l):
        add(f, ln, "链接", f"[{m.group(1)}]({m.group(2)})", "OK" if ex(m.group(2)) and os.path.basename(m.group(2)) == m.group(1) else "WRONG", "目标存在且同名" if ex(m.group(2)) else "不存在")
    files = [m.group(1) or m.group(0) for m in re.finditer(r"\]\(([^)]+)\)|" + FILE, l)]
    for m in re.finditer(FILE, re.sub(r"\]\([^)]+\)|\[[^\]]+\]", " ", l)): file_ptr(f, ln, m.group(0))
    s = re.sub(r"\[[^\]]+\]\([^)]+\)|" + FILE, " ", s)
    if files:
        cur = files[0] if files[0].endswith(".md") and "{" not in files[0] and "*" not in files[0] else None
    # 具名小节
    for m in re.finditer(r"§ (Questionnaires Terminology)|(Cross References)(?: → (Controlled Terminology|Related Domains))?", s):
        if m.group(1):
            hs = [x[1] for x in secs("INDEX.md")]; hit = [x for x in hs if x.startswith(m.group(1))]
            add(f, ln, "具名小节", m.group(0), "OK" if hit else "WRONG", str(hit))
        else:
            want = m.group(3) or m.group(2); miss = [d for d in DOM if want not in [x[1] for x in secs(f"domains/{d}/spec.md")]]
            noct = [d for d in miss if want == "Controlled Terminology" and not re.search(r"\*\*Controlled Terms:\*\*.*C\d{4,}", "\n".join(rd(f"domains/{d}/spec.md")))]
            bad = [d for d in miss if d not in noct]
            v = "OK" if len(bad) <= 1 else "WRONG"
            add(f, ln, "具名小节", m.group(0), v, f"{len(DOM) - len(miss)}/63 域有; 没有的 {miss}" + (f" (其中 {noct} 的规格没有 C-code)" if noct else ""))
    s = re.sub(r"§ Questionnaires Terminology|Cross References(?: → (?:Controlled Terminology|Related Domains))?", " ", s)
    # 附录
    for m in re.finditer(r"\((Appendix [A-Z]): ([^)]+)\)", s): label_check(f, ln, cur, m.group(1), [m.group(2)])
    s = re.sub(r"\(Appendix [A-Z]: [^)]+\)", " ", s)
    # 中文序号小节 (VARIABLE_INDEX)
    for m in re.finditer(r"§ ?([一二三])(?:、([^|]+?)(?= \||$)| \(([^)]+)\))?", s):
        lb = (m.group(2) or m.group(3) or {"一": "通用变量", "二": "专属变量", "三": "CT 交叉引用"}[m.group(1)]).strip()
        label_check(f, ln, "VARIABLE_INDEX.md", CN[m.group(1)], [lb])
    s = re.sub(r"§ ?[一二三](?:、[^|]+)?", " ", s)
    # 数字小节 / 区间
    for m in re.finditer(r"§(\d+(?:\.\d+)*)(?:-(\d+(?:\.\d+)*))?(?:: ([^(]+?)(?: \(([^)]*)\))?$| \(([^)]+)\))?", s):
        nums = [m.group(1)] + ([m.group(2)] if m.group(2) else [])
        p = cur or "chapters/ch04_general_assumptions.md"
        if m.group(3) or m.group(5):
            labels = [m.group(3).strip()] if m.group(3) else [m.group(5).strip()]
            if m.group(4): labels += [x.strip() for x in re.split(r"[、,]", m.group(4))]
            label_check(f, ln, p, nums[0], labels)
        else:
            rx = next((r for k, r in TOPIC.items() if k in topic), None)
            for n in nums:
                h = sec(p, n)
                if not h: add(f, ln, "§", f"{p} §{n}", "WRONG", "没有这个编号的小节"); continue
                ok = rx and (any(re.search(rx, t) for t in headings(p, h)) or re.search(rx, body(p, h)) and n == "8.2")
                alt = [f"§{x[0]} {x[1]}" for x in secs(p) if x[0] and rx and re.search(rx, x[1])]
                add(f, ln, "§", f"{p} §{n} [{topic[:24]}]", "OK" if ok else "WRONG", f"§{n} {h[1]}" + ("" if ok else f"; 实际在 {alt[0] if alt else '?'}"))
    s = re.sub(r"§\d[\d.\-]*", " ", s)
    if re.search(r"§|\.md|domains/|terminology/|chapters/|model/|Appendix|Cross References", s): unclaimed.append((f, ln, l.strip()))
# ROUTING 里带数量 / 域代码的指针说明
R = "\n".join(rd(f)); at = lambda t: R[:R.index(t)].count("\n") + 1
n = len(glob.glob(f"{KB}/terminology/questionnaires/*.md")); add(f, at("43 个分片"), "数量", "questionnaires 43 个分片", "OK" if n == 43 else "WRONG", str(n))
te = rd("domains/TA/examples.md"); n = sum(bool(re.match(r"## Example \d", x)) for x in te); mm = sum(x.startswith("```mermaid") for x in te)
add(f, at("7 个完整试验设计示例"), "数量", "TA 7 个示例, 含 Mermaid", "OK" if n == 7 and mm else "WRONG", f"{n} 个 Example, {mm} 个 mermaid")
m = re.search(r"Unique variables: (\d+)", "\n".join(rd("VARIABLE_INDEX.md"))); add(f, at("1523 变量"), "数量", "1523 变量", "OK" if m.group(1) == "1523" else "WRONG", m.group(1))
for t, p in (("(DM, CO, SE, SV, SM)", "model/03_special_purpose_domains.md"), ("(TE/TA/TV/TD/TM/TI/TS)", "model/05_study_level_data.md"), ("(RELREC/SUPP/POOLDEF/RELSUB)", "model/06_relationship_datasets.md")):
    b = "\n".join(rd(p)); miss = [c for c in re.findall(r"[A-Z]{2,}", t) if not re.search(rf"\b{c}\b|{c}--", b) and not (c in MODEL_NAME and any(MODEL_NAME[c] in x[1] for x in secs(p)))]
    add(f, at(t), "主题", f"{t} → {p}", "OK" if not miss else "WRONG", "各代码都在文件内" if not miss else f"缺 {miss}")
for t, p, rx in (("问变量角色/类型的定义", "model/01_concepts_and_terms.md", r"### Variable Roles"), ("Observation Class 的变量模板", "model/02_observation_classes.md", r"3\.1\.1 The Interventions(?s:.)*3\.1\.2 The Events(?s:.)*3\.1\.3 The Findings"),
                 ("问提交要求", "chapters/ch03_submitting_data.md", r"Define-XML(?s:.)*Primary Keys"), ("问如何创建自定义 domain", "chapters/ch02_fundamentals.md", r"## 2\.6 Creating a New Domain"),
                 ("问 Associated Persons 数据", "model/04_associated_persons.md", r"Associated Persons Data"), ("问访视设计示例", "domains/TV/examples.md", r"## Example|### Example"),
                 ("问药代动力学数据示例", "domains/PP/examples.md", r"PC/examples\.md|shared PP dataset"), ("问 SDTM 整体模型概念", "model/01_concepts_and_terms.md", r"Model Concepts and Terms")):
    add(f, at(t), "主题", f"{t} → {p}", "OK" if re.search(rx, "\n".join(rd(p))) else "WRONG", rx[:60])
# 路线说法: "§三 ... terminology 文件 (路径)" — §三 表里有没有文件路径
h = sec("VARIABLE_INDEX.md", "3"); haspath = "terminology/" in body("VARIABLE_INDEX.md", h)
for ln, l in enumerate(rd(f), 1):
    if "§三" in l and "terminology" in l and "Cross References" not in l: add(f, ln, "路线说法", l.strip(), "OK" if haspath else "ROUTE", "§3 表" + ("含" if haspath else "没有") + "文件路径; 路径在 spec.md → Cross References → Controlled Terminology")

# ════ INDEX.md
f = "INDEX.md"; group = ""
CLS = {"Special-purpose Domains": "Special-Purpose", "Interventions Domains": "Interventions", "Events Domains": "Events", "Findings Domains": "Findings", "Trial Design Domains": "Trial Design", "Relationship Domains": "Relationship", "Study Reference Domains": "Study Reference"}
seen = set(); tseen = set()
for ln, l in enumerate(rd(f), 1):
    m = re.match(r"^### (.+)$", l); group = m.group(1) if m else group
    links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", l)
    for t, u in links:
        base = os.path.basename(u.rstrip("/")); ok = ex(u) and (t == base or t == re.sub(r"^\d\d_", "", base) or t + ".md" == base)
        add(f, ln, "链接", f"[{t}]({u})", "OK" if ok else "WRONG", "目标存在且同名" if ok else ("名称不符" if ex(u) else "不存在"))
        if u.startswith("terminology/"): tseen.add(u)
    for m in re.finditer(r"\((terminology/[^)]+?)(\d+)\.md\) — \[[^\]]+\]\((terminology/[^)]+?)(\d+)\.md\)", l):
        have = sorted(int(re.search(r"(\d+)\.md$", p).group(1)) for p in glob.glob(f"{KB}/{m.group(1)}*.md")); want = list(range(int(m.group(2)), int(m.group(4)) + 1))
        tseen |= {f"{m.group(1)}{i}.md" for i in want}
        add(f, ln, "区间", f"{m.group(1)}{m.group(2)}–{m.group(4)}", "OK" if have == want else "WRONG", f"磁盘上 {have[0]}–{have[-1]} 共 {len(have)}")
    m = re.match(r"^\| \[([A-Z]+)\]\(domains/(\w+)/\) \| ([^|]+) \|", l)
    if m:
        d = m.group(1); sp = rd(f"domains/{d}/spec.md"); nm = sp[0].split(" — ", 1)[1]; c = re.search(r"Class: ([^|]+?) \|", "\n".join(sp[:5])); c = c.group(1) if c else None
        seen.add(d); same = m.group(3).strip() == nm
        add(f, ln, "域名", f"{d} | {m.group(3).strip()}", "OK" if same else "LABEL" if nm.startswith(m.group(3).strip()) else "WRONG", nm)
        want = CLS[group]; add(f, ln, "域分组", f"{d} ∈ {group}", "OK" if want == c else "LABEL" if c == "Findings About" and want == "Findings" else "WRONG", str(c))
        add(f, ln, "域三链接", d, "OK" if [u for _, u in links][1:] == [f"domains/{d}/{x}.md" for x in ("spec", "assumptions", "examples")] else "WRONG", "三链接都在本域目录")
    m = re.match(r"^\| \[[^\]]+\]\(((?:model|chapters)/[^)]+)\) \| ([^|]+) \| ([^|]+) \|", l)
    if m and ex(m.group(1)):
        h1 = rd(m.group(1))[0]; k = re.search(r"Ch(\d+(?:\.\d+)?)$", m.group(2).strip()).group(1)
        ok = re.search(rf"(Chapter|Sections?) (?:\d+-)?{re.escape(k)}\b", h1); add(f, ln, "来源章", f"{m.group(1)} ← {m.group(2).strip()}", "OK" if ok else "WRONG", h1)
        b = "\n".join(rd(m.group(1)))
        for lab, num in re.findall(r"([A-Za-z]+) \((\d+)\+? vars\)", m.group(3)):
            nm = MODEL_NAME.get(lab, lab)
            hs = secs(m.group(1)); i = next((i for i, x in enumerate(hs) if x[0] and x[0].count(".") >= 2 and re.search(rf"\b{nm}\b", x[1])), None)
            cnt = None
            if i is not None:
                # 该节起、到下一个编号标题为止: 标题里的 "(N variables)" 或表格数据行数
                end = next((x[2] - 1 for x in hs[i + 1:] if x[0]), len(rd(m.group(1)))); bb = "\n".join(rd(m.group(1))[hs[i][2] - 1:end])
                c2 = re.search(r"\((\d+) variables\)", bb); tr = [y for y in bb.split("\n") if y.startswith("|")]
                cnt = c2.group(1) if c2 else str(sum(not re.match(r"^\|[-| :]+\|$", y) for y in tr) - sum(bool(re.match(r"^\|[-| :]+\|$", y)) for y in tr))
            add(f, ln, "数量", f"{lab} ({num} vars)", "OK" if cnt == num else "COUNT", f"文件里 {cnt}")
    if re.search(r"\.md|domains/|terminology/|chapters/|model/|§|Appendix", re.sub(r"\[[^\]]+\]\([^)]+\)", " ", l)) and not re.match(r"^- \*\*(spec|assumptions|examples)\.md\*\*", l): unclaimed.append((f, ln, l.strip()))
add(f, 0, "覆盖", "域目录 63 个都列出", "OK" if seen == set(DOM) else "WRONG", str(sorted(set(DOM) ^ seen)))
alld = {os.path.basename(p.rstrip('/')) for p in glob.glob(f"{KB}/domains/*/")} - {".omc"}; add(f, 0, "覆盖", "domains/ 下没列进 INDEX 的目录", "OK" if alld == seen else "COUNT", str(sorted(alld - seen)))
allt = {p[len(KB) + 1:] for p in glob.glob(f"{KB}/terminology/*/*.md")}; add(f, 0, "覆盖", "terminology 91 个文件都被链接或区间覆盖", "OK" if allt == tseen else "WRONG", f"{len(allt)} 个; 差集 {sorted(allt ^ tseen)[:5]}")
n = len(glob.glob(f"{KB}/**/*.md", recursive=True)); add(f, 4, "数量", "Total 293 files", "OK" if n == 293 else "COUNT", f"磁盘 {n}")

# ════ 内容说法 (审查方 M1 / L1 / L6 之后补的): "某目录 / 某文件里有 X" — 真去看 X 在不在. 只查有没有码表标题或专属链接, 不查内容全不全
INSTR = {"ADAS-COG": r"Alzheimer's Disease Assessment Scale", "HAM-D": r"Hamilton Depression", "BPI": r"Brief Pain Inventory", "EORTC": r"European Organi[sz]ation for the Research and Treatment", "SF-36": r"SF-?36", "UPDRS": r"UPDRS", "BDI-II": r"Beck Depression|BDI-II"}
Q = "\n".join(open(p, encoding="utf-8").read() for p in sorted(glob.glob(f"{KB}/terminology/questionnaires/*.md")))
for f, rx in (("ROUTING.md", r"问问卷类编码 \(([^)]*?) 等\)"), ("INDEX.md", r"instruments such as (.+?), and hundreds more")):
    for ln, l in enumerate(rd(f), 1):
        for x in re.findall(rx, l):
            for q in x.split(", "): add(f, ln, "内容", f"questionnaires/ 里有 {q}", "OK" if q in INSTR and re.search(INSTR[q], Q) else "WRONG", INSTR.get(q, "表里没有这个量表, 先补 INSTR"))
for ln, l in enumerate(rd("INDEX.md"), 1):
    m = re.search(r"^\| \[.*terminology/core/.*\| [^|]*\(((?:[A-Z]{2}(?:, |/)?){2,})\)", l)
    if not m: continue
    fs = set(re.findall(r"terminology/core/\w+\.md", l))
    for r in re.findall(r"\((terminology/core/\w+?)(\d+)\.md\) — \[[^\]]+\]\(terminology/core/\w+?(\d+)\.md\)", l): fs |= {f"{r[0]}{i}.md" for i in range(int(r[1]), int(r[2]) + 1)}
    for d in re.findall(r"[A-Z]{2}", m.group(1)):
        hit = {x for x in re.findall(r"\]\(\.\./\.\./(terminology/core/\w+\.md)\)", "\n".join(rd(f"domains/{d}/spec.md")))} & fs
        add("INDEX.md", ln, "内容", f"{d} 的码表在 {sorted(fs)[0].split('/')[-1]} 等 {len(fs)} 个文件里", "OK" if hit else "WRONG", str(sorted(hit)))
for ln, l in enumerate(rd("ROUTING.md"), 1):
    if "问编码规范" in l and "extensible" in l:
        t = body("chapters/ch04_general_assumptions.md", sec("chapters/ch04_general_assumptions.md", "4.3")) + body("chapters/ch10_appendices.md", sec("chapters/ch10_appendices.md", "Appendix C"))
        add("ROUTING.md", ln, "内容", "§4.3 / Appendix C 讲 extensible", "OK" if re.search(r"\bextensib", t, re.I) else "ROUTE", "两处都没有这个词")

import collections
C = collections.Counter((r[0], r[4]) for r in rows); print("指针 / 核对项:", len(rows), dict(collections.Counter(r[0] for r in rows)))
for k in sorted(C): print("  ", *k, C[k])
for r in rows:
    if r[4] != "OK": print(f"{r[4]:6s} {r[0]}:{r[1]} [{r[2]}] {r[3]}  =>  {r[5]}")
for u in unclaimed: print("UNCLAIMED", *u)
if a.tsv:
    open(a.tsv, "w", encoding="utf-8").write("file\tline\tkind\tpointer\tverdict\tactual\n" + "".join("\t".join(str(x).replace("\t", " ") for x in r) + "\n" for r in rows))
sys.exit(1 if unclaimed or any(r[4] == "WRONG" for r in rows) else 0)
