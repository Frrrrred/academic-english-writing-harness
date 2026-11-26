# 逐章写作指南

按读者在每一站需要完成的判断取舍。下文以原创小例说明操作；真实写作替换为作者的记录。若稿约合并章节，合并相应功能，并在工作稿上标出保护区。

## 研究方法与结果

在观察、访谈或技术研究中，从记录新写或按作者要求局修，可读[Methods](methods.md)或[Results](results.md)。在 Algorithm / System Design 下先讲可复用的技术过程，在 Experimental Setup 下交代本次怎么检验；在合并的 Experiments / Evaluation 中可用一小段共享设置开篇，接着在每个问题下交代当次改变的条件和观察。原稿设有保护范围时按整稿入口处理。可对读[期刊实例](journal-methods-results.md)。

## 题名、摘要与短文案

**题名。** 先写不超过一句话的事实，再试三个中心：对象（方便领域索引）、问题（证据混合时保持开放）、回答（比较与边界都能容入时）。假设仅测两个旧字体的目录，按字符检索改善专名召回，误报增多。可选 *Searching historical catalogues by character sequence*；若发现比技术名称更重要，可选 *Character-based search retrieves more names in two historical catalogues*。比较须说明基线，若标题容不下，摘要首个结果句补足。从 *solves historical name retrieval* 中删掉任何无法对所有对象负责的词。短标题留区分性名词，关键词优先选读者会用来找此文且在正文有定义的术语。

**摘要。** 先确定哪一句能让读者认出本文贡献，再补理解这句话所需的背景、依据与限定。遇到比较研究，把比较对象、主要差异与适用条件写清。局限只在影响结论力度时进入短摘要。结构式按目标刊小标题分配相同功能。若字数紧张，先删研究史和次要细节，保留影响主张含义的假设、来源范围或分母。例：

> Readers searching a historical catalogue may know a surname without knowing how it was transcribed. We compared word- and character-based lookup against annotated name entries in two catalogues. Character-based lookup retrieved more of those entries and also returned more false matches. Its value therefore depends on whether the task allows a reader to inspect the extra candidates.

**按贡献选择摘要重心。** 算法或资源如果最有用的是多了一种能力，就把使用者、可执行的动作和产物写清。实测性能另报条件。命题型稿把“对什么对象，在什么假设下，能断言什么”写成主句；案例、运行速度和可能应用各有不同的证明义务。阐释型稿写出使判断成立的措辞、异文或痕迹。一处新辨认的文字即可构成发现；若材料确实支持不同读法，再说明哪条线索有区分力。叙述性综述能给出综合判断，即使资料无法合并成一个数值。需要挑选句序时，对读[三组真实摘要的不同取舍](version-comparisons.md)。

