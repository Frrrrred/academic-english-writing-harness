# Methods · 从问题到可复核的做法

把“提出了什么”“实际运行了什么”“如何评估”分开。读者要能拿一个输入走到输出，也要能从结果表中的一格反查它如何产生。若方法是取材、解释或综合，追踪一份材料怎样被选入、处理和用于判断。

## 从最容易做错的一步写起

**界定任务。** 谁在什么时点能看见哪些信息，目标是什么，最后交付什么？先说明约束，再引入能解除它的设计。一个方法有目的、结构后果和实测效果三类句子。*We grouped requests to reduce overhead* 需要设计理由，*Each group uses one header* 需要实现事实，*Grouping reduced peak memory* 需要内存测量。不要让 *thereby* 偷换三者。

**跟一个对象走完全程。** 按读者理解所需顺序安排定义、状态、变换和输出，不必按开发时间写。分支处说明触发条件、替代动作和合流点。输入复制为两份时给两份命名，写明哪一份用于估计，哪一份形成交付物。图中省略而实现中存在的关键操作要在文中补齐。

**随后写比较。** 读者应能重建基线、共享设置、每组例外、终点和汇总方式。若这几项散落在不同位置，先在共有协议里说明稳定部分，局部实验只重述会改变比较的条件。区分作者定义、引用的已有方法和实际使用的版本。

**让读者能从结果中的一个数字倒走一次。** 写出原始单位、会改变入选集合的筛选、匹配或配对键、实际读出的量以及汇总口径。若原稿称 *matched by date*，问同日有多条记录时能否唯一配对。如果不能，交代真实的处理办法。未提供就在稿外指出缺少的配对依据，不自行替换分析。[两台记录器怎样对齐](manuscript-architecture.md#throughline)

## 按难点选写法

| 内容 | 段落里需要出现的推理 | 容易漏掉的条件 |
|---|---|---|
| 算法与优化 | 任务和参照式 → 旧式在哪一步受限 → 改了哪个量 → 一次迭代读写次序 → 输出 | 下标、量纲、初始化、停止规则，复杂度的变量、预处理、最坏或均摊口径。 |
| 网络与学习系统 | 同一样本如何经过共享部分 → 各变体读取、融合和输出什么 → 损失与参数更新 → 推理 | 输入尺寸和表示、训练可见信息、推理实际可用信息、阈值来自哪里。 |
| 系统与数据库 | 一个请求经过的状态和资源 → 何时触发分支 → 失败、超限或恢复后输出什么 | 工作负载、并发、预热、缓存状态、计时边界及计入的失败。 |
| 基准或仪器 | 观测单位 → 共同接口与参照 → 同名量的实际计算 → 不确定度来源 | 样本、裁块、帧、种子、重复读数与独立重复之间的关系。 |
| 干预、观察或访谈 | 谁被纳入和分配 → 何时接触何条件 → 怎样记录、转写、编码与分析 → 谁形成判断 | 分配与分析单位、流失、混杂、匿名及同意的确认范围，事前计划与事后探索。 |

### 让公式和伪代码各有作用

先用一句话说公式解决哪个局部问题，紧邻定义各量。模拟例子中，包到达时先算残差，随后才更新参照。

> To score each packet against the history available before it arrived, we computed its residual as rₜ = dₜ − mₜ₋₁, where dₜ is its delay in milliseconds and mₜ₋₁ is the previous delay estimate. We updated the estimate only after recording rₜ. The current packet therefore cannot change its own reference.

若给了伪代码，正文解释为什么这一次序重要。若未给出更新式或初始值且复现依赖它们，在稿外点名所缺。结论若依赖某不变量，在相应步骤给出为何保持，证明与经验表现分开。参见[理论论证](theory-and-interpretation.md)。

## 写出真实执行的协议

- **来源与划分。** 从原始对象写到最终分析对象，给版本、纳排、缺失处理、重叠和计数。若同一对象可产生多个样本，指出在生成派生样本之前还是之后划分，哪些变换在哪组数据上拟合。记录不清时避免声称无信息泄漏。
- **训练与选择。** 区分超参数选择规则、取值和确定时点。写明模型选择、早停、阈值、随机种子与重复层级中确有记录且影响解释的部分。指出测试数据何时参与。只有基线重复十次，不能把全部变体都写成十次。
- **比较与分析。** 说明共享和不同预算，点名对照到底是哪一版。配对时交代配对键。写出从原始读数到每一项汇总的顺序，效应方向、分母、区间或检验对应什么单位。若有偏离预设、异常处理或替代参照，写在产生影响的步骤。
- **缺记录。** 配置文件没有字段，不等于运行时未启用。正文先写确知方法。必要时在稿外问 *Which split determined the threshold used for Table 2?* 只有材料明确说明某步骤未实施才用 *We did not …*。不要为齐全而补写默认值、硬件、软件版本或伦理编号。

## 同一项实现怎样写成两个段落

模拟记录。24 个归档文件，每个文件按原序每 16 条一组。基线逐条核长度。新版取组内最小长度，达到 8 字节就跳过逐条判定，否则回退。记录错误 ID，仅计载入后的验证阶段。粗稿 *We propose a fast group-based validation framework and compare it with a baseline.* 没说读者究竟该实现什么。

> Both validators read the archived messages in file order, in groups of 16. The reference validator checked each message against an eight-byte minimum. The group validator first found the shortest message in each group. If that message was at least eight bytes long, the entire group met the length requirement. Otherwise, the validator checked individual messages to identify those that fell below the minimum.
>
> We ran both validators on each of the 24 files and compared the lists of error IDs file by file. We timed validation after loading each file, excluding file input from the comparison.

首段给出跳过检查的理由和回退动作。次段把比较对象和计时范围钉在实际协议上。读者还不能据此预言哪种输入更快。接读[同一记录的结果](results.md#validator)和[六篇期刊原文中的处理](journal-methods-results.md)。
