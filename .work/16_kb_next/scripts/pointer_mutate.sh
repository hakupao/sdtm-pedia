#!/usr/bin/env bash
# pointer_check.py 的变异验证: 在临时副本里每种指针形态各改坏一处, 期望该处新增 WRONG 或 UNCLAIMED. 用法 (仓库根): bash <本文件> <临时目录>
set -u; T=$1; mkdir -p "$T"; C=.work/16_kb_next/scripts/pointer_check.py; bad=0
python3 -I $C | grep -E '^(WRONG|UNCLAIMED|ROUTE)' | sort > "$T/base.txt"
rm -rf "$T/kb"; cp -R knowledge_base "$T/kb"
m() { # 名称 文件 旧 新
  python3 -I - "$T/kb/$2" "$3" "$4" <<'PY' || { echo "$1: 变异没打上"; bad=1; return; }
import sys; p, a, b = sys.argv[1:]; s = open(p, encoding="utf-8").read(); assert s.count(a) >= 1, a; open(p, "w", encoding="utf-8").write(s.replace(a, b, 1))
PY
  n=$(python3 -I $C --kb "$T/kb" | grep -E '^(WRONG|UNCLAIMED|ROUTE)' | sort | comm -13 "$T/base.txt" - | wc -l | tr -d ' ')
  cp "knowledge_base/$2" "$T/kb/$2"; [ "$n" -gt 0 ] && echo "$1: 红 (+$n)" || { echo "$1: 没红"; bad=1; }
}
m 数字小节          ROUTING.md '§8.4 (SUPP--' '§8.5 (SUPP--'
m 不存在的小节      ROUTING.md '§8.4 (SUPP--' '§8.9 (SUPP--'
m 区间              ROUTING.md '§8.2-8.3' '§8.2-8.4'
m 列表式小节        ROUTING.md '§4.5: 其他假设' '§4.4: 其他假设'
m 列表式小节的括注  ROUTING.md '拆分域、命名' '多值处理、命名'
m 中文序号          ROUTING.md '§二 (专属变量)' '§三 (专属变量)'
m 附录              ROUTING.md '(Appendix B: Glossary)' '(Appendix D: Glossary)'
m 具名小节          ROUTING.md '§ Questionnaires Terminology' '§ Questionnaire Terms'
m 裸路径            ROUTING.md 'model/04_associated_persons.md' 'model/04_associated_person.md'
m 域内文件          ROUTING.md 'domains/TV/examples.md' 'domains/TV/example.md'
m 未认领的新形态    ROUTING.md '§8.4 (SUPP--' '§VIII.4 (SUPP--'
m 链接              INDEX.md '(domains/AE/spec.md)' '(domains/AG/spec.md)'
m 链接目标          INDEX.md '(chapters/ch03_submitting_data.md)' '(chapters/ch3_submitting_data.md)'
m 术语区间          INDEX.md '(terminology/core/pk_part4.md)' '(terminology/core/pk_part3.md)'
m 来源章            INDEX.md 'SDTMIG Ch8' 'SDTMIG Ch9'
m 目标标题改名      chapters/ch08_relationships.md '## 8.4 Relating' '## 8.10 Relating'
m 内容_量表          ROUTING.md '(BPI, ADAS-COG' '(BDI-II, ADAS-COG'
m 内容_量表          INDEX.md 'such as ADAS-COG' 'such as BDI-II, ADAS-COG'
m 内容_域码表        INDEX.md 'OE, RE, RP' 'OE, PE, RE, RP'
m 内容_域码表        INDEX.md 'SC, SS, UR' 'SC, SR, SS, UR'
m 内容_主题          ROUTING.md '(如何选择 codelist)' '(如何选择 codelist, extensible 含义)'
[ $bad = 0 ] && echo "MUTATION: ALL RED" || echo "MUTATION: 有没红的"; exit $bad
