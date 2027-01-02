# AEOH v3.1 投稿前机检与质量门禁复跑记录（2027-01-02）

本轮为 R-10 第③步第十三段，峰时本地轻量推进，不调用外部模型，不改稿件正文，不投稿不上锁。

## 一、复跑对象与冻结哈希

- 主稿 Manuscript_en_v3.1_AEOH.md：32,607 字节，SHA-256 af14fa93…，与 09:31 冻结值一致。
- 补充材料 Supplementary_Appendix_AEOH_v3.1_20270102.md：35,680 字节，SHA-256 a1cfe067…，与 09:51 冻结值一致。

## 二、paper_quality_gate

命令：python _ops/scripts/paper_quality_gate.py 论文流水线/阶段3-B-职业死亡测量审计
结果：创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 PASS，检查项全部通过。

## 三、四项机检

1. check_table_citations.py PASS。v3.1 主表首次引用顺序 [1, 2, 3]，歧义表号 0 处。
2. check_correspondence_email.py PASS。27 个文件明示通讯邮箱 16263597@cumt.edu.cn，未发现通讯语境的非指定邮箱。
3. check_sole_author_scie.py PASS。扫描包 投稿包_Annals_v2.2，DOCX 10 件，文字层无旧署名与复数作者表述，单一作者与通讯邮箱在位。AEOH v3.1 投稿包尚未组装，组装后须重跑。
4. check_anonymization.py PASS。当前最新包为非匿名包，跳过身份词强制检查。AEOH 为单匿名审稿，组装后须重跑。

## 四、门 C 与写作检查

- gate_text.py 对主稿：FAIL 0，WARN 0，退出码 0。
- gate_text.py 对补充材料：FAIL 0，WARN 0，退出码 0。
- writing_check.py 对主稿：破折号 0，分号 0，省略号 0，AI 腔词无，结论通过。

## 五、结论与下一步

v3.1 主稿与补充材料机检与质量门禁全部通过，未改任何稿件、投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md。R-10 保持未完成。下一步峰时本地推进公开仓库 v3.1 同步与匿名回读，或 12:00 至 13:59 错峰执行门 B 三家不同厂商独立对抗并复评 P0 清零，随后投稿包组装与五项机检复跑与投稿上锁。
