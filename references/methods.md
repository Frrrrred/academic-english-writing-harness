# Methods | 从研究记录写出同行能追踪的技术过程

若论文贡献是一套可执行的方法，读者读完这一节应能拿一个合适的新输入走一遍，在不同实现之间作出有依据的选择。若方法部分交代的是取材与解释，例如一项访谈研究，则沿材料的取得、选取和分析写到判断如何形成，只交代实际执行的步骤。技术稿若还包括实现与评估，可分别交代方法定义、实际实现与评估条件。取材型稿则追踪一份材料从取得到解释的过程。缺失且影响复核的细节留在稿外。

**写清动作还是记录。** 遇到缺项，先把原始记录的主语圈出来。日志说 *configuration not archived*，能写 *The archived configuration does not specify the stopping rule.* 若写 *We used no stopping rule*，就改变了实验事实。只有实验协议或作者笔记明确记载某项没有实施，才用 *We did not …*。若连证据状态都未说明，只交代已经确认的做法；缺项确实妨碍复现时在稿外给一个具体补件问题。

## 先写最容易复现错的一步

技术过程有输入和输出时，拿一个实际输入，写出它经历的第一步、改变状态的那一步、最后输出及其单位。回看源稿：若读者可能把推理阶段也写成更新参数，或把为估计而变换的数据当作最终输出，就在动作发生处交代“两份数据随后各去哪里”。重要对象尽早命名。把 *the resulting representation* 换成具体对象名，尤其当同一段同时有原图、掩膜和特征图。对已知操作，一句带出处的描述通常足够；把篇幅给同名实现也可能采取不同做法的分岔处。

**怎样写设计理由。** 从一个具体约束进入选择，再说明选择造成的可检查后果。*To allow adjacent windows to share a boundary, we stored each boundary once and indexed it from both windows.* 这句话可以凭实现记录成立。若要进一步写 *reduced memory use*，说明是结构上可推出的存储项数，还是量过的峰值内存。采用 *was designed to*、*requires*、*we measured* 中与证据相符的动词。

## 根据读者所需的表示安排顺序

| 来稿中的技术难点 | 段落怎么展开 | 哪种写法会误导 |
|---|---|---|
| 算法或优化 | 从要解的问题与可用信息起，按首次出现定义符号、索引和单位。用文字预告公式解决的局部问题，再说明一次迭代读取和更新什么。定理附近列出与该结论有关的前提。 | 把设计直觉写成保证；把训练目标或理论界写成测试结果。 |
| 模型架构 | 先跟踪一个样本经过共享主干时表示怎样变化，再用同一个输入参照说明各变体分别读哪路输出、怎样合并、交给哪个头。 | 逐层抄图注；图中省略的操作在正文也丢失；不同变体实际有不同训练协议却共享一个含糊的 *same setup*。 |
| 系统与数据库 | 沿一个请求或记录走实际执行路径，给出驻留状态、资源受限时触发的分支及恢复路径。在操作发生处解释实现取舍。 | 从模块名称清单推测执行次序；用端到端计时估算某一组件贡献。 |
| 基准或测量研究 | 先界定测试单位、任务、参照和指标，再说明不同实现经过哪个共同接口；在实验设置中交代尺度、停止条件或异常计费。 | 将同一数据的多个裁块、迭代或重复计时写成更多独立样本。 |
| 实证用户研究 | 从招募/选择单位进入任务与分配，说明谁在何时接触哪个条件、何为一个观测、如何汇总，记明预定与事后分析。 | 把完成者中的用时写成所有受试者的用时；仅凭事后解释推断操作机制。 |

公式前后的英文各要解决一个问题。例如，*For each incoming packet, let d be its delay in milliseconds and m the estimate carried over from the previous packet. We update m only after reporting the current residual d − m, so the packet being scored cannot alter its own reference.* 这里的次序决定输出。若已有伪代码完整描述循环，正文讲初始化、顺序或例外为何影响解释，引用行号即可；若写复杂度，标明变量、最坏/均摊条件、是否计入预处理。记号的下标、转置、量纲和一次调用返回什么都应能回到定义。读者需要结构图时，先用一条路径引导看图；图与文字给的操作应可互相核对。

## 将实验协议写在读者会查的地方

从独立单位写到划分和比较。说明同源样本如何分组、何时拟合变换、何处调参、何时才打开测试数据。选择参数的规则和实际取值分开，缺了后者就说明具体缺项。比较时点名被替换的部分以及确实共享的训练或资源预算；不同预算也可以报告，让读者知道比较回答了哪一个问题。说明重复的是人、任务、设备、种子还是回放，配对设计写明哪两项共用哪个单位。关于随机化、误差条、显卡版本、开源实现或注册方案的陈述只采用记录中能核实的内容。

共享设置可集中一次交代。后续小节用一句话指出相对基线改了什么；同一个名称在另一个任务中含义变化时，同时重申定义。系统评估尤其要说明预热/缓存状态、并发、计时范围、超时如何处理、固定的负载与变化的资源。将会改变读者复现选择的细节留正文，将完整配置、次要参数或推导放入实际存在的附录。对性能没有研究意义但会影响公平性的实现差异仍要交代。

## 同一份材料，方法段怎样改

**模拟研究记录。** 离线比较归档消息的两种检查方式。24 个文件，每个各运行两种方式；两者按文件中相同顺序、相同 16 条一组读取。旧版逐条检查；新版先算组内最小长度，若所有条目都至少 8 字节便跳过逐条长度检查，否则回到旧版的逐条检查。只计验证阶段，不计载入。记录含验证返回的错误 ID，不含峰值内存。这里比较的是两种实现的行为和验证耗时。

**粗稿。** *We propose a fast group-based validation framework. Each file was processed, and its performance was evaluated against a baseline.*

**改写。** *Both validators read the archived messages in file order, in groups of 16. The reference validator checked the length of each message individually. The group validator first computed the minimum length in a group. If the minimum was at least 8 bytes, all messages satisfied the length rule; otherwise, the validator checked the messages individually to identify the offending records.*

*We ran both validators on each of the 24 files and recorded their error IDs. We timed validation after loading each file, so the timing comparison covers the validation step and excludes file input.*

第一段先让两种实现站在同一输入上，用阈值和回退动作代替 *group-based*。第二段说明哪两个观测配成一对，以计时边界限定后续性能动词。*after loading* 只有记录确实分开计时时才可写。想看同一例的结果段、改变条件的读法和校核办法，转到[Results](results.md)。六篇原文的对应落点见[期刊案例](journal-methods-results.md)。

当同名指标可能有几种定义时，沿一条原始记录追踪实际实现的对象、分母及处理顺序。按组核对执行参数；省略一项通行步骤、改用替代参照或偏离默认值若会改变读者复做的结果，在相应步骤写清实际做法和触发条件。
