# 英文写作工坊：从手里的事实写到稿件

以下数据、稿件与收件情境均为原创练习。可以先遮住改稿，依据事实写一遍，再比较如何安排信息和限定结论。[写作决策](writing-decisions.md)说明各项修改何时值得做。

## 一　冷冻电镜颗粒挑选：同一结果写进三个位置

**事实底稿。** 用两个采集批次开发一项颗粒挑选评分规则，在第三个预留批次评估。候选规则与基线对同一组显微图打分，以人工参考标注评估。在各自的精确率—召回率曲线上读出精确率 0.90 处的召回率：基线 0.72，新规则 0.80。没有其他预留批次、重构结果或不确定度估计。“匹配”指同一个精确率工作点，两个方法的分数阈值可以不同。

**原摘要。** *Cryo-EM is an important technique. We introduce a powerful particle picker that significantly improves particle quality. The new system is robust and should substantially improve the resolution of cryo-EM structures.*

**给图像处理同行的英文摘要。**

> Particle pickers can recover different fractions of the reference particles at the same precision. We compared a new scoring rule with a baseline on micrographs from an acquisition batch held out after development on two other batches. At a precision of 0.90, the new rule recovered 80% of the manually annotated particles, compared with 72% for the baseline. The gain in recall applies to this held-out batch. Its effect on reconstruction quality remains to be tested.

“颗粒质量”换成实际测得的召回率。0.80 与 0.72 相差 **8 个百分点**。缺少统计检验，删去 *significantly*。给不熟悉指标的读者，结果句可以稍长一些：*At the operating point where 90% of picks matched a reference annotation, the new rule recovered 80% of the annotated particles, compared with 72% for the baseline.* 这句话交代了两个百分数各自的分母。

**放进引言末段。**

> Lowering a score threshold can recover more reference particles while also admitting more false positives. To compare the scoring rules at the same precision, we evaluated both on the same held-out micrographs and asked how many reference particles each rule recovered.

引言先让读者明白为什么要匹配比较，再给出可回答的问题。这里可以省去确切结果。

**放进讨论开头。**

> At matched precision, the new rule recovered a larger fraction of the reference particles in the held-out batch. Matching precision holds the proportion of false positives among the picks constant. Whether the additional particles improve a reconstruction or the gain recurs in another batch remains open.

把观测写实，将两个推断分别落到重构和跨批次适用性上。人工标注也是有范围的参考，不能在修订中悄然升级为无误的真值。

**判断依据。** 课堂 C02 的色块提醒作者解释数值对应的物理量；C07 早课例区分测量与推断；C08 区分解释和外推。写作技能要求跨段维持同一核心问题，润色技能要求校对量值和单位。原创试验是用同一组事实写三个位置，再把两个指标译成各自的分母。

## 二　文献综述：给不同结论找一个诚实的比较轴

**假设的阅读笔记。** 研究 A 在同一天重复测量，读数稳定。研究 B 在一周内改变环境温度，观察到漂移。两项研究都未在温度不变时进行跨周重复测量。A、B 是资料代号。

**原稿。** *Study A investigated sensor stability. Study B also investigated sensor stability. However, the results were different. More research is needed.*

**可用段落。**

> The two studies tested stability over different time scales and under different thermal conditions. Readings remained stable within a day in study A. In study B, they drifted over a week as the ambient temperature changed. The existing comparisons therefore leave open whether readings drift over a week at a fixed temperature.

每项观察与各自的研究相连。这段没有把温度升格为漂移的原因，也保住了两项结果各自成立的条件。在正式稿中，将真实引文放回相应分句。若 B 根本未记录温度，第三句必须删去这个信息，最后的解释也随之调整。C06 第⑥项提供“按观点组织文献”的角度；技能补充是对齐比较条件；撤去一项资料检验解释是否仍成立，是本工具的反例。

## 三　衔接与作者回应：哪一句可以原样留下

**练习事实。** 检索工具分别给文档题名和正文打分；实验只改变题名的权重，两版使用完全相同的分词器。

**原稿。** *Our search engine uses several scores. Moreover, the index contains titles. Therefore, we changed the weight. We used the same tokenizer for both versions.*

**改稿。**

> The search engine scores titles and document bodies separately. We changed only the weight assigned to the title score. We used the same tokenizer for both versions.

首句引出两个成员，第二句选择其中一个，*the weight* 的所指变得明确。句间关系已成立，可以删掉两个连接词。最后一句原样保留。若换成 *a consistent lexical processing framework*，“同一个分词器”这个可核查的条件反而模糊。课堂来源是 C04 的类别到成员，术语一致性来自润色技能。

**同伴意见。** *Could you make it clearer which part of the ranking system changed? It might also help to call the new system more accurate.*

**作者可用的回应。**

> We now identify the title weight as the only ranking parameter that changed and state that the tokenizer was held fixed. We have kept the accuracy claim out of this paragraph because the comparison described here concerns the configuration. An accuracy claim would require evaluation results.

回应指明实际改动，也说明另一项建议为什么需要更多证据。若另有准确率结果，应指向真实评测位置。C01 的互评与 C08 的力度笔记在这里共同起作用。

## 四　同一选题，给编辑和潜在导师两种不同的理由

**练习设定。** 拟为计算成像研究者写一篇跨设备评测综述。作者读过两篇按算法家族组织的相关综述，尚未完成全面近邻检索。拟从数据划分、采集设备和失败报告三个方面开展比较。编辑接受综述提案；潜在导师研究跨设备评测。作者在练习中可确认的一项经验是整理过一份评测表。