若现有摘要逐项点名数据集、应用或场景，先[给相同材料拟两种分组和两句段首](from-material-to-argument.md#group)，再压缩词数。资源目录、复现实验与旨在强调边界的研究，对保留全名单有不同需要。

**用一句话测试删减。** 请未读正文的人只看摘要复述“此前能做什么，本文多知道什么”。若只记得方法名，把回答前移。若把局部证据说成普遍规律，把限制贴到主发现上。若不认识术语，留出一句通俗定义。微管运动示例中的两个速度分别属于单一对象的运动和两个对象的相对运动；短到只能留下一个数字时先保证读者知道谁在动。选用[同一证据换读者](argument-and-paragraphs.md#readers)核对标题、短摘要和意义说明各自承担的功能。

**换读者要改信息而非只换词。** Highlights 可写 *Character-based lookup retrieved more annotated names in both catalogues.* 本例的通俗摘要可从读者遇到的困难入手。*A reader who knows a name can still miss the entry if its spelling has changed. Searching for shorter pieces of the name found more entries, but also gave the reader more false matches to check.* 本例的意义说明可以点明误报怎样影响检索者。图文摘要的配文应帮助读者找到支持主张的图中信息，例如手稿上一个改字的位置。若图中确有比较或阅读次序，再说明如何读，例如 *Read each row from the query spelling to the retrieved catalogue entries.* 只有图中确有对应内容才保留。

## Introduction、Background 与 Related Work

可先选[引言收束中的四种开场](argument-and-paragraphs.md#intro)。**第一段**给读者一个具体、熟悉且尚需作判断的情形。给出理解问题所需的背景。若问题承接已有办法，说明它已解决什么、哪里仍需判断。意义可以是使一项选择有据，也可以是辨明一个概念、年代或命题。末段可用问句、陈述目标或预告发现，选择取决于体裁。若不是第一篇，写出最接近研究停在哪里，通常比宣称 *first* 更有信息。

<a id="promises"></a>

**一段引言提出多个问题时，逐个写清谁能回答。** 一项研究可以同时提出出勤、睡眠和成绩三个问题。摘要或引言须说明哪个问题依据代理指标，哪个问题只覆盖子样本。给自己目的句里每个并列动词画线，分别回看开场为什么问、哪份记录支持回答、这些记录涉及哪些对象。作为动机提到的远端收益可以留作背景。[引言的问题与定位](writing-principles.md#introduction) · [论文问题与证据](writing-principles.md#argument) · [引言的开场与收束](writing-principles.md#openings)

设一项图例设计研究有 12 名读者的符号辨认记录，其中 5 人另有眼动记录。新版的错误总数较少，且有眼动记录的这 5 人合计注视图例的次数较少。没有用力程度的自评。初稿 *We ask whether the new legend improves identification, reduces visual effort and makes maps easier to use.* 后两项容易被误读为测过主观负担和整幅地图的使用。引言末段可收成 *We ask whether the twelve readers made fewer identification errors in total with the revised legend. For the five readers with eye-tracking records, we also ask whether the total number of fixations on the legend was lower with the revised version.* 仅在另有离开后再次注视的编码时，且材料支持相应比较时，才可把第二问改为 *whether the five readers made fewer return looks in total with the revised legend*。讨论再分别答 *The twelve readers made fewer errors in total with the revised legend. The five readers with eye-tracking data also made fewer fixations on the legend in total. These counts leave their perceived effort open.* 不将合计减少写成每人都受益。删掉眼动资料时，辨认问题和它的答案仍在；删去对主观负担的承诺，无须删去研究地图可读性的动机。

同一问题若有多份记录，先分清代理、独立参照、覆盖范围与另一项结局。见[代理测量如何检验](from-material-to-argument.md#proxy)。

**选择个案与前人关系。** 前人留给本文的空间可以是一种相邻解释、一个尚未覆盖的条件，也可以是对既有办法的正面扩展。先替前作写一句它真正做成的事，再写一句“若要回答我们的问题，还需要什么”。例如，若现有材料仅说明“旧目录可据书名找版本；本稿给有稳定题名的版本建立逐页勘误对应”，可写 *The catalogue locates editions by title. Linking errata to individual pages lets a reader find the correction that applies to a particular passage.* 这里无需宣称编目工作忽略了勘误。对于同名概念，若选择某作品或一组资料正是为了辨别两种读法，按[选个案的段落示范](from-material-to-argument.md#case)写出何种证据会让读者改变判断。理论稿加入第三种立场时也可追问：在前两种说法得出相同结论的哪个情形，第三种会给不同答案？若只是术语有别，保留定义而收窄创新主张。

**背景和预备定义。** 尝试删去一条定义：若读者依然能正确解释下一项主张，可移往正文稍后或脚注；若删去会混淆分母、术语或命题，则提前给出。理论稿先界定对象及适用域，再区分充分条件、必要条件与仅作说明的例子。假设只给出了有限集合上的结论，可写 *For finite collections, the stated bound follows from the supplied argument.* 若无限集合的反例已给，要说明它使哪一步失效。

**理论论文怎样把条件写得有意义。** 设作者给出了以下命题和证明：给定两个横坐标不同的实平面点，恰有一个仿射函数的图像通过两点。初稿 *Two observations are enough to recover the underlying function.* 暗含任意函数、恢复真实关系两个额外结论。可写 *Two observations at distinct inputs determine a unique affine interpolant.* 引言宜交代“在什么函数类中才谈得上唯一”，讨论则指出 *Uniqueness within the affine class does not establish that the measured relationship is affine.* 若横坐标相同、纵坐标不同，连单值函数都不能同时经过两点；若两点完全相同，又有无数个仿射插值。这类反例能使读者看懂为什么条件不能在润色时删去。只有条件而无反例材料时，说明证明依赖什么已足够。若作者保护证明正文，定位命题，保留证明原文。

**相关工作。** 先看前作之间有什么关系。追溯定义时可从原义写到修订；梳理并行传统时分别写清各自解决的问题；只有要比较效果时才需对齐对象、参照与终点。段首点明本段要建立的关系。一段引言只保留建立核心未知所必需的近邻；单列 Related Work 时应增加新的比较或解释。一条先行工作若已完整回答本文的问题，修改贡献描述。句型示例：*Both comparisons concern retrieval, but only one measures the fraction of annotated entries recovered. Their estimates therefore cannot establish which search returns fewer false matches.* 在真实稿将引文紧贴相应分句。一项前作可帮助界定对象，却未必能证明本文的优劣。例如同一首曲子的两个版本适合用于辨认改动，但两版无法代替实际演奏记录。作者若据已有材料选择某个样本、版本或比较组，把共享条件与尚未匹配的维度分开陈述。写成连续文献段可参照[综述一个分歧](argument-and-paragraphs.md#synthesis)。

<a id="intro-route"></a>

### 引言结尾的篇章路线、视角和记号

先问读者看下一节时会卡在哪一步。理论稿若先证明边界、再给反例，删去空泛的 *The following sections describe the analysis and discuss the results.* 改为 *We first establish when a ledger can be dated from its paper stock. We then examine reused sheets, for which the paper date provides only a lower bound on the entry date.* 读者知道第二步为何依赖第一步。短报告若问题和比较已交代，收在 *We compare the paper dates with dated entries in three ledgers* 就足够。只有“应如何选”正是本文主题、且理由在文中有据时，引言才预告建议，例如 *We argue for recording paper and entry dates separately wherever sheets were reused.* 适用条件或收益尚待讨论时，收在问题或目标。[引言的问题与定位](writing-principles.md#introduction)

视角要让读者能拿它判一次。与其写 *We take a network perspective*，不如写 *A town may be close to the port and still require two ferry crossings. We therefore compare routes by the number of transfers as well as by distance.* 用到记号时先给看得懂的定义，再给首次使用：*Let t count transfers along a route. Under our convention, a direct sailing has t = 0, so a change from sea to rail adds one transfer.* “上船是否算一次”是本稿约定。若全文只用一次，直接说 *a route with one transfer* 更短。把自定义符号同本领域读者已经熟悉的量区分开。[引言的问题与定位](writing-principles.md#introduction)

篇幅压缩先保住疑问的前提。面向跨领域读者可以用三句 *Distance is a poor guide to travel time where journeys require a change of vessel. Previous surveys mapped sailing distances. We ask whether transfer counts explain the remaining differences in journey time.* 读者若已熟知该文献，可压成 *Distance alone poorly predicts journey time on routes with transfers. We ask whether transfer counts explain the remaining variation.* 两版都保留提出这个问题所需的事实。时态跟随动作：*Surveys have mapped sailing distances since 1980* 表示累积至今，*We compared three routes in 2019* 报已经完成的比较，*Section 3 examines transfers* 指文中实际安排。在逐步展开证明的段落，*We will use this bound to distinguish two cases* 仅预告接下来读者将见的推理；尚未进行的实验不能写成本文发现。[引言的问题与定位](writing-principles.md#introduction)

## Discussion、局限、影响与结论

以下写法按本稿的论证需要选用。讨论可以止于已建立的答案及其含义。需要区分报告、解释和预测时，看[讨论里的三个谓语](argument-and-paragraphs.md#discussion)。

1. **回答。** 接回应答的问题，写出针对同一对象的答案。摘要给主发现；讨论首段补“这个发现改变了哪个原有判断”。最高值未必是主发现，跨条件的不一致有时更值得在首段写。
2. **解释及竞争解释。** 若材料留下实质性的解释分歧，写明待解释的观察、各解释及目前能区分它们的证据。接近反证的观察要具体定位。*The difference was confined to short queries. That pattern is consistent with spelling variation, although shorter queries also returned more candidates under both searches.* 无测量支持时，用“可检验的解释”标明地位。
   遇到反向证据，先用[推翻全称命题和削弱经验解释的两个英文例子](from-material-to-argument.md#counter)核对判断的力度。

3. **与文献对话。** 一段说清他人观察、设计或对象与本文的关系。比较维度不同时，先说明为何不宜把两者写成“成功复现”或“推翻”。两项结果相容也不等于验证机制。
4. **局限、有效性威胁与影响。** 选会改变结论的威胁。例如人工参考漏标会影响哪个指标、往哪个方向改变却还不能确定。外推需交代新增地区、设备、人群或文本会改变哪条前提。评价面向人的收益与负担时，指出承担负担的人、实施环节及未测的影响。若表中只列处理时间，可写 *The larger list may increase the work of checking matches. The table gives no separate time for manual checks.* 只有实验记录明确说明未单独计时，才可写 *We did not time those checks separately.* 不把潜在负担直接写成已观察到的伤害。
5. **下一步。** 若下一步会改变本文判断，说明它能解决的具体疑问。例如，两个解释对同一观察作出不同预测时，可以提出能区分它们的比较。语句可写 *Comparing queries of the same length but different spelling histories would separate the two accounts.* 如果目标刊要求独立结论，写足本稿的答案与必要边界；仅在论文提出行动时交代决定。有讨论而无需单列结论时，可在讨论末段收束。结论中首次出现的新结果或新文献应回到适当位置核实。

当讨论从一个模型转到另一个、或身份归属仍不确定时，见[比较模型的理由](from-material-to-argument.md#models)和[归类未决的共同结论](from-material-to-argument.md#classification)。

## 综述、观点与非标准结构

综述的组织取决于要合读文献得到什么。追踪概念可以按沿革排列，描述研究覆盖可以逐项指出材料在哪里充足或稀少；有可比结果或争议时，再按共同问题让多项来源互证。标明各项依据的可见范围。系统综述的检索、筛选和综合只据相应记录描述。若写作者只得到材料的一部分，就用手头记录作句子的主语，明确其能支持的判断；原研究团队掌握了什么，另需来源。写成面向读者的摘要时，往往直接说已知记录支持哪一项综合判断就足够。若必须说明缺失，标明是本次可核查的记录缺少该项。

合并多位作者的段落时，用[两个小节的末句与首句实改](from-material-to-argument.md#join)把交界处的终点、问题和证据对齐。小节顺序以读者已经知道什么来定。

**决定综述的宽窄。** 两个原可分开讨论的主题，合读后能让读者理解什么关系、变化或覆盖范围？如果新增的只是篇幅和读者人数，把次主题压成背景。只深入既有综述的一小部分，也要说清哪群读者会因此改变什么判断。可以先为综合图写一句图题，设想读者从中看到的关系，再反向核对小节是否都在解释这一关系。标题承诺比较两种解释时，两者都要有证据和篇幅。

**同一批材料如何改写体裁。** 以[乐谱校勘和演奏批注](argument-and-paragraphs.md#synthesis)为例，两类材料一起读，Review 可以解释两类证据分别能给哪些变化定年。Perspective 可以主张新版校勘本应区分印刷改动与使用者添注，随后讨论难以判定标记来源时如何处理这一主张。若中心句需要作者新校勘的一手材料才能成立，先考虑按原创研究撰写。对已发表研究作系统综合得到新估计则依系统综述或荟萃分析体裁。面向编辑的提案应用一幅拟作图和最近的近邻综述说明安排这些材料的理由。提案的格式、篇幅和联系渠道由目标刊规定。见[文体选择与编辑提案](writing-principles.md#genres)。

观点稿写清中心立场及其理由。若有实质异议，应公平处理；经验性主张说明哪些观察能检验它，规范性论点则说明它依赖的价值前提或权衡。理论论文依据给定前提、命题和反例写问题与贡献，不凭流畅叙述补全缺失证明。综合体裁如“结果与讨论”逐段作范围表；属于冻结观察的句子只引用定位。

<a id="review-preface"></a>

### 从综述前言反查提纲与篇幅

先让前言脱离标题、关键词栏和上一页图表单独成段。假设邻近综述已梳理城市测温仪器，本稿比较的是街树降温的证据。有多项配对研究在可比时段观察到相同路面在树荫下温度较低，行人实际热暴露只有一项短时测量。不要许诺比较两个终点的“总体效果”。可写：

> Street trees are often evaluated by how much they cool the surfaces beneath them. Across studies that matched surface type and observation time, shaded surfaces were cooler. These comparisons establish a surface temperature difference, while the single short study of pedestrian heat exposure leaves the daily exposure of people using those streets unresolved.

只看这一段能搜到 *street trees*、*surface*、*pedestrian heat exposure* 所指的主题，末句给出读者可以带走的判断。如果多项观察连测量时段也无法对齐，改写综合问题，说明为什么现有研究不能给出一致估计。刊例要求最多 200 词时按上限压缩；其他刊物按给定体例安排。[文体选择与编辑提案](writing-principles.md#genres)

提案把拟用摘要和提纲放在一起读。第一节用短段界定终点；有若干可比研究的核心节给足篇幅说明条件和分歧，可配一张比较表；单项短时研究适合留一小节解释其提供的线索。若摘要承诺已能概括行人的全天暴露，就要拿出对应研究，或收窄承诺。在提案中可以写 *We devote the central section to matched surface measurements. A shorter section asks what the single exposure study can establish.* 新近有论文发表只说明话题活跃。要说明为何现在能写这篇综述，还得说出几篇能放在一起回答什么、比邻近综述多哪一层。[文体选择与编辑提案](writing-principles.md#genres)

团队代表作回答“哪位作者对哪条关键判断有第一手经验”。给每个核心节配一件能查证的研究贡献，例如 *Rao designed the field calibration used in Study A. Lin compared exposure measures across sites in Study B.* 假设这两项与本综述直接相关，优先选它们；如果某篇高引论文研究的是另一种暴露，列为成名作也不能说明当前专长。代表作和贡献均须经作者确认；一位作者能与多节相关，篇数、职业阶段和分节署名各自另按实际要求处理。[文体选择与编辑提案](writing-principles.md#genres)

<a id="literature"></a>

**重要引文究竟承担哪一步。** 给每篇关键文献标出它在本段所支持的判断，例如“给出基准”“报告例外”“提出可检验解释”。若一句话同时说常规做法有效、特殊条件下失败，把支持这两件事的引文分别放到各自分句；几项研究独立支持同一窄判断时，保留合引更自然。由此能发现只在段末排了一列文献、却没有来源支持转折的情况。涉及批评前人时，应核对“在原作发表时读者已经能知道什么”。例如，若原文发表后才解封另一份账本，应写 *A ledger released later identifies a second purchaser.* 只有当原作者当时已能查到相应证据、且确实遗漏该项，才据实指明疏漏。若原文自己的表格和正文就有矛盾，可以直接指出具体位置。[文体选择与编辑提案](writing-principles.md#genres)

## 从不同来稿状态进入

- **一页研究笔记。** 从[工作表](manuscript-architecture.md)提炼一问一答，把来源缺口挂在相应句子旁。先交有依据的正文，待补问题放稿外。
- **半篇稿件。** 逆向概括每段一句，划掉同义重复的段落功能，判断必须补的前提再补。保留作者已有的有力措辞。
- **限字、改投或改读者。** 固定证据，改变术语起点、背景深度、文案侧重与格式。将两版并排校对对象、比较和限定；可用[整稿回读](manuscript-audit.md)检验。

### 有篇幅上限的独立结尾

先写本稿已经建立的判断，保留使它准确的条件。只给两句时，把第二句留给最影响读者理解的依据、含义或适用范围。例如，命题可以一句给出结论，一句指出使推导成立的前提；若本稿确实建议采取行动，就说明行动适用于谁。回读时检查读者脱离讨论能否看懂，并对成稿实际数句。
