# 理论、史料与解释性论证

按段落的依据决定写法。一篇算法论文可以先给形式保证，再给经验比较。一篇历史论文可以用单份记录建立存在性，再用多份记录讨论传播。交接处用清楚的主语重置证据范围。

## 定义、命题、证明与后果

**写命题前。** 固定对象、定义域、符号、量词、例外和结论要约束的量。把直觉改成读者能验证的局部问题。必要时给一个满足条件的小例子，解释条件能排除什么。把“能构造”“存在”“对任一”“至少有一”“以某概率”读成不同的命题。

**组织证明。** 在陈述后用一句话预告关键变换。每一步点明被保留的性质和实际使用的假设。归纳写起点、归纳假设及推进，构造写选择顺序和为何不破坏之前的条件。两个构件共享位置时，要证明的是所需关系保存，不能擅自改成“以后不访问”。末步明确回到待证量。材料缺关键推导时，将空缺准确定位。可直接检验的简单推论可以展开，未经证明的推广不得冒充已证定理。

**写推论。** 前提在本例已给定就应用。前提未知，则把适用条件写进结论。前提不成立时，这份证明没有覆盖本例，命题真假另需论证。反例要核对它满足被反驳命题的全部前提。

<a id="quantifiers"></a>

### 量词次序在英文里也要看得见

先用下标写出“谁依赖谁”，再把英文还原成量词。*For each graph G in the class, there exists an ordering σ(G) …* 允许排序随图改变。*There exists an ordering that works for every graph in the class* 要求同一排序适用全类，前一命题既没证明它，也没排除它。

把可行、求出、保证三层分开。模拟材料只证明每张合格的图都有宽度不超过 k 的排序，启发式在某张合格图上得到 k+2。可写 *An ordering of width at most k exists for this graph, so the heuristic missed a feasible solution.* 结论依赖这张图满足定理前提、宽度口径相同且确知输出超界。若只是没有报告该图结果，不得当作失败。

### 模拟例 · 把不变量接回读者的选择

稿中问“重标度会不会改变入选名单”。有完整分数向量，所有条目同乘一个正数，入选前 k 名，平分沿用同一规则。

> For a common factor a > 0, sᵢ > sⱼ if and only if asᵢ > asⱼ. Equal scores also remain equal. With the same candidates and tie-breaking rule, the first k entries are therefore unchanged. The rescaling can change the reported scores without changing the shortlist.

最后两句给出用户关心的名单。若改成固定分数线，例子就不同。*A score of 0.4 falls below a cutoff of 0.5 but exceeds it after multiplication by two.* 有限精度、逐项变换或候选集合变化需要重新核对。算法输出不变尚未证明校准误差、延迟或其他终点改善。

**混合稿。** *The construction guarantees … under …* 后面换成 *In the benchmark …*。给出训练效果、估计误差、样本外表现各自的证据。如果一个指标在构造上不可能变化，例如只重排固定候选集合却测整个集合的覆盖，就直接解释不变的原因，再写排序前部指标可能改变的地方。

<a id="interpretation"></a>

## 史料、文本和概念

一段细读可从原词、位置或异文切入。交代哪个版本、谁记录、时间和用途。把值得解释的细节放在引文附近，随即说明它使哪种解释更可信。如果两个解释都能容纳同一细节，就找另一条有区别的线索。没有则写共同后果。概念迁移时先写原语境中的用法，再说明分析概念解释了哪些用例，又遮蔽了哪些差异。

模拟材料。初版和重印本均印有 *under review*，仅一册重印本在边上手写 *withdrawn*。批注人和日期不详。

> The printed notice still reads “under review” in both editions. One copy of the reprint bears the handwritten word “withdrawn” in the margin. The annotation revises the status given on that page for anyone consulting that copy. Neither the printed line nor the undated addition establishes when the office reached a decision.

这份材料不能证明批注者就是编者，也不能证明其他副本同步改过。 若新材料给出带日期的决定书，判断应从“副本上有改动”推进到决定书确认的事实。不要继续用旧的模糊句掩盖新发现。[选例](from-material-to-argument.md#case) · [新记录](from-material-to-argument.md#new-record)

## 质性结果与多来源判断

- **区分说话者和分析者。** *Participants described the desk as a place to ask for help* 需要相应陈述。*We interpret these accounts as …* 是作者解释。*Staff responded* 需要回应记录。把 *provided*, *ensured*, *in order to* 和 *led to* 逐个还原为有主语、有时点的命题。
- **给出能看见的分析过程。** 写受访者、材料产生情境、抽取与分析方法中有记录的部分。引语紧接分析，说明具体用词或行动怎样支持主题。译文保留犹疑、否定和说话者立场，区分原话、译文和转述。做过复核、双人编码或成员核对才可声称。
- **主动处理异例。** 若有人只在正式场合描述某行为，把主题缩到相关场景。引语不等于发生率。资料空白可能反映保存方式，不能直接当作事件未发生。逐项区分规则、申报、登记、受理、执行和结果。
- **区分互补与验证。** 同一对象在相应时点、用独立参照测同一目标，才可能验证代理。报告重叠范围和实际一致程度。另一结局可帮助解释，不能自动替代理测量背书。两个数据库有共同来源时不能据此推定样本完全相同或彼此独立。[代理与独立记录](from-material-to-argument.md#proxy)

当目标是提出概念区分或解释性主张，最后说明接受这个区分会改变哪一段材料的读法。若尚无依据分出胜负，明确写出在哪一点上两种解释作出不同预测，这本身可以是文章的贡献。
