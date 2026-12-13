# Discussion、局限与结论

<a id="discussion"></a>

## 先让读者得到答案

先合上结果表，回答引言里最重要的一问。再补回使判断站得住的最少观察。删掉数字后如果只剩 *These findings have important implications*，解释还没有写出来。每段推进一个判断，读者应能说出哪项证据使哪种解释更可信、哪项选择因此不同。只给了部分章节就按所给边界作答。

<a id="threads"></a>

## 同一问题在三处怎样前进

| 引言留下什么 | 结果回答到哪一步 | 讨论可以推进什么 |
|---|---|---|
| *X has yet to be linked to Y.* | 模型预测与现实测量在什么条件下吻合？ | *This links X to Y in …* 解释理论为何有现实意义。相同现象若符合多种模型，不能据对应关系认定机制。 |
| *whether X rises and whether it contributes to Y* | 哪些条件下相对何者升高？作用另有什么证据？ | 可以肯定分布，同时保留归因。*The excess was concentrated in A. Its contribution to Y remains unresolved.* 若其他位置未测，连“集中”也要撤回。 |
| *Y has been attributed mainly to X.* | 旧解释预言什么，哪一项观察与它相抵触？ | 精确挑战“主因”“唯一原因”或“必要条件”。再指出 X 怎样仍可能参与。[给反例加减数量](claim-language.md#challenge) |

**跨章核对。** 逐问读引言的谓语、结果的直接对照、讨论的答案和题名承诺。换了人群、时间或终点就点明。只在子集尝试补救，讨论也要写清[谁实际接受了操作](results.md#comparators)。能补救不代表已经识别故障的原因。已有正文锁定时只改授权部分。

**用两句话收束不完整的答案。** 模拟材料中，修订稿比初稿多了四处边注，作者身份和修改动机均无旁证。*The revised text contains four more marginal notes than the draft. The comparison tells us neither who added the notes nor why.* 此处否定的是两种推断。若另有署名证据，第二句就应肯定作者，只留下动机未决。[否定与并列](writing-principles.md#scope)

**六项回读。** 回答了哪一问？读者的哪项判断会改变？前作哪一部分仍然成立？动词力度与对象范围各自有据吗？主语和动词是否过远？局限究竟影响哪句解释？不把自检文字搬进论文。

<a id="mechanism"></a>

## 把观察写成有分寸的解释

承接[两种归档验证器](results.md#validator)的模拟记录。只量了整个验证阶段，程序规定一组内有短消息就要逐条检查。

- *The fallback caused the slowdown.* 缺少分项证据。
- *The results might possibly suggest some differences.* 丢掉已经明确的方向。

> Group validation reduced median validation time for files that met the length rule throughout but increased it for mixed files. A single short message triggers individual checks for the entire group. The preliminary scan may therefore add work without replacing those checks. Our timings cover the full validation step, so they cannot isolate the cost of the scan.

首句把 *median* 和两种情况放在一起，不能改成每个文件都如此。第二句的 *triggers* 来自程序定义，第三句的 *may* 限定解释，末句指出证据边界。分项计时重叠时仍须说明归因范围。

**再多走一步。** *A service that handles both file types would need to compare the validators on its own mix of files.* 这句话提出使用者真正需要的比较。两组中位数无法算出服务的总节时。

<a id="length"></a>

## 先决定哪里收笔

把每个拟写段落改成一个读者问题。若小标题换一个数据集名字就能复用，先将这些结果合写。回到 Results 末句，看看局部现象、误差来源和验证是否已经解释充分。

- **一个使用决定。** 先按两段试写。第一段点出旧判断缺哪种信息、新方法让哪项选择成为可能。第二段用最难处理的一例区分两种读法，给出相应行动便停。没有指定格式时，单一用途的短方法稿通常收在约 200–300 词。多环节汇到一个输出，可以再用一段指出误差如何传到终点。局限紧跟受影响的结论。不要为测试集、重复验证、组件、指标和软件另开段。
- **几个独立判断。** 从主要答案展开。写出原先同样说得通的解释、能使它们分开的预测和实际观察。再问换任务、对象或尺度后哪一项仍成立。若每段都排除一种误读或改变一个独立选择，尤其当论文在解释现象或提出理论时，可充分展开，不受短稿篇幅约束。缺少前作或验证资料时缩窄主张。
- **最后倒读。** 遮住每段，补全“没有这一段，读者会把……误当作……”。只需一句例外就能防止的误解，保留该句，删去整段铺垫。核查压缩有没有把模拟与实测、独立检验与参与建模的资料、逐项表现与汇总评价混在一起。若最后两段给出同一个行动，合到第一次说清的地方。

**检查压缩后的损失。** 读回各组最强的正反证据。删掉整段验证之后，能否用一个从句留下足以扭转推断的差异？模拟稿中模型总分提高，但同一来源的样本曾用于调参。*Scores rose from 72 to 81 on the development set. The revised model scored 65 at a new site.* 新地点若无旧模型对照，不能写成下降。若两组测量使用不同定义，分句写明或只作定性比较。

**模拟短例。** 两个档案库、三类字体都验证了同一种检索法。旧版逐库讲处理步骤，再逐类列误差。若主要选择是“哪些记录要送人工复核”，可以这样收束。

> The two catalogues agreed on most dates after transcription, allowing curators to concentrate on disputed entries. Agreement was less informative for entries copied from the same register.
>
> In one such series, both catalogues repeated a one-year error in the register. For these entries, checking a third transcription of that register would leave the error intact. An independently dated record would test the date itself.

若另一项实验显示校订日期还改变了事件先后次序，且这一变化关系到论文的历史解释，就另起一段推演。没有独立日期证据时，撤回已知错一年的断言。

## 长讨论如何让段落彼此需要

**先把相关证据放在一起。** 试写一句只有同时读过两组结果才写得出的判断。模拟资料中，两座车站增开闸口后排队都缩短了，但只有一站的乘客更早登车。*Queues shortened at both stations. Passengers boarded earlier only where the platform gate also opened earlier.* 这使读者看清改善局部指标与改变最终体验的距离。仅两站的对比不能证明开门时间是唯一原因。

**从解释走到选择。** 能把问题定位到哪一层？改这一层会同时影响什么，哪些代价只测了一部分？若一个问题在多处复现，说明为什么值得回到共用环节检查。不同验证标准给出相反排序时，写清每项标准回答哪一问。训练、选择和评价用过同一信息时，指出哪种错误可能同时通过多道检查，什么未用过的证据能区分它。

**让不同层次的证据在同一段相遇。** 模拟研究中，校准件显示采样更密，实物只有大特征更清楚。*Denser sampling made the large markings easier to read, yet the two closest lines on the test object still merged. Counting samples alone therefore overstates the detail a reader can distinguish.* 如果两者没有直接比较，分开报告，撤掉归因。若下文只重述校准过程，删去那一段。对于单一流程的短稿，一到数段可以讲完用途与边界，无须为各个组件分别写微型讨论。

**对照首尾。** 若每段都以“还需验证”结束，把相关缺口合成一项最能改变判断的检验。最后回收全篇的用途或认识。某项技术细节可以支持这句话，不能让最后一个子实验无故取代开篇的问题。

下列九种动作按研究取舍。必要时一段可完成数项。读下一段之前，问上一段留下了什么实质问题。

| 当前推断遇到的问题 | 接下来值得写什么 |
|---|---|
| 多份证据要合看 | 分清定位、区分机制和旁证。交代共享来源。*collectively* 后面的认识依赖哪两项证据？ |
| 与前人有分歧 | 先对齐对象、终点、取样、时段和分析。说出旧说成功之处、预期和违背预期的具体观察。 |
| 另一解释也成立 | 让两者作出不同预测，检查补偿或替代路径。没有区分证据就保留二者。 |
| 容易排除过头 | 一例足以反驳全称句。质疑主因还需说明主次按频率、幅度还是别的尺度定义。[反例](from-material-to-argument.md#counter) |
| 需要第二种模型 | 写明第一种模型的歧义、第二种改变和保留的前提以及合读的后果。[模型对读](from-material-to-argument.md#models) |
| 现象清楚而原因未决 | 直接陈述观察，再说前作提示的原因、本研究共享的条件及缺少的检验。 |
| 想推广到另一类对象 | 给出共同前提、可能改变答案的差异和独立依据。相似性只提供进一步研究的理由。 |
| 身份或归属有争议 | 分别推演。两种读法下均成立的结论明确写，依赖归属的判断另述。[归类](from-material-to-argument.md#classification) |
| 需要收束 | 回答初始问题，并保留会改变读者使用决定的条件。用途尚无依据可止于认识变化。 |

**理论改变在哪里。** 模拟模型明确预测同一对象的每次访问都等时。若逐次计时足以反驳它，可写 *The equal-latency prediction fails for consecutive visits. Allowing a visit to reuse earlier work would accommodate the shorter delay, although the traces do not identify what was reused.* 若预测约束的是总体均值，在样本点估计有别、差值区间仍包含零时，这种反驳就未必成立。区分逐次相同、均值相同和容许误差内相同。

<a id="limits"></a>

## 局限要改变一句具体的解释

给出受影响的判断、可能的影响方向和大小、仍然成立的部分，以及能解开歧义的比较。选择读者最可能误用的那一点。优势用同一标准，说明设计实际排除了哪种替代解释。

**不同限制各改哪句话。** 比较两组变化时，组内差异的两次检验没有回答两组变化是否不同。即使组间差估得很准，自选参加仍让归因成疑。即使确实存在行为变化，群体记录也未必揭示个人动机。先写出直接比较，依次指出真正影响建议的限制。不要用单句 *more research is needed* 代替这些判断。

**模拟段落。** 单中心随机比较将交互提示与分组训练一起引入，立即测验得分更高。教师仅在试用期估计过用时。

> The combined programme improved scores on the immediate test at this centre. Because we introduced prompts and group practice together, the comparison cannot isolate the contribution of either component. Instructors estimated similar workloads during the pilot, but we did not measure study time in the trial. We therefore cannot tell whether the higher scores came at the cost of additional practice time.

选择与问题相配的一步。若只问提示的额外作用，可以固定练习安排，比较有无提示。若问相互作用，需相应组合对照。*disentangle* 后面要有能区分的比较。干预后的用时可能是生效路径，不能自行调整掉。单中心、信息量有限、短随访分别关系到迁移、精度和持续时间。标准化是对策，实际减轻多少风险另需验证。

**能给界限时就算出来。** 100 人中有 80 人被观察，其中 48 人达标。完整记录者达标率 60%。其余全部未达标或全部达标时，整体为 48% 至 68%。真实比例相对 60% 可低 12 或高 8 个百分点。方向未定，无须填补缺失值。比较两组时还要检查组间差的范围。

**优势和边界连写。** *Both systems processed the same requests, ruling out differences in the request lists as an explanation for the timing gap. All requests came from one site.* 第二站点的数据配合同一硬件回放才能进一步检查负载差异。[合证与范围](claim-language.md#joint)

## 结论独立读

用对应的宾语收回引言的承诺。把已确立的联系和可能用途分别说清。不要新增结果、引文或前景。必要时写两个方向，例如 *The two validators returned identical error lists for all 24 files. Group validation had a lower median validation time for files that met the length rule throughout and a higher median time for mixed files.* 若正文已完成收束且稿约允许，无需再复制一节 Conclusion。
