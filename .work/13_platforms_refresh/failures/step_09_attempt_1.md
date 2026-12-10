# S9 attempt 1 — 发布 ZIP 混入 .omc 运行状态目录

- 输入: `bash tools/build_release.sh v1.5 --skip-jp`
- 产物: 6 个 ZIP, 其中 gemini / notebooklm / claude_skill / sdtm-pedia-skill 含 `.omc/state/sessions/<id>/pre-tool-advisory-throttle.json`
  (本会话的 OMC 钩子在 shell 当前目录下建 `.omc/`; 我曾 cd 进 releases/v1.5 等目录)。
- 技术判定: FAIL (zip 条目数异常: sdtm-pedia-skill 370 条中混入 .omc)。
- 业务判定: FAIL (用户导入的 skill 会带无关文件; 泄漏会话 ID)。
- 处理: 删除本会话在 releases/ knowledge_base/ web/ .work/13 下建的 .omc (逐个确认只含本会话 ID 的文件);
  `web/scripts/build-bundles.sh` 的 zip 加 `-x "*/.omc/*"`; 之后命令一律在仓库根目录执行。
- attempt 2: 重打包, skill ZIP 297 个文件 (= SKILL.md + 296 KB 文件), 无 .omc。
