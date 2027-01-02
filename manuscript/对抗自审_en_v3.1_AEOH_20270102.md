# 对抗自审（Gate B）首轮记录：AEOH v3.1 三家不同厂商独立审稿（退稿处理车道 R-10）

- 日期：2027-01-02
- 依据：2026-12-30 新版手册第十与十二节、论文逻辑与AI使用自检_20261230.md、质量标准.md 第八与九节、投稿前检查记录_AEOH_v3.1_20270102.md
- 新版手册已读（2026-12-30）：本轮涉阶段 6 投稿前检查，按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第一至五节。
- 审稿对象：`Manuscript_en_v3.1_AEOH.md`（205 行，32,607 字节，SHA-256 `af14fa935506e21cfcdbfeda61953801bd8d2910f6f7a31e2ab9b93a8e62c080`，审稿前后未变）、`STROBE_checklist_en_v3.1_AEOH.md`（19,739 字节，SHA-256 `01df7336cfb7530e2804b37fe2df2e7e57e98002f341c029f57695728e1aa219`）。目标刊：Archives of Environmental & Occupational Health（Taylor & Francis，SCIE，0 APC）。
- 提示词包：`gateB_aeoh_v31_prompt_deepseek.txt`（SHA-256 `2cae8fd4…`）、`gateB_aeoh_v31_prompt_zhipu.txt`（`477a2534…`）、`gateB_aeoh_v31_prompt_qwen_local.txt`（`1c700413…`），09:42 本地构建，含 AEOH 要求文档硬项、Table 2/3 互换核验要求、门 B 四问、P0/P1/P2 定义与末六字段输出格式。
- 调用脚本：`run_gateB_aeoh_v31_all.py`（调用 `论文流水线/_src/round016_msha_notify/stage3/run_gateB_zh_v1_vendor.py` 取 DeepSeek 与 Zhipu，本地 Ollama 直调 qwen2.5:3b）。

## 一、审稿厂商与调用情况

| 厂商 | 模型 | 角色 | 结果 | 用时 | 回复字符 | 原始回复 |
|---|---|---|---|---:|---:|---|
| DeepSeek | deepseek-v4-pro | 主对抗审稿 | 成功，finish stop | 141.0 s | 7,599 | `gateB_aeoh_v31_deepseek_raw.json` |
| Zhipu | glm-4-flash | 独立核验审稿 | 成功，finish stop | 16.2 s | 2,352 | `gateB_aeoh_v31_zhipu_raw.json` |
| Alibaba（本地 Ollama） | qwen2.5:3b | 第三家独立审稿 | 成功，finish stop，prompt_eval_count 14,071，eval_count 1,195 | 131.5 s | 5,348 | `gateB_aeoh_v31_qwen_local_raw.json` |

- 三家为 DeepSeek、Zhipu、Alibaba Qwen 三家不同厂商，在 12:00 至 13:59 错峰时段并发调用。
- 本地 Qwen 前两次尝试（num_ctx 32768）返回 HTTP 500，报错为 KV cache 与 CPU buffer 内存分配失败，改为 num_ctx 16384 与 num_predict 2000 后一次成功，提示词未改。首次失败的调用事实如实保留。

## 二、各家结论

- DeepSeek（Verdict: Minor revision，P0 remaining: no，P0 0，P1 2，P2 3，Table 2/3 swap verification: PASS）：确认 Table 2 与 Table 3 表块在 L169 与 L182、正文首引在 L057 与 L061，首引顺序 1 至 3，无陈旧编号也无数字改动。P1-1 称 L095 的数据可得性声明指向的公开仓库尚未同步 v3.0 与 v3.1 材料。P1-2 称 STROBE 清单 L003 写 main text 2763 words，与门禁记录 3,794 词（空白分词）与 3,990 词（粗计）口径冲突，4,000 词为硬项，建议在材料中写明计入范围。P2-1 称 L057 把 Table 2 与 Figure 2 并称六个示意对，而 Figure 2 面板含 occupation assault (002)，两者应写为互补示意。P2-2 称 L069 把 21 个顶层 NOMS 率加总与 NCHS 全因 750.5 比较，应写明加总是代数分拆近似值而非官方全因率。P2-3 称 L065 的 18-group industry reference gave 0.775, 0.170 and 88.89% 未标明各值对应量。
- Zhipu（Verdict: Accept，P0 remaining: no，P1 0，P2 0，Table 2/3 swap verification: PASS）：四问全部通过，算术与内部一致性、AEOH 格式与范围均判通过，问题清单 None。
- 本地 Alibaba Qwen（Verdict: Accept，P0 remaining: no，P1 0，P2 0，Table 2/3 swap verification: PASS）：四问均判通过，问题清单 None。其算术自检段有若干与稿件不符的表述（如称关键词 3 个、字数 2,051 词与 3,990 词），系小模型复述误差，不构成稿件缺陷，不作为审稿结论依据。

## 三、主控裁决

- P0：三家均为 0，有效 P0 合计 0，门 B v3.1 首轮 P0 清零成立（三家不同厂商 DeepSeek、Zhipu、Alibaba）。
- P1-1 判为审稿时点过期，不成立为稿件缺陷：提示词 09:42 构建时公开仓库尚未同步，10:00 已完成 v3.1 同步与匿名回读，最终头 `b02e56136c62b3afa795df9aec6565485e492900`，清单 900 文件，匿名 codeload 回读 901 文件逐字节一致，16/16 断言 PASS，L095 声明在投稿时可核验。在 v3.2 材料与投稿前检查记录中注明同步完成即可。
- P1-2 属实，采纳：STROBE 头部 2763 词由 `build_r10_v31_verify.py` 的 nonref_words_ws 口径生成，投稿前检查记录写 3,794 词（空白分词）与 3,990 词（粗计），两处未写明各自计入范围，属口径表述不一致。列入 v3.2 修订：统一字数定义，分别写明 Introduction 至 Conclusions 正文词数与含摘要与声明等的全文词数，4,000 词硬项按 Taylor & Francis 定义计算并在 STROBE、数字对账与投稿前检查记录一致表述。
- P2-1、P2-2、P2-3 均采纳为 v3.2 可选小修，不改任何数字、表图与结论，只澄清措辞与对应关系。
- 审稿后稿件未改，`Manuscript_en_v3.1_AEOH.md` SHA-256 `af14fa935506e21cfcdbfeda61953801bd8d2910f6f7a31e2ab9b93a8e62c080` 与 32,607 字节保持不变。

## 四、当前判定与下一步

- 门 B v3.1 首轮三家不同厂商独立对抗完成，有效 P0 合计 0 项，P0 清零达标。
- P1 一项属实（字数口径表述）与 P2 三项列入 v3.2 小修，另 P1-1 以公开仓库同步事实销项。按高标准在投稿前完成 v3.2，并重跑数字对账、STROBE 锚点、模板重排与门 A 逐页、门 C 与 paper_quality_gate，再对 v3.2 做门 B 确认复评（至少 2 家含 1 家 v3.1 未参与厂商），随后组装投稿包、复跑五项机检并在 Taylor & Francis 门户投稿上锁。
- 本轮未改稿件、补充表、STROBE、Gate A 校样、Title Page、Cover Letter、投稿系统表、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。

## 五、记录自检

本记录 writing_check 通过（破折号 0、分号 0），gate_text FAIL 0 / WARN 0。
