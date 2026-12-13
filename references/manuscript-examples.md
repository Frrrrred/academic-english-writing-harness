# 完整论文示例：从研究材料到成稿

下列研究数据、文献和作者均为虚构。研究论文比较两种图像配准方法，叙述性综述讨论匿名课堂回应中的参与指标。两篇示例都列出写作所依据的材料。研究论文另附更正后的全文，可对照一项数值变动怎样影响标题、摘要、讨论、结论和投稿信。

[图像配准研究论文](#paper-a) · [课堂参与叙述性综述](#paper-b) · [数值更正后的研究论文](#revision-a) · [主张、引文与证据核对](#checks)

## 图像配准研究的依据

研究对象是施加在冷冻电镜显微图上的已知数字平移。两个预设各有四个独立采集时段，两种规则用于同一批图像。每个时段内的图像及其重复平移属于嵌套测量。材料给出按时段汇总的平均误差，未报告区间估计、检验统计量或不确定性模型。每个时段有 10 张显微图，独立生物样本数、预设的具体参数、仪器、重构分辨率及运行时间未给出。

**Methods 原文**

The two registration rules were evaluated on eight held-out cryo-EM acquisition sessions, four under preset A and four under preset B. Ten micrographs per session were each tested with the same four digitally imposed translations. For each rule, the Euclidean error in the recovered translation was averaged within each session before the four session means were averaged within each preset.

**Results 原文**

Under preset A the mean translation error was 1.20 pixels with the global rule and 0.80 pixels with the local rule. Under preset B the corresponding means were 1.00 and 0.80 pixels. For zero-shift controls, both rules gave a mean error of 0.10 pixels under each preset. No reconstructed maps were evaluated.

**图 1 的证据范围。** 图示说明涵盖四个非零平移。a、b 两个分面依次对应预设 A 和 B，纵轴为平均平移误差（pixels）。每个分面有四对采集时段均值，圆点表示全局规则，三角形表示局部规则，连线连接同一时段的测量；横向短线表示四个时段均值的算术平均。此版本没有误差条。零平移对照单列在 Results。现有材料给出图示说明和预设均值，未提供原图或逐时段点值。

**引文资料（虚构）。**

- Iris Fen (2021), “Translation recovery on noise-free grids,” §2. On noise-free grids with digitally added translations, the local rule yielded smaller errors than the global rule.
- Jules Dorn (2022), “Registration on unshifted simulated images,” §3. On unshifted simulated images, the two rules gave equal mean errors.

两项引文均未研究本例的采集预设、自然样本运动或重构分辨率。正文 Results 可供读者查到两个预设的均值。原始图像与代码的获取方式未知。作者姓名、单位、资助、利益冲突、伦理要求及 AI 使用披露均待确认。文后附一封面向计算成像编辑的投稿信示例。

## 课堂参与综述的文献依据

这篇面向高等教育研究者和教师的叙述性综述使用以下四项虚构研究。文献经过选取，未经系统检索。四项研究的观测单位和终点各异，没有共同效应量、个体出勤校正、成绩测量或长期学习结果。

- Mara Vale (2021), “Counting responses in lecture sections,” §§2–3. In six introductory lecture sections, posted responses per meeting were higher in meetings offering anonymous polling than in meetings requiring a show of hands. The sections were observed without random assignment. Anonymous responses lacked stable identifiers, so distinct contributors could not be counted.
- Evan Keir (2022), “Who contributes in small seminars?,” §3. In four seminars, similar proportions of enrolled students contributed at least once across paired meetings with anonymous and named digital prompts. A temporary identifier linked repeat responses within a meeting. Individual transitions across meetings were unrecorded.
- Lena Orme (2023), “Speaking after an anonymous poll,” §4. In interviews with twelve volunteers from two lecture courses, some described rehearsing an idea in an anonymous poll before speaking. Others described answering the poll in place of speaking. The interviews yielded neither frequency counts nor recorded speech outcomes.
- Niko Reed (2024), “Written and spoken participation in tutorials,” §2. Across eight observed tutorials, meetings offering optional anonymous written prompts had more written submissions and fewer spoken turns than discussion-only meetings. Speaker identifiers were unavailable, and the design could not distinguish the contribution of anonymity from that of adding a written channel.

## 研究数据更正

预设 B 的局部规则平均误差由 0.80 pixels 更正为 1.00 pixels。预设 A 的均值、零平移对照、Methods、图中符号和两项引文的证据范围均如前。更正后的 Results 原文如下。

> Under preset A the mean translation error was 1.20 pixels with the global rule and 0.80 pixels with the local rule. Under preset B the corresponding means were 1.00 and 1.00 pixels. For zero-shift controls, both rules gave a mean error of 0.10 pixels under each preset. No reconstructed maps were evaluated.

<a id="paper-a"></a>

## 研究论文示例 · 八个采集时段的位移恢复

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

**Methods**

The two registration rules were evaluated on eight held-out cryo-EM acquisition sessions, four under preset A and four under preset B. Ten micrographs per session were each tested with the same four digitally imposed translations. For each rule, the Euclidean error in the recovered translation was averaged within each session before the four session means were averaged within each preset.

**Results**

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

1. Fen I. Translation recovery on noise-free grids. 2021.
2. Dorn J. Registration on unshifted simulated images. 2022.

**Information to confirm before submission**

- What settings distinguish presets A and B, and how many instruments and specimens contributed sessions under each preset?
- Can readers obtain the paired session values, raw micrographs and registration code? Please give the version and access route for each available item, along with any access conditions.
- For the unblinded title page, please confirm author order, affiliations and corresponding-author details. What funding and competing interests should be declared? Do ethics requirements apply to these specimens? What AI assistance, if any, requires disclosure?

**Cover letter**

Dear Editor,

Please consider “Lower mean error with local registration for digitally shifted cryo-EM micrographs under two acquisition presets” as a research article for your computational imaging readership.

For a reader choosing a registration rule, a benchmark is most informative when the target displacement is known. We compared local and global rules on the same digitally translated micrographs from eight held-out acquisition sessions. The local rule had a smaller mean error under both tested presets, while the two rules returned the same mean error on unshifted controls. Reporting these comparisons together identifies the task on which the rules differed and gives readers a basis for judging whether that task matches their own imaging problem.

Thank you for considering the manuscript.

Sincerely,
[Corresponding author]

<a id="paper-b"></a>

## 叙述性综述示例 · 匿名课堂回应与参与的分母

### What classroom response counts reveal about participation during anonymous polling

**Abstract**

When an instructor replaces a show of hands with an anonymous poll, a higher response count can be easy to interpret as evidence that more students took part. This narrative review examines that inference using four fictional studies of classroom participation. Across six lecture sections, anonymous polling coincided with more responses per meeting, but the records could not identify distinct contributors. In four seminars where contributors could be counted within each meeting, similar proportions of enrolled students contributed to anonymous and named digital prompts. Tutorial observations and student interviews raise a further question about movement between writing and speaking. These accounts show why an instructor evaluating participation needs to specify whose contributions count, in which channel, and over what period.

**Keywords** · anonymous polling, classroom participation, higher education, written responses, classroom discussion

**Introduction**

An instructor who sees more answers on a polling screen than hands in the air has learned something about the meeting. Whether the poll reached a student who would otherwise have stayed silent is a different and more demanding question. It matters which question prompted the change in teaching practice. An instructor seeking several answers to discuss can use a response total directly. An instructor hoping to hear from a wider share of the class needs to know how many people produced those answers. If the aim is to draw students into spoken discussion, the relevant observation comes after the poll.

The four fictional studies considered here use three different sources of evidence: response counts, counts of distinct contributors and students’ accounts of participation. We examine two questions. When does a count indicate how widely participation was distributed? What can a change in written responses tell us about participation aloud?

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

Mara Vale (2021). “Counting responses in lecture sections.”

Evan Keir (2022). “Who contributes in small seminars?”

Lena Orme (2023). “Speaking after an anonymous poll.”

Niko Reed (2024). “Written and spoken participation in tutorials.”

<a id="revision-a"></a>

## 更正后的研究论文 · 下调结论的适用范围

预设 B 的局部规则平均误差从 0.80 变为 1.00 pixels，与全局规则的均值相等。非零平移下的均值优势因此只见于预设 A 的四个采集时段。下表给出这项更正影响的文字以及仍有证据支持的段落。

|位置|原稿的依据|更正后的表述|
|---|---|---|
|标题与投稿信|两处题名都报告局部规则在两个预设下误差较低。|两处题名改用 *one of two tested*。投稿信另写明预设 B 的两条规则均值相等。|
|摘要|原稿给出 B 下 0.80 对 1.00 pixels，并把局部规则的优势概括为两个预设。|两条规则在 B 下均为 1.00 pixels。A 的数值、零平移结果、采集时段数和重构评估的范围如前。|
|引言与相关工作|引言提出两个预设的误差排序是否一致。Fen 和 Dorn 研究的条件各异。|研究问题仍然成立，两项文献的原始结论也适用。|
|讨论与局限|原稿称 B 下的差值为 0.20 pixels，两组局部均值相同，两个预设均呈现 Fen 观察到的方向。|三处判断均需更新。B 下的均值相等，个别时段的误差方向仍未知；两个预设分别用于不同时段，仍不能把差异单独归因于预设。|
|结论|原稿对两组时段均倾向采用局部规则。|将依据限定于 A 的四个时段，说明 B 以及零平移对照中的均值相等。|
|图注、数据可用性与引文|图注解释分面和符号，数据可用性说明指向 Results，引文对应既有文献。|这些文字仍与证据相符。核对成图时，B 下局部规则的均值标记应位于 1.00 pixels，并应与四个时段的原始点值复算一致。本例只提供图示说明，点位和原图均不可核验。|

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

**Methods**

The two registration rules were evaluated on eight held-out cryo-EM acquisition sessions, four under preset A and four under preset B. Ten micrographs per session were each tested with the same four digitally imposed translations. For each rule, the Euclidean error in the recovered translation was averaged within each session before the four session means were averaged within each preset.

**Results**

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

1. Fen I. Translation recovery on noise-free grids. 2021.
2. Dorn J. Registration on unshifted simulated images. 2022.

**Information to confirm before submission**

- What settings distinguish presets A and B, and how many instruments and specimens contributed sessions under each preset?
- Can readers obtain the paired session values, raw micrographs and registration code? Please give the version and access route for each available item, along with any access conditions.
- For the unblinded title page, please confirm author order, affiliations and corresponding-author details. What funding and competing interests should be declared? Do ethics requirements apply to these specimens? What AI assistance, if any, requires disclosure?

**Cover letter**

Dear Editor,

Please consider “Local registration lowers mean translation error under one of two tested cryo-EM acquisition presets” as a research article for your computational imaging readership.

For a reader choosing a registration rule, a benchmark is most informative when the target displacement is known. We compared local and global rules on the same digitally translated micrographs from eight held-out acquisition sessions. The local rule had a smaller mean error under preset A. Under preset B its mean matched the global rule, as it did in the zero-shift controls under both presets. A reader choosing a registration rule can use these comparisons to see which test conditions provided evidence for an advantage and which did not.

Thank you for considering the manuscript.

Sincerely,
[Corresponding author]

<a id="checks"></a>

## 主张、引文与证据核对

### 从正文返回测量和来源

|依据|正文位置|可以复核的判断|
|---|---|---|
|配准研究的 Methods 与两版 Results|摘要、讨论、结论和投稿信|用全局均值减去局部均值。预设 A 的差值始终为 1.20 − 0.80 = 0.40 pixels。预设 B 的差值从 1.00 − 0.80 = 0.20 pixels 变为 1.00 − 1.00 = 0.00 pixels。均值相等不能建立两种方法等效。|
|零平移对照与采集设计|两版摘要、引言、局限和图注|两种规则在各预设下的零平移误差均为 0.10 pixels，图中另示四个非零平移。每个预设有四个独立时段，每时段十张图像，每张图像四次平移。核对样本量时只计独立时段。两个预设对应不同组时段，无法单独估计预设效应。|
|Fen 与 Dorn|相关工作、讨论和书目|Fen 支持无噪声网格上非零平移的比较；Dorn 支持未平移模拟图上平均误差相等。更正后，仅预设 A 的方向仍与 Fen 一致。两项文献均未报告重构分辨率。|
|Vale 与 Keir|摘要、第一节综合分析及局限|Vale 计每次课堂会议的回应事件，缺少稳定个体标识。Keir 以选课学生为分母，临时标识只关联同一会议内的回应。两场会议中相同的参与比例可以来自不同学生。|
|Orme 与 Reed|第二节综合分析及局限|核对十二位志愿者叙述中的两种经历，以及八个辅导班中书面提交增多、口头发言轮次减少的观察。群体次数无法识别哪个学生改换了通道，观察设计也无法单独估计匿名的作用。|
|课堂参与综述的四项来源|引言、局限和结论|检查各段落所用分母和观测终点。四项来源没有共同效应量，未测成绩或长期学习结果。结论分别回答回应量、参与面和发言通道的问题。|

### 四种常见错误及其修订

|原表述的问题|有证据支持的处理|
|---|---|
|用 Fen 支持更高的重构分辨率|改用与来源匹配的终点：*On noise-free grids with imposed shifts, the local rule recovered the translations with smaller errors than the global rule (Fen, 2021).* 该研究只比较平移误差。|
|在作者确认前写成全体作者无利益冲突|撤下该声明，向每位作者求证：*Could each author confirm any financial or non-financial interests relevant to this work, including an explicit confirmation from anyone with none to disclose?*|
|把新图上定义未知的误差条写作 95% CI|原图说明没有误差条。若替换后的图出现误差条，先询问：*What do the endpoints represent, and over which independent units were the bars calculated? If they are confidence intervals, what level and calculation method were used?* 据答复再定图注。|
|将 Vale 的观察误引为 Lowe (2020)，书目另列未引用的 Orr (2018)|核对原始记录，改为 *In six introductory lecture sections, Vale (2021) observed more posted responses per meeting when anonymous polling was offered than when students were asked to raise their hands.* 书目保留 Vale 及另外三项实引来源，删除 Orr。|

### 针对不同读者改写

**面向非电镜专业读者的摘要（更正前的数据）**

> We shifted microscope images by known distances on a computer and tested how closely two rules recovered each shift. The local rule had a smaller average error than the global rule under both settings. When we left the images in place, the two rules had the same average error.

**一句话润色。** 将 *The local rule improved image quality* 改为 *Under preset A, the mean error in recovering imposed shifts was 0.80 pixels with the local rule and 1.20 pixels with the global rule.* 这样写明了终点，原句的“质量”可以被误读为重构表现。

**向文献作者询问设计选择。** *Dear Dr Vale, I am considering how to count students who contribute during anonymous classroom polls. Your study reported responses per meeting, and I would like to understand how you approached the question of anonymity when choosing what to count. Would you be open to a brief conversation about that design decision? Best regards, [Name].*

**回应评阅意见。** 对 *Did more students participate?*，可以在回复中给出新增正文并指出计数单位：*Thank you for raising this distinction. We have added the following sentence: “The records could not identify how many distinct students contributed.” Our comparison therefore concerns the number of responses per meeting.*

### 理论论证与观测结果的适用范围

**命题与反例。** 非空有限集合 S 上的实值函数 f 必能取到最大值，因为有限多个实数中存在最大者。在 S=(0,1) 上，f(x)=x 的上确界为 1，却没有一点取到 1；在 S=[0,1] 上，同一函数在右端点取到最大值。

**理论稿示例**

> An upper bound on a set of values need not be a value that the function attains. We ask when the existence of a maximizer follows from the size of the domain alone. For a real-valued function on a finite, nonempty domain, its list of values has a largest member, and at least one point in the domain maps to it.
>
> Finiteness is sufficient for this argument. The function mapping each point of the open unit interval to itself has supremum one and does not attain it. On the closed unit interval the same rule does attain one. An infinite domain can therefore admit either outcome. The finite-domain argument gives an existence statement and supplies no complexity bound for finding a maximizing point.

**区分测量与解释。** 原稿写道：*The measured error was 0.8 pixels. This proves the system can recover specimen motion.* 第一句记录已知数字平移的测量结果，第二句将结论扩大到未经测量的样本运动。保留第一句的数值和措辞，可改为：*The measured error was 0.8 pixels. This benchmark concerns recovery of digitally imposed translations. Recovery of specimen motion would require a separate reference.* 若同一句同时包含作者要求保留的观察和需要修改的解释，先请作者确认可改范围。
