# S13 规则 A 抽检 (独立代理 oh-my-claudecode:document-specialist, 2026-12-10)

抽样: `work/rule_a_sample.md` (25 条主张中随机 15 条, seed 20261210); 代理自行打开官方页判定, 不看作者结论。

## A. 官方事实 (15 条)

| # | 主张 | 判定 | 教程三语一致性 |
|---|---|---|---|
| 1 | Claude 项目 RAG 仅付费档, 容量最多约 10 倍 | CONFIRMED | 一致 |
| 2 | 新版 (beta) 项目不能共享 | CONFIRMED | 一致 |
| 3 | 关闭 Project coordinator 得到经典版 | CONFIRMED | 一致 |
| 4 | Skills 上传路径 Plugins > Add > Upload plugin; 回退 Customize > Skills | CONFIRMED | 一致 |
| 5 | 帮助中心描述 ≤200 字符 (开发者文档 1,024) | CONFIRMED | 一致 (本包 177) |
| 6 | Team/Ent 共享 / Publish to org; 其他套餐各自上传 | CONFIRMED | 一致 (教程未提「共享后只读」, 省略) |
| 7 | 自定义 GPT 2026-12-11 退役; 2027-02-28 (FedRAMP / 获批延期企业) | **PARTLY** | **不一致: 三语写成已发生 (官方为 scheduled), 漏 FedRAMP** |
| 8 | Projects 一次最多 10 个文件 | CONFIRMED | 一致 |
| 9 | Anyone with a link: 已登录用户可加入 | CONFIRMED | 一致 |
| 10 | 协作者 Free 5 / Go·Plus 10 / Pro·企业 100 | CONFIRMED | 一致 |
| 11 | Gems 11-17 只读 / 12-17 移除; Workspace 2027-03 / 教育 2027-06 | CONFIRMED | 一致 (只写「商业版」, 漏 enterprise / non-profit, 轻微) |
| 12 | skill 合计 100 MB; >100 文件或 SKILL.md >10 MB 失败 | CONFIRMED | 一致 |
| 13 | 每来源 50 万词或 200 MB | CONFIRMED | 一致 |
| 14 | 个人 Gmail 最多 50 人、不能给群组; 公开链接需登录 | CONFIRMED | 一致 (共享 artifact 免登录的例外未提) |
| 15 | Chat > Configure Chat > Custom | CONFIRMED | 一致 |

## B. 三语一致 (部署步骤): 5/5 PASS — 步数、顺序、菜单名、数字均一致。

## C. 字节一致: claude / chatgpt / notebooklm `diff -rq` 无差异; gemini 4 个参考文件 `cmp` 全部相同。

## 结论与处理

14/15 CONFIRMED, 1 PARTLY (#7 时态 + 漏 FedRAMP)。处理: 见 `review_r1.md` 修复记录 (#7 改为「定于 / scheduled / 予定」并补 FedRAMP;
#11 补「企业版、非营利组织」)。
