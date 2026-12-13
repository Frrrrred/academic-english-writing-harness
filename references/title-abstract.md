# 题名、摘要、关键词与亮点

<a id="abstract"></a>

## 摘要先写答案

先写出这项工作最值得被引用的一句英文。读者能指出研究对象、动作、决定性发现和成立范围吗？删掉宣传词之后，方法能做什么、读者现在知道了什么仍须清楚。

| 贡献来自 | 优先写进摘要的内容 |
|---|---|
| 方法与实测 | 输入怎样变成输出，关键操作替人免去哪一步。随后给基准、结果、代价或反转条件。两项都是贡献就都要保住。 |
| 发现或解释 | 旧预期、最能区分解释的观察、由此需要修订的判断。只能证明另一读法也成立时就写到这里。 |
| 理论和计算 | 定义域与假设、选择对象随什么变化、得到的保证。换主语报告算法怎样选择以及实测结果。[量词与构造](theory-and-interpretation.md#quantifiers) |
| 工具或资源 | 覆盖的对象和此前无法完成的具体查询。有实测再写准确性、规模、完整性或节时。 |
| 综述或观点 | 从哪批证据合得什么新认识，最强的异议在哪里，什么条件会改变判断。 |

### 宽读者如何进入专业问题

**试着只留一组对照。** 题名让读者想问什么？能改变答案的一组观察占主要篇幅。先删整项次要演示、前置步骤和重复的意义句，再压词。独立发现或能推翻直觉的例外有位置。若同一例能同时交代能力和边界，让它替代两个各说一半的例子。多环节方法先用一句写出从输入到最终测量的联系，主对照说明哪一步决定这个测量是否可信，余下验证留在 Results。

**用限定语装回科学信息。** 模拟材料中，重排后查询用时的中位数下降，第 99 百分位数却上升。*Reordering cut median search time from 80 to 50 ms but increased the 99th percentile from 1.2 to 1.6 s.* 两个动词共用操作，各带统计量、参照与单位。若第二项来自另一批负载，补回负载名称，不能靠一个 *but* 暗示同组比较。读完摘要，读者能指出哪一个结果决定题名，哪一个限制它吗？

跨领域共同背景 → 相邻领域需要的细节 → 明确未知 → 直接作答 → 相对旧认识的增量 → 更广意义 → 有依据的前景。按读者删并或调序。专业摘要可以从约束、争议或任务直入。结构式摘要按目标栏目分配设计、分母、估计、不确定性与结论。单段稿拿掉栏目名后，因果、比较和转折也应读得出来。

*Here we show* 后面要有答案。*depending on* 可能正是发现，*for certain classes of* 划定范围，*under … assumptions* 保护定理前提，*especially for* 需要支持“尤其”的条件比较。*We anticipate* 后面是前景。压字先删引导语、重复背景、评价和展望，再缩次要细节。不要删掉使结论成立的半句话。

<a id="abstract-versions"></a>

## 从列出结果到写出发现

**换一次分组。** 试按研究对象和限制条件各写一个结论。能解释共同点、指出反转或改变选择的分法优先。资源覆盖本身是贡献时保留成员。[两种分组](from-material-to-argument.md#group)

**用一句对照换掉三句清单。** 模拟条件下两种方法都能处理短录音，只有分段法能在内存上限内处理整场访谈。*On short clips, error rates were 4.1% for the segmenter and 4.3% for the baseline. Only the segmenter transcribed the full interviews within the 8 GB memory limit.* 这两句各有一个比较。短录音的读数接近，仍不能自行推成等效。整场访谈少一个可比较的输出，即使能转录，也不能宣称准确率更高。核心若是转录质量，优先给两种方法都能处理的对照。

**保住不利的一半。** 得失分属不同指标时并排写，例如 *Merging overlapping detections raised recall from 72% to 81% but lowered precision from 94% to 83% on the same images.* 若测量对象不同，各带名词。分条件中位数无法给出总体节省量。两个速度可能分别衡量单个对象与相对运动，压缩时保留对应参照。[计量对象](argument-and-paragraphs.md#method-finding-boundary)

**让方法成为可辨认的动作。** 模拟材料。工具按词条保存首见卷号，查询只在该卷及以后查找。与从首卷顺序查相比，冷启动中位耗时从 12 s 降到 4 s，重复查询从 1 s 升到 2 s。两种策略在同一批查询上返回的条目相同。

> The index records the first volume in which each term appears, so a search can skip all earlier volumes. Compared with a scan from volume one, the index cut median search time from 12 to 4 s on cold starts but raised it from 1 to 2 s on repeat queries. Both searches returned the same entries for each query tested.

首句给构造与直接后果，末句只报告结果一致。若没有独立真值，不能承诺准确无误。若比较覆盖不全，收窄 *each*。不要从耗时差猜测代价出自哪个步骤。

**换读者。** 两个有人工标注的历史目录，字符片段与整词检索同一批人名。面向数字人文读者先写 *A reader may know a family name without knowing how a cataloguer transcribed it.* 给专业读者可压到下列两句。

> Across two historical catalogues, character sequences retrieved more annotated names than whole words did, at the cost of more false matches. The choice depends on whether readers can inspect the additional candidates.

未测核查时间就只说候选与误匹配。读到新稿前后差别时，先找共有事实、调序和增删的限定。新增理论或规模另找依据。[三组摘要原稿与发表版](version-comparisons.md#preprints)

<a id="coverage"></a>

## 多项研究怎样定题

先看作者有没有指定主研究。若几个研究各自回答总问题的一部分，先写一个所有研究都能支撑的主句，再考虑是否值得加入独有的条件或干预。遮住次要修饰语，逐项问“这项研究真的考察了题名所说的动作吗”。若主句只剩某一步干预，另外几项仅作背景，试把它们共同测的现象作主语，把干预放回摘要。反过来，若其他实验都是为验证一项新方法而设，就让这项方法领题。

模拟研究先在多个城市测量候车时间，再在一站更换时刻表，最后追踪节假日等待。若三组证据都显示偏远站点等待更久，题名可写 *Passengers wait longer at outlying stops across weekday and holiday services*. 若只在工作日有差异，把条件写回主句。如果唯一研究目标就是单站改表效果，应用该站的直接比较定题。

**主比较和演示不等重时。** 模拟研究中，自适应压缩比固定码率方案保留了更多噪声中的微弱音节。研究者另用一段录音演示说话人辨认。*Adaptive compression preserves faint syllables in noisy recordings* 让读者看清收益与条件。把 *and identifies speakers* 并入主句会混淆两项任务的证据。若辨认有独立、充分的比较，又是核心用途，就重新考虑两者的关系。

摘要和末段都要回到共同发现。用一次直接对照说明它怎样改变，避免让篇首、篇末全被同一项局部干预占据。百分数换成比值前须确认量纲、参照和舍入精度。若原文只给近似变化，保留近似，必要时只写方向。

## 题名与末句做不同的事

- **题名。** 选读者会检索的对象和区别性动词。取舍重要时让两个方向可见。*Character searches retrieve more names and more false matches in two historical catalogues.* 数字不足时可用描述性题名 *Character-based name retrieval in two historical catalogues*。问题式题名所问的关系必须实际研究过。
- **亮点。** 每条能单独成立。有一条且关键得失并存就同写。多条按方法、发现和适用条件分工，避免罗列动作。
- **末句。** 收束一项有后果的判断。若结果句已经给足答案，就在那里结束。省去可以原样移到别篇论文的结尾。
- **关键词、图文与通俗摘要。** 名称遵守领域规范和目标刊数量、重复要求。图文按实际图元引导阅读，通俗摘要从读者的困难和能采取的行动出发。

**把题名读成一项可以复算的主张。** 假设三次预测的有符号误差为 −4、−1、2。*Median error* 是 −1，*median absolute error* 是 2，*absolute value of the median error* 是 1。改掉一个词或换个词序，读者就会复算另一列。题名太短时可以改用不指明方向的主题题名，保留完整量名。摘要涉及不同样本时，各指标带回自己的比较对象。

**交稿前。** 单独读题名，再单读摘要。若一处暗示普遍受益、全局最优或确定机制而正文有反例，改最先误导读者的位置。按约定实际计词。计法不明时为连字符、数值和公式留余量。
