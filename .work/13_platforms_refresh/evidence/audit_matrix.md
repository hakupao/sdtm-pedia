# Audit Matrix (13 多平台部署刷新)

| Step | 名称 | 改写率 | 抽检 N | 样本来源 | 问题率 | 技术判定 | 业务判定 |
|:--:|---|:--:|:--:|---|:--:|:--:|:--:|
| 2-6 | 15 份教程 | ~100% (重写) | 15 条事实 + 5 份三语对照 | `work/rule_a_sample.md` (seed 20261210, 25 选 15) | 1/15 PARTLY (时态) | PASS | PASS (修后) |
| 2-6 | 沿用上传文件 | 0% | 全量 | `diff -rq` / `cmp` v1.4 vs v1.5 | 0 | PASS | PASS |
| 6 | Claude Skill kb/ | 0% (原样) | 全量 | `diff -r knowledge_base .../kb` + kb 内链接 0 断 | 0 | PASS | PASS |
| 7 | Skill 可用性 | — | 3 题 | 变量取值 / 不存在变量 / 日文提问 | 0 (语言混杂因素见记录) | PASS | PASS (仅 Claude Code) |
| 8 | 发布包顶层文档 | ~30% (v1.5 段) | R1 全读 | critic | 见 review_r1 | PASS | PASS (修后) |
| 10 | 站点数据 | ~60% | R1 全读 + R2 | critic / verifier | 见 review_r1/r2 | PASS | PASS |
| 10 | 新守卫测试 | — | 3 次变异 | `evidence/step_11_mutation.log` | 3/3 变异被抓 | PASS | PASS |
| — | 每包 KB 版本 | — | 4 包 grep v1.4 KB 新增段落 | advisor 提示后补查 | **1/4 (Gemini) 原写错** | FAIL→修 | PASS (修后, failures/step_16_attempt_1.md) |

## 技术 PASS ≠ 业务 PASS 的信号
- R1、R2 都核对了「2026-05-22」在各文件间一致, 但没人核对它对每个包是否为真; Gemini 实为 v1.3 生成 (2026-05-20)。一致性检查 ≠ 事实检查。
