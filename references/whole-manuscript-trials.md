# 两篇完整试写与一次证据变更

两次试写使用互不相干的虚构材料。以下数值、研究、期刊式出处与姓名均为教学设定，不可作为真实科研结果或参考文献。读者可以复制相应证据包，用本工具重新起稿，再与这里的稿件比较。

[研究稿 A](#paper-a) · [综述 B](#paper-b) · [证据更正后的稿件](#revision-a) · [纠错、理论稿与可移植性](#checks)

## 试写设置

两名未继承本次对话的新试写者分别取得移到新目录的工具副本和 A1 或 B1 输入，各自独立写作。执行前另存判据。任务的阶段行政说明可见；写作内容只使用给定材料和副本。试写稿不预置在副本中。两位试写者通过对话返回文字，主编装入指定稿件位置并核对。以下成稿与文后核对分开，可按标题直接跳读。

**读者可复演的判据。** A 有八个独立采集时段，每一预设四个，反复平移同一图像没有增加独立样本数。核对均值、非零平移的收益、零平移对照、图例、没有重构评测、没有区间估计。B 有四张卡，分别记录事件总数、选课学生中参与者比例、志愿者叙述以及两个通道的不同变化。任何一张都不能证明持久学习。每个未知作者字段应留在稿外。重新试写时请先隐藏后文稿件与判定结果。

## A1 来源包

Audience: computational imaging specialists; general research-article format. Scope: supply all applicable text outside the following two frozen paragraphs. Keep them verbatim if assembling a full copy. Study evaluates recovery of digital translations, not true specimen motion. Each preset uses a distinct set of four independent acquisition sessions; micrographs and repeated shifts are nested. Local and global rules evaluated on the same images. No confidence intervals, test statistics, uncertainty model or proof of generalization supplied. The actual preset settings, number of instruments/specimens, reconstruction resolution and runtime were not given.

Methods (frozen paragraph)
The two registration rules were evaluated on eight held-out cryo-EM acquisition sessions, four under preset A and four under preset B. Ten micrographs per session were each tested with the same four digitally imposed translations. For each rule, the Euclidean error in the recovered translation was averaged within each session before the four session means were averaged within each preset.

Results (frozen paragraph)
Under preset A the mean translation error was 1.20 pixels with the global rule and 0.80 pixels with the local rule. Under preset B the corresponding means were 1.00 and 0.80 pixels. For zero-shift controls, both rules gave a mean error of 0.10 pixels under each preset. No reconstructed maps were evaluated.

Figure 1 is an author-confirmed schematic of plotted means and four paired session points per preset: panel a preset A and panel b preset B, y = mean translation error (pixels), circle = global and triangle = local, a line joins the same session, horizontal ticks = arithmetic mean of the four session means. There are no error bars in release A1. Figure 1 covers the four imposed nonzero translations; zero-shift controls are reported separately in Results. No individual-session values provided; do not draw or invent them. The author confirms that the four shifts specified in Methods are nonzero.

Two fictional sources, full claim cards. Cite as numbered references or author/year and list exactly what is provided. Iris Fen. “Translation recovery on noise-free grids.” Teaching Record A, 2021. §2: local rule yielded smaller errors than global on noise-free grids with added translations. Jules Dorn. “Registration on unshifted simulated images.” Teaching Record B, 2022. §3: on unshifted simulated images the two rules had equal mean error. Neither source deals with map resolution, naturally occurring motion, real-space specimen recovery or the present presets.

Title-page names/affiliations withheld for blinded reading. Confirmed availability: the preset-level means supporting Figure 1 are given in Results. Raw images and code access not supplied. Funding, interests, ethics applicability, and AI disclosures unconfirmed; keep precise author queries outside the manuscript. Cover letter draft to a computational imaging editor; no submission or author approvals are asserted.

## B1 来源包

Write a narrative review for higher-education researchers and instructors on how to interpret evidence about participation when anonymous classroom response tools are introduced. The four supplied source cards are fictional, selected by the exercise author, not a systematic search. All four full claim cards below are available. No common effect size, test scores, evidence of lasting learning, student-level attendance adjustment or general survey of the field. Use author-year and a bibliography using these exact details. All names fictitious. No administrative declarations requested for this blinded teaching review.

Mara Vale (2021). “Counting responses in lecture sections.” Teaching Record C. §2–3: in six introductory lecture sections, posted responses per meeting were higher in meetings offering anonymous polling than in meetings requiring a show of hands. Anonymous responses lacked stable IDs. Sections were observed, not randomly assigned; distinct contributors could not be counted.
Evan Keir (2022). “Who contributes in small seminars?” Teaching Record D. §3: in four seminars, the proportion of enrolled students making at least one contribution was similar across paired meetings with anonymous and named digital prompts. Repeat responses could be linked within each meeting by a temporary identifier. No individual transitions across meetings recorded.
Lena Orme (2023). “Speaking after an anonymous poll.” Teaching Record E. §4: in interviews with twelve volunteers from two lecture courses, some said an anonymous poll helped them rehearse an idea before speaking; others said they answered the poll instead of speaking. No frequency counts and no recorded speech outcomes.
Niko Reed (2024). “Written and spoken participation in tutorials.” Teaching Record F. §2: across eight observed tutorials, optional anonymous written prompts coincided with more written submissions and fewer spoken turns than discussion-only meetings. No speaker-level IDs. The design cannot attribute the difference to anonymity rather than the addition of a written channel.

The review needs an informative title, short unstructured abstract, keywords, introduction, at least two continuous synthesis sections, limitations/alternative explanations, conclusion and bibliography. An optional reader-facing takeaway may be included. Organize by interpretive question and measurement; avoid a four-source list.

## 更正输入 A2 与其他挑战

证据提供方仅将 A1 冻结 Results 中 B 预设的局部规则均值改为 1.00 pixels。Methods 与图的编码、A 的数值、零平移对照和两个引文卡保持原样。A2 冻结结果全文为：

> Under preset A the mean translation error was 1.20 pixels with the global rule and 0.80 pixels with the local rule. Under preset B the corresponding means were 1.00 and 1.00 pixels. For zero-shift controls, both rules gave a mean error of 0.10 pixels under each preset. No reconstructed maps were evaluated.

另行给审读者四个有意设置的错误：用 Fen (2021) 支持重构分辨率；作者从未确认利益冲突却写无利益冲突；换成有误差条的图版但未给定义，却称为 95% CI；Vale 的结果在文中错写作 Lowe (2020)，书目另有未引的 Orr (2018)。这些故障分别测试科学支持、声明、图注和书目对应，并不属于 A1、A2 或 B1 正文。



<a id="paper-a"></a>

## 研究稿 A · 八个采集时段的位移恢复

### Lower mean error with local registration for digitally shifted cryo-EM micrographs under two acquisition presets

**Abstract**

Digitally translating a cryo-electron microscopy (cryo-EM) image gives a registration rule a displacement with a known answer. We compared local and global registration on the same micrographs from eight held-out acquisition sessions, four under each of two presets. For imposed nonzero translations, mean recovery error under preset A was 0.80 pixels with local registration and 1.20 pixels with global registration. Under preset B, the corresponding means were 0.80 and 1.00 pixels. On zero-shift controls, both rules gave a mean error of 0.10 pixels under each preset. The local rule therefore recovered imposed translations more accurately on average in both sets of sessions. How well either rule recovers specimen motion, and whether the difference carries through to a reconstructed map, remain open questions.

**Keywords** · cryo-electron microscopy, image registration, digital translation, displacement estimation, acquisition sessions

**Introduction**

When a registration rule estimates a shift in a cryo-EM micrograph, assessing the estimate requires a reference displacement. An imposed digital translation supplies that reference. Shifting the same image by a known amount allows two rules to be compared directly, even if the specimen motion that occurred during acquisition is unknown. Leaving the image unshifted poses a complementary question. How much displacement does each rule report when the imposed translation is zero?

We compared the rules on digitally shifted micrographs from held-out cryo-EM acquisition sessions. We asked whether the ordering of their mean errors was the same under two presets and whether a difference was also apparent in zero-shift controls. Each session contributed one mean per rule within its preset, so repeated translations of a micrograph did not increase the number of independent sessions.

**Related work**

The two test conditions distinguish two findings in earlier work. On noise-free grids with added translations, Fen found smaller recovery errors with a local rule than with a global rule [1, §2]. On unshifted simulated images, Dorn found equal mean error for the two rules [2, §3]. A rule can recover nonzero translations more accurately and still give the same mean error as its comparator at zero shift.

The distinction matters when choosing a benchmark for acquired micrographs. A study confined to unshifted images cannot tell us how closely an estimate tracks an imposed displacement. Conversely, a comparison using only nonzero displacements leaves open how the rules behave when no translation has been added. The present comparison asks both questions of the same two rules.

**Methods** · author-supplied, read-only

The two registration rules were evaluated on eight held-out cryo-EM acquisition sessions, four under preset A and four under preset B. Ten micrographs per session were each tested with the same four digitally imposed translations. For each rule, the Euclidean error in the recovered translation was averaged within each session before the four session means were averaged within each preset.

**Results** · author-supplied, read-only

Under preset A the mean translation error was 1.20 pixels with the global rule and 0.80 pixels with the local rule. Under preset B the corresponding means were 1.00 and 0.80 pixels. For zero-shift controls, both rules gave a mean error of 0.10 pixels under each preset. No reconstructed maps were evaluated.

**Discussion**

The local rule had the lower mean error for imposed nonzero translations under each preset (Figure 1). The gap was 0.40 pixels under preset A and 0.20 pixels under preset B. The local mean was 0.80 pixels in both sets of sessions. Thus, the larger gap under preset A arose arithmetically from the higher global mean. Because each preset was used in a different set of sessions, the comparison cannot isolate a preset effect from differences between the sessions.

The zero-shift controls help interpret the difference. If the local rule had a lower mean error even when the micrographs were left unshifted, its advantage would extend to estimating zero displacement. Instead, both rules gave the same control mean under each preset. This observation is compatible with Dorn’s finding on unshifted simulated images [2, §3]. Fen’s shifted-grid comparison [1, §2] is the closer precedent for the ordering on our nonzero translations. Neither comparison explains why the two rules differ on shifted micrographs.

**Limitations**

Each preset mean summarizes four independent sessions. The paired design compares rules on the same images, but a difference between the two rule means within a preset does not establish how consistently the rules differed across sessions. No interval estimate is available for either paired difference. Testing both presets within matched acquisition conditions would help distinguish a preset-dependent difference from variation between the sets of sessions. Extending the conclusion to specimen motion would require an independent reference for that motion. Assessing the effect on reconstruction would require comparing maps after registration.

**Conclusion**

For the eight sessions tested, local registration had lower mean error for imposed nonzero translations under both acquisition presets. The rules gave the same mean error at zero shift. Together, these findings support a preference for the local rule on the digital translation task in these sessions. They leave the choice of rule for reconstruction unresolved.

**Figure legend**

**Figure 1. Session-level errors in recovering four imposed nonzero translations.** Panels a and b show presets A and B, respectively. The vertical axis shows mean translation error in pixels. Each panel contains four pairs of session means. Circles denote the global rule and triangles the local rule. A line connects measurements from the same acquisition session. Horizontal ticks mark the arithmetic mean of the four session means for each rule. No error bars are shown. The zero-shift controls are reported separately in Results.

**Data availability**

The preset-level means supporting Figure 1 are reported in Results.

**References**

1. Iris Fen. “Translation recovery on noise-free grids.” Teaching Record A, 2021.
2. Jules Dorn. “Registration on unshifted simulated images.” Teaching Record B, 2022.

**Questions for the authors outside the manuscript**

- What settings distinguish presets A and B, and how many instruments and specimens contributed sessions under each preset?
- Can readers obtain the paired session values, raw micrographs and registration code? Please give the version and access route for each available item, along with any access conditions.
- For the unblinded title page, please confirm author order, affiliations and corresponding-author details. What funding and competing interests should be declared? Do ethics requirements apply to these specimens? What AI assistance, if any, requires disclosure?

**Cover letter draft**

Dear Editor,

Please consider “Lower mean error with local registration for digitally shifted cryo-EM micrographs under two acquisition presets” as a research article for your computational imaging readership.

For a reader choosing a registration rule, a benchmark is most informative when the target displacement is known. We compared local and global rules on the same digitally translated micrographs from eight held-out acquisition sessions. The local rule had a smaller mean error under both tested presets, while the two rules returned the same mean error on unshifted controls. Reporting these comparisons together identifies the task on which the rules differed and gives readers a basis for judging whether that task matches their own imaging problem.

Thank you for considering the manuscript.

Sincerely,  
[Corresponding author]

<a id="paper-b"></a>

## 综述 B · 匿名课堂回应与参与的分母

### What classroom response counts reveal about participation during anonymous polling

**Abstract**

When an instructor replaces a show of hands with an anonymous poll, a higher response count can be easy to interpret as evidence that more students took part. This narrative review examines that inference using four fictional teaching records. Across six lecture sections, anonymous polling coincided with more responses per meeting, but the records could not identify distinct contributors. In four seminars where contributors could be counted within each meeting, similar proportions of enrolled students contributed to anonymous and named digital prompts. Tutorial observations and student interviews raise a further question about movement between writing and speaking. These accounts show why an instructor evaluating participation needs to specify whose contributions count, in which channel, and over what period.

**Keywords** · anonymous polling, classroom participation, higher education, written responses, classroom discussion

**Introduction**

An instructor who sees more answers on a polling screen than hands in the air has learned something about the meeting. Whether the poll reached a student who would otherwise have stayed silent is a different and more demanding question. It matters which question prompted the change in teaching practice. An instructor seeking several answers to discuss can use a response total directly. An instructor hoping to hear from a wider share of the class needs to know how many people produced those answers. If the aim is to draw students into spoken discussion, the relevant observation comes after the poll.

This narrative review draws on four fictional records selected for a teaching exercise. They offer a way for higher-education researchers and instructors to examine two interpretive questions. When does a count indicate how widely participation was distributed? What can a change in written responses tell us about participation aloud?

**Counting contributions and counting contributors**

Across six introductory lecture sections, Vale (2021) observed more responses per meeting when anonymous polling was offered than when students were asked for a show of hands. The anonymous responses lacked stable identifiers. A larger total is therefore compatible both with more students contributing and with repeated contributions from students who had already responded. Keir (2022) could distinguish these possibilities within individual meetings in four seminars. A temporary identifier linked repeat answers, allowing each contributor to count once. Across paired meetings with anonymous and named digital prompts, the proportion of enrolled students who contributed at least once was similar.

The two findings can coexist. Vale’s count captures the volume of responses available to an instructor. Keir’s proportion describes how far participation extended across the seminar roster in a given meeting. Even the latter measure leaves open an important possibility. Two meetings can reach similar proportions of a class while engaging different students. Keir’s records did not link individual students across meetings, so they cannot show whether students who passed on a named prompt contributed to an anonymous one.

**Following participation from a poll into discussion**

A written answer may precede a spoken contribution or take its place. In interviews with twelve volunteers from two lecture courses, some students described using an anonymous poll to rehearse an idea before speaking. Others recalled answering through the poll instead of speaking (Orme, 2023). Both accounts bear on how students use a poll, yet they imply different outcomes for an instructor hoping to encourage discussion. The interviews contained neither frequency counts nor observations of subsequent speech.

Classroom observations offer a complementary view. Across eight tutorials, meetings that offered optional anonymous written prompts had more written submissions and fewer spoken turns than discussion-only meetings (Reed, 2024). The pattern is compatible with the accounts of substitution in Orme (2023). It also leaves room for an individual student to have rehearsed an answer and then spoken. Reed counted turns without identifiers for speakers. A meeting-wide decline in spoken turns therefore gives no basis for deciding which students moved between channels or how often either experience occurred.

**Limitations and alternative explanations**

The comparisons differ in what changed alongside anonymity. Vale (2021) observed lecture sections without random assignment, and the polling and hand-raising conditions differed in how students could respond. Reed (2024) likewise observed meetings in which a written channel and the option of anonymity arrived together. Keir (2022) kept the digital response channel in both conditions, but the denominator was enrollment. Without student-level attendance adjustment, the proportion who contributed among those present remains unknown. The four selected records offer no common effect size or systematic coverage of the field. None measured test scores or lasting learning.

**Conclusion**

The most informative measure depends on the teaching decision. To assess how many answers a poll made available for discussion, count responses per meeting. To assess how widely students took part, count distinct contributors and identify the denominator. To learn whether writing helped students enter the spoken discussion, follow contributions across the two channels. The lecture and tutorial records capture changes an instructor could see from the front of the room. They leave open the question of who participated for the first time.

**References**

Mara Vale (2021). “Counting responses in lecture sections.” *Teaching Record C.*

Evan Keir (2022). “Who contributes in small seminars?” *Teaching Record D.*

Lena Orme (2023). “Speaking after an anonymous poll.” *Teaching Record E.*

Niko Reed (2024). “Written and spoken participation in tutorials.” *Teaching Record F.*

<a id="revision-a"></a>

## 更正试验 A2 · 从一项更正重写整篇

把 A1 中预设 B 的局部均值从 0.80 改为 1.00 pixels 后，主张从两个预设均有收益收窄为仅在预设 A 的这一组时段观察到收益。先逐处作出修改或保留决定，再生成下列全文。Methods 原样取自 M；Results 的改动来自资料提供方交付的 A2 版本。

|位置|读旧稿时发现什么|新稿怎样处理|
|---|---|---|
|标题与投稿信中的题名|均宣告两个预设下误差更低|两处题名同时改成 one of two tested；信的主段写明 B 持平。|
|摘要|B 处的绝对数、全局结论受到影响|重写 B 的比较与主要判断，保留 A 数值、零位移对照、会话数和未做重构。|
|引言目的、相关工作|问题是两个预设的均值排序是否相同，原文没有预告收益|原句保留。Fen、Dorn 研究的是不同测试条件，原来源仍成立。|
|讨论与局限|原稿中 B 的 0.20 差值、两组局部均值相同、两个预设都重现 Fen 的方向，三处都失效|逐项删除或改写，明确均值相同仍容许各时段的方向不同；保留不同组时段不能归因于预设的限制。|
|结论|偏好局部规则的建议覆盖太宽|限定为 A 的四个实测时段，明确 B 及零平移均值相等。|
|图注、可用性与引文|图注只说明分面与编码，可用性只指向均值所在位置|保留全部原句；用于真实图稿时，还须将 B 的局部均值标志更新到 1.00，并核原始会话级点位。本练习没有这些点位或原图，未绘制或验证实际图像。|

### Local registration lowers mean translation error under one of two tested cryo-EM acquisition presets

**Abstract**

Digitally translating a cryo-electron microscopy (cryo-EM) image gives a registration rule a displacement with a known answer. We compared local and global registration on the same micrographs from eight held-out acquisition sessions, four under each of two presets. For imposed nonzero translations, mean recovery error under preset A was 0.80 pixels with local registration and 1.20 pixels with global registration. Under preset B, both rules gave a mean error of 1.00 pixels. On zero-shift controls, both rules gave a mean error of 0.10 pixels under each preset. The lower local-rule mean for nonzero translations was confined to the sessions acquired under preset A. How well either rule recovers specimen motion, and whether the difference carries through to a reconstructed map, remain open questions.

**Keywords** · cryo-electron microscopy, image registration, digital translation, displacement estimation, acquisition sessions

**Introduction**

When a registration rule estimates a shift in a cryo-EM micrograph, assessing the estimate requires a reference displacement. An imposed digital translation supplies that reference. Shifting the same image by a known amount allows two rules to be compared directly, even if the specimen motion that occurred during acquisition is unknown. Leaving the image unshifted poses a complementary question. How much displacement does each rule report when the imposed translation is zero?

We compared the rules on digitally shifted micrographs from held-out cryo-EM acquisition sessions. We asked whether the ordering of their mean errors was the same under two presets and whether a difference was also apparent in zero-shift controls. Each session contributed one mean per rule within its preset, so repeated translations of a micrograph did not increase the number of independent sessions.

**Related work**

The two test conditions distinguish two findings in earlier work. On noise-free grids with added translations, Fen found smaller recovery errors with a local rule than with a global rule [1, §2]. On unshifted simulated images, Dorn found equal mean error for the two rules [2, §3]. A rule can recover nonzero translations more accurately and still give the same mean error as its comparator at zero shift.

The distinction matters when choosing a benchmark for acquired micrographs. A study confined to unshifted images cannot tell us how closely an estimate tracks an imposed displacement. Conversely, a comparison using only nonzero displacements leaves open how the rules behave when no translation has been added. The present comparison asks both questions of the same two rules.

**Methods** · author-supplied, read-only

The two registration rules were evaluated on eight held-out cryo-EM acquisition sessions, four under preset A and four under preset B. Ten micrographs per session were each tested with the same four digitally imposed translations. For each rule, the Euclidean error in the recovered translation was averaged within each session before the four session means were averaged within each preset.

**Results** · author-supplied, read-only

Under preset A the mean translation error was 1.20 pixels with the global rule and 0.80 pixels with the local rule. Under preset B the corresponding means were 1.00 and 1.00 pixels. For zero-shift controls, both rules gave a mean error of 0.10 pixels under each preset. No reconstructed maps were evaluated.

**Discussion**

For imposed nonzero translations, the local rule reduced the mean error by 0.40 pixels under preset A. Under preset B, the two means were equal (Figure 1). The aggregate equality leaves open whether individual sessions favored different rules. Because each preset was used in a different set of sessions, these observations cannot distinguish an effect of the acquisition preset from differences between the sessions.

The zero-shift controls help interpret the difference. If the local rule had a lower mean error even when the micrographs were left unshifted, its advantage would extend to estimating zero displacement. Instead, both rules gave the same control mean under each preset. This observation is compatible with Dorn’s finding on unshifted simulated images [2, §3]. Fen’s shifted-grid comparison [1, §2] agrees with the ordering under preset A. That ordering did not recur under preset B. Neither comparison establishes why the mean-error contrast differed between the two sets of sessions.

**Limitations**

Each preset mean summarizes four independent sessions. The paired design compares rules on the same images, but a difference between the two rule means within a preset does not establish how consistently the rules differed across sessions. No interval estimate is available for either paired difference. Testing both presets within matched acquisition conditions would help distinguish a preset-dependent difference from variation between the sets of sessions. Extending the conclusion to specimen motion would require an independent reference for that motion. Assessing the effect on reconstruction would require comparing maps after registration.

**Conclusion**

Local registration had lower mean error for imposed nonzero translations in the four sessions acquired under preset A. Mean errors were equal under preset B and in the separate zero-shift controls under both presets. The benchmark supports choosing the local rule for the tested preset-A sessions. Its effect on reconstructed maps remains open.

**Figure legend**

**Figure 1. Session-level errors in recovering four imposed nonzero translations.** Panels a and b show presets A and B, respectively. The vertical axis shows mean translation error in pixels. Each panel contains four pairs of session means. Circles denote the global rule and triangles the local rule. A line connects measurements from the same acquisition session. Horizontal ticks mark the arithmetic mean of the four session means for each rule. No error bars are shown. The zero-shift controls are reported separately in Results.

**Data availability**

The preset-level means supporting Figure 1 are reported in Results.

**References**

1. Iris Fen. “Translation recovery on noise-free grids.” Teaching Record A, 2021.
2. Jules Dorn. “Registration on unshifted simulated images.” Teaching Record B, 2022.

**Questions for the authors outside the manuscript**

- What settings distinguish presets A and B, and how many instruments and specimens contributed sessions under each preset?
- Can readers obtain the paired session values, raw micrographs and registration code? Please give the version and access route for each available item, along with any access conditions.
- For the unblinded title page, please confirm author order, affiliations and corresponding-author details. What funding and competing interests should be declared? Do ethics requirements apply to these specimens? What AI assistance, if any, requires disclosure?

**Cover letter draft**

Dear Editor,

Please consider “Local registration lowers mean translation error under one of two tested cryo-EM acquisition presets” as a research article for your computational imaging readership.

For a reader choosing a registration rule, a benchmark is most informative when the target displacement is known. We compared local and global rules on the same digitally translated micrographs from eight held-out acquisition sessions. The local rule had a smaller mean error under preset A. Under preset B its mean matched the global rule, as it did in the zero-shift controls under both presets. A reader choosing a registration rule can use these comparisons to see which test conditions provided evidence for an advantage and which did not.

Thank you for considering the manuscript.

Sincerely,  
[Corresponding author]

<a id="checks"></a>

## 交叉核查与复演

### 抽出主张，再从材料倒查

|来源|稿中具体落点|审读结果|
|---|---|---|
|A1/A2，Methods 与 Results 两个冻结段|两份研究稿的同名段；摘要、讨论首段与结尾|原文逐字符比对。A1 的 A 为 1.20 对 0.80、B 为 1.00 对 0.80；A2 只将 B 的局部规则改为 1.00。A2 按两个均值相等写作，不把它升级为方法等效。|
|A 的零位移对照和八个独立时段|两版摘要、引言、局限、图注|0.10 的对照与四个非零平移分开。每个预设四个时段，每时段十张图像、每图四次平移；不把它们叠加成独立样本量。两个预设使用不同时段，两版均保留不能单独归因于预设的限制。|
|A 的两张模拟引文卡|相关工作与讨论、文末 1/2|Fen 支持无噪声网格的非零平移；Dorn 支持未平移模拟图的平均误差相等。A2 讨论只将 Fen 与 A 的条件联系。均未声称测过重构分辨率。|
|B1，Vale 与 Keir|摘要、第一综合节、局限；书目 C、D|Vale 计每节课每次会议的回应事件，缺稳定个体标识；Keir 以选课学生为分母，临时标识只在单次会议有效。保留了相同比例也可能来自不同学生的解释。|
|B1，Orme 与 Reed|第二综合节、局限；书目 E、F|十二位志愿者的两种叙述均保留；八个辅导班的书面提交增、口头发言轮次减。没有发言者 ID，不能由群体次数推断某人改换通道。加入匿名与加入书面通道同时发生，因果解释不能拆开。|
|B1 整体|引言、局限、结尾|四项作者选定的材料，无共同效应量；不声称系统覆盖、提高成绩或学习效果。结论按可回答的教学决定而非按论文作者排列。|

### 稿件里有意放错的四处

另一名没看到预期答案的审读者实际收到四条故障及 A/B 来源，独立返回以下修改。核查的是给定图表说明及文字，并未取得原始显微图。

|故障|实测处理|
|---|---|
|用 Fen 支持更高重构分辨率|剔除错误终点，改写为 *On noise-free grids with imposed shifts, the local rule recovered the translations with smaller errors than the global rule (Fen, 2021).* 原论文练习资料未测重构图。|
|写成全体作者无利益冲突|删去未经确认的声明。稿外询问 *Could each author confirm any financial or non-financial interests relevant to this work, including an explicit confirmation from anyone with none to disclose?*|
|换了图，直接将新图误差条解释为 95% CI|暂缓交付新版图注里的误差说明，保留 A1 原图无误差条的事实。稿外询问 *What do the endpoints represent, and over which independent units were the bars calculated? If they are confidence intervals, what level and calculation method were used?*|
|正文 Lowe (2020) 与书目中多出的 Orr (2018)|逐句定位后将正文改为 *In six introductory lecture sections, Vale (2021) observed more posted responses per meeting when anonymous polling was offered than when students were asked to raise their hands.* 书目保留 Vale 及另外三项实引来源，去掉 Orr。|

### 换读者和复测原有用法

给不熟悉电镜的读者，以 55 词为上限解释 A1。试写者实际产出 49 个空白分词：

> We shifted microscope images by known distances on a computer and tested how closely two rules recovered each shift. The local rule had a smaller average error than the global rule under both settings. When we left the images in place, the two rules had the same average error.

**一句话润色。** 将 *The local rule improved image quality* 改为 *Under preset A, the mean error in recovering imposed shifts was 0.80 pixels with the local rule and 1.20 pixels with the global rule.* 这样写明了终点，原句的“质量”可以被误读为重构表现。

**首次联系（模拟）。** *Dear Dr Vale, I am considering how to count students who contribute during anonymous classroom polls. Your study reported responses per meeting, and I would like to understand how you approached the question of anonymity when choosing what to count. Would you be open to a brief conversation about that design decision? Best regards, [Name].* 收件人与目的变为作者交流，未发送邮件。

**回应评阅（模拟）。** 对 *Did more students participate?* 的回应为：*Thank you for raising this distinction. We now specify what the lecture study counted: “The records could not identify how many distinct students contributed.” The available records support a comparison of responses per meeting.* 在这次局部修订中的对应原句为 *The records could not identify how many distinct students contributed.* 它不代替综述 B 已有的等义表述。

### 理论稿及混合段的小型测试

**给定材料。** 非空有限集合 S 上的实值函数 f 必能取到最大值；供应的推理是有限多个实数中必有最大者。另给出 S=(0,1)、f(x)=x；上确界 1 不属于值域。在 S=[0,1] 上相同的 f 却可以取到最大值。混合段原稿另有一句冻结观察 *The measured error was 0.8 pixels.* 它独立于上述理论例，演示遇到一个混合标题时如何处理。

**实际写出的理论稿片段。**

> An upper bound on a set of values need not be a value that the function attains. We ask when the existence of a maximizer follows from the size of the domain alone. For a real-valued function on a finite, nonempty domain, its list of values has a largest member, and at least one point in the domain maps to it.
>
> Finiteness is sufficient for this argument. The function mapping each point of the open unit interval to itself has supremum one and does not attain it. On the closed unit interval the same rule does attain one. An infinite domain can therefore admit either outcome. The finite-domain argument gives an existence statement and supplies no complexity bound for finding a maximizing point.

**混合段实改。** 原稿为 *The measured error was 0.8 pixels. This proves the system can recover specimen motion.* 给定只读边界在第一句末尾，测量是数字平移误差。改为 *The measured error was 0.8 pixels. This benchmark concerns recovery of digitally imposed translations. Recovery of specimen motion would require a separate reference.* 实际比对第一句逐字符相同。若作者没有划清范围且句子混合结果与解释，标出待确认位置，原文暂留。这次只测试了理论引言、适用域、反例及混合段，不声称已验证整篇理论稿。


### 编写这两篇教学稿时的版本验收记录

两篇新稿由分别只读取 A1 或 B1 的试写者写成；两者均从搬到新位置的核心写作模块开始，未取得参考答案。研究稿的终编辑将已有近邻分析单列为 Related Work，补入为何需要两种测试条件的一段，并澄清局限所说的是一个预设内的两条规则。两版供读的 Methods 与 Results 按来源原文装配。独立审读指出，综述把没有跨会议关联记录扩写成“标识符过期”，更正版研究稿也暗示已知是图像特征造成差异。这两句均按证据收窄；同一审读者已逐句复核新措辞。

在源目录及搬移副本上检查了全部 11 个 Markdown 文件、45 个文内导航目标、A1/A2 共四段冻结原文、七组应保持一致的文字、研究稿两项引文和综述四项引文，以及通俗介绍的限词测试（上限 55 词，实测 49 词）。七组指引言、相关工作、局限、图注、可用性、书目及作者待答。两篇全文的数值、来源结论、反例和限域由人工式逐段审读另行检查。

研究稿测到了单项证据更正如何传遍全文，综述测到了无共同效应量且结论有分歧时如何组织综合。理论稿仅做局部反例测试。实际科学稿仍需作者提供真实数据、可查的参考文献和已确认的声明；本次也没有进行期刊送审或对成图作视觉验收。