**给编辑的综述提案片段。**

> **Working title: What does a cross-instrument benchmark actually test?**
>
> Researchers choosing an imaging method need to know how much of its reported performance survives a change of instrument. The two reviews we have examined organize the field by algorithm family. We propose to organize our Review around three design decisions that affect the interpretation of a benchmark: how data are split, which instruments are represented, and how failures are reported. A comparison table would show which evaluations hold the specimen constant when the instrument changes. Before finalizing the scope, we will check recent reviews for overlap with this approach.

将 *the first comprehensive review* 换为两篇已读综述确实允许的判断，表格也承担了具体的阅读工作。若改写 Perspective，可以提出“应先按比较能支持何种推断来报告跨设备结果”这一立场，再给理由、公允处理标准化的成本及反例。体裁改变了作者需要承担的论证责任。

**预投稿询问的一句请求。** *Would a Review organized around these benchmark-design choices be of interest to your computational imaging readers?*

**首次联系导师的邮件。**

> **Subject: Question about cross-instrument evaluation in your group**
>
> Dear Professor [Surname],
>
> I am a doctoral student in image processing. While compiling a table of cross-instrument benchmarks, I found it difficult to tell which comparisons held the specimen constant. Your group’s work on cross-instrument evaluation prompted me to ask how you handle this distinction. Would you be available for a short conversation about whether this question might fit a visiting project?
>
> Best regards,  
> [Name]

编辑需要判断什么值得读者关注；导师需要判断能否就一个具体问题展开对话。真实使用时补上确实了解的项目细节、姓名与签名；真有附件才提简历。体裁区分来自 C09、C10，原创试验是固定事实、只更换收件人。

## 五　一封边界清楚的投稿信

沿用例一的虚构研究。设期刊接收图像分析方法比较；作者尚未向写作者确认全体作者批准、利益声明或 AI 使用情况。

> **Subject: Manuscript submission — Particle-picking recall at matched precision**
>
> Dear Editor,
>
> We submit our research article, “Particle-picking recall at matched precision,” for consideration. We compared two scoring rules on the same held-out cryo-EM micrographs. At a precision of 0.90, recall was 0.80 for the new rule and 0.72 for the baseline.
>
> Readers evaluating particle pickers may find this comparison useful when deciding how to assess a scoring change. Our study measures particle recovery in one acquisition batch. The effect on reconstruction quality remains open.
>
> Sincerely,  
> [Corresponding author]

**交作者确认的事项放在信外。** 核对真实题名、目标刊要求、关联稿件和必要声明以后再定稿。若目标刊要求说明 AI 使用，说明实际工具及用途；若研究方法中也用它分析数据，方法部分还要承担可复核的说明。课堂启发来自 C09 的编辑视角与 C10 的投稿信清单。

[返回写作决策](writing-decisions.md) · [阅读包内课堂摘编](course-evidence.md)

## 六　从同一页证据写出首尾连贯的段落

教学材料（三条均为虚构）。两个历史目录各有一份人工姓名表。词检索与字符检索使用同一组查询。两个目录中字符检索都召回更多表中姓名，同时各自给出更多错误匹配。没有计时、使用者评价或其他目录。唯一已提供的近邻报告 N 讨论现代标准化姓名表，未比较两种检索规则。下文中的 N 仅指这张模拟来源卡。

**Introduction**

> A catalogue user may know whose papers to look for without knowing how the catalogue records that person's name. In a historical collection, the practical problem is to bring the right entry into view while keeping the list of candidates short enough to inspect. A search that returns additional entries can help on the first count and hurt on the second.
>
> An earlier account describes lookup in a register of standardized modern names (N). It leaves open a question that matters when the spelling presented to the search system differs from the catalogue entry. If a search can match shorter character sequences, will the additional matches include names a word-based search misses? Counting all extra matches would give the same weight to a recovered name and an erroneous candidate.
>
> We therefore compared word- and character-based lookup against the same reference names within each of two historical catalogues. We asked whether character-based lookup recovered more annotated names and whether the extra candidates included more false matches. The two questions together describe the choice facing a reader who must inspect the list.

**Discussion**

> Character-based lookup brought more of the annotated names into view in both catalogues. It also produced more false matches in each. A catalogue user trying to locate a missing name might welcome a longer list. A user checking many names might face a different trade-off, because each extra candidate needs attention.
>
> The comparison with the standardized register (N) helps locate the remaining uncertainty. That account concerns a different naming environment and does not compare the two rules. It cannot tell us whether the additional matches arose from alternate spellings, common short strings or a combination of the two. Classifying the recovered and erroneous entries by the spelling feature that produced the match would distinguish these explanations.
>
> The reference lists define which recovered entries counted as names in this analysis. They do not measure the time needed to judge a match, and two catalogues provide a narrow basis for transfer. A timed task using the same names would show whether the additional recall is worth the extra inspection for a particular group of readers.

**Conclusion**

> Across these two catalogues, searching by character sequence recovered more annotated names at the cost of more false matches. Choosing a lookup rule for readers will require evidence on the work of checking those matches.

**删改演示。** 原句 *Character matching makes archives more accessible* 跨过了测量范围。领域标题可写 *Character-based lookup trades more recovered names for more false matches in two catalogues*；给馆员的摘要末句则可写 *The longer lists contained names the word search had missed, although their inspection cost is unknown.* 两者保留同一收益和代价，后者把术语换成了读者的任务。引言用 N 建立已有条件，讨论再次提及 N 是为了判断另一个解释，并未给它添加任何历史拼写的证据。
