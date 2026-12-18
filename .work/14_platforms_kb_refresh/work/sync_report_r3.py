# -*- coding: utf-8 -*-
"""第七轮重建后更新 REPORT / step_13 的提交、ZIP 哈希、测试结果. 断言原文恰好 1 次. 仓库根运行."""
D = '.work/14_platforms_kb_refresh/'
H = [('1,590,919', '1f6580859778ec3c34f5fb8f81929f4ccda999718e05acc7cb21474ca490acc9', '1,590,926', '08ee155099f96a5256ed35ab56363d1d434f810a0f89d7b4eb6cac1c665421ac'),
     ('830,933', '3150d55e85c3f633b6e41b89de881d2188dfff5262c070421a07b180abe9a107', '830,948', '806c3f6d6ab4ca8ae63a52bb6d7ebd7c46ff17344f518ac1f5dc67d0bc789037'),
     ('578,599', '8b63f8b0ab1f2f070a896ff7ec747aaf2dc71aef6702a551145bff4e38cf2e98', '578,724', '2ec6b6e33ad7f1a36abb1540f0d24915682ce37854a24e9c6b9ab32e85e6bca7'),
     ('1,679,732', '6b298c01b67783948bcaf07a81c334576022417af5931af2d0c86717035139e9', '1,679,869', '52510e8c7dd53169184140138da92b6c9750c35b4fd67ba68b7e694d3478b985')]
HASHES = [(f'{a} | `{b}`', f'{c} | `{d}`') for a, b, c, d in H]
E = {
 D+'REPORT.md': HASHES + [
  ("| `beec7ea0` | 在干净提交 `b89d0a82` 上重建的 `releases/v1.6/BUILD_MANIFEST.json` |\n| (本报告所在提交) | REPORT 第二轮内容、`evidence/step_13_tests.md` 测试结果 |",
   "| `beec7ea0` | 在干净提交 `b89d0a82` 上重建的 `releases/v1.6/BUILD_MANIFEST.json` (已被 `8db2d06b` 取代) |\n| `21192d16` | REPORT 第二轮内容、`evidence/step_13_tests.md` 测试结果 |\n| `41ef829f` | 第二轮收尾: Gemini 04 第七轮 (#208-217); 四份指令对 KB 对齐 19 处 (I1-I19); 复核 r7-r9、attempt 7 / S13 attempt 1 归档; CHANGELOG / 已知局限三语与索引同步 |\n| `8db2d06b` | 在干净提交 `41ef829f` 上重建的 `releases/v1.6/BUILD_MANIFEST.json` |\n| (本报告所在提交) | REPORT 与 `evidence/step_13_tests.md` 的新 ZIP 哈希和测试结果 |"),
  ("由 `bash tools/build_release.sh v1.6 --skip-jp` 在干净提交 `b89d0a82` 上生成。", "由 `bash tools/build_release.sh v1.6 --skip-jp` 在干净提交 `41ef829f` 上生成。"),
  ("2,562,802 B (2.44 MiB)", "2,563,167 B (2.44 MiB)"),
  ("## 7. 测试结果 (在 `beec7ea0` 上)", "## 7. 测试结果 (在 `8db2d06b` 上)"),
 ],
 D+'evidence/step_13_tests.md': HASHES + [
  ("内容提交到 `b89d0a82` 后 `git status` 为空", "内容提交到 `41ef829f` (第七轮 + 指令对齐; 上一次为 `b89d0a82`) 后 `git status` 为空"),
  ("`git_commit: b89d0a82e7d1a0e2a293c3a19dcedaf0413f80b4`, 单独提交为 `beec7ea0`。", "`git_commit: 41ef829f44b6d0ab1348d4c9cbc42f6e14937ee0`, 单独提交为 `8db2d06b`。"),
  ("- 网站 (在 `beec7ea0` 上, `web/`):", "- 网站 (在 `8db2d06b` 上, `web/`):"),
  ("→ **31 passed (6.9s)**", "→ **31 passed (31.2s)**"),
  ("rc=0, 合计 727,862 tokens (04 = 55,504)。", "rc=0, 合计 727,918 tokens (04 = 55,560)。"),
 ],
}
for f, reps in E.items():
    s = open(f, encoding='utf-8').read()
    for a, b in reps:
        assert s.count(a) == 1, (f, a[:60])
        s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)
print('ok')
