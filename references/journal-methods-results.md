# 六篇计算机期刊原文中的 Methods 与 Results

以下是对正文的独立转述。英文示范在[方法段](methods.md)与[结果段](results.md)，均使用明确标识的模拟材料。以下链接供回查，日常起草凭作者自己的证据即可。

### 从更新式到可比的实验行

Duchi、Hazan、Singer，*Adaptive Subgradient Methods for Online Learning and Stochastic Optimization*，JMLR 12，2121–2159，2011。§1.1（2122–2123 页）先给传统更新作参照，随即让历史梯度决定变换，再用高维矩阵开方代价引出式 (1) 的对角更新。读者在看到简化式之前已经知道简化了什么。§3 定理 5 与推论 6（2132 页）分别给更新和界所需的条件。§6.3（2143–2144 页）的图 5 与表 3 换了问题：训练中的累计错误、测试错误率、非零行比例要分开读。相同正则系数下两行可比较误差与稀疏性，另一基线在测试错误率上可以更低。借用此写法时，让简化前后的对象和实验行可对应；保证的对象仍是定理所述的量。[JMLR 全文](https://jmlr.org/papers/volume12/duchi11a/duchi11a.pdf)

### 用一个基线支撑一组局部实验

Raffel 等，*Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer*，JMLR 21，1–67，2020。§3.1 和表 1（11–14 页）把共享训练、模型选择和基线波动放在读者第一次需要处。估计基线运行间标准差的十次训练有自己的对象，不能顺势给每个变体安上十次重复。§3.3.4 与表 7（23–24 页）换一个局部问题，重申 15% 损坏率并改变连续片段的平均长度。长度 3 与独立损坏的比较中，SuperGLUE 提高，英德翻译 BLEU 略低。写到“多数任务”时，读者应能定位例外，以及两列实际度量的是什么。[JMLR 全文](https://www.jmlr.org/papers/volume21/20-074/20-074.pdf)

### 共享结构用一幅图，变体用不同的动词

Wang 等，*Deep High-Resolution Representation Learning for Visual Recognition*，IEEE TPAMI 43(10)，3349–3364，2021，DOI 10.1109/TPAMI.2020.2983686。此处页码按作者接收稿。§§3.1–3.3（3–4 页）从图 2 的共享并行流转到图 4 的三个输出头。同一输入参照让读者看到取一路输出、合并多路或再构造金字塔之间的区别。图 4(b) 的简图省略后续 1×1 卷积，文字会把操作补回；第三种头的名称按图 4(c) 和分段说明为 HRNetV2p，接收稿 §3.3 开头有异文。§7 表 12（11 页）让三种融合配置对齐两项任务；首末配置姿态 AP 由 70.8 到 73.4，分割 mIoU 由 74.8 到 76.4。融合次数和位置同时变动，归因要停在配置层面。[带期刊身份的作者接收稿](https://tanmingkui.github.io/files/publications/Deep_High.pdf)

### 先问求解得好不好，再问解是否符合真值

Szeliski 等，*A Comparative Study of Energy Minimization Methods for Markov Random Fields with Smoothness-Based Priors*，IEEE TPAMI 30(6)，1068–1080，2008，DOI 10.1109/TPAMI.2007.70844。§§2.1–2.3（1069–1070 页）以同一能量函数和统一接口固定问题，随后解释为何要按时间比较。§5 图 3 的曲线使用下界归一化能量，跨算法比较要对齐时间。§6 的表 1（1078 页）另用列内最低值归一化；Tsukuba 非遮挡区域的真值标注能量是该最低值的 125%，TRW-S 为 100%。同一张表中有 *ground truth*，也须看清单元格报告的是哪一种量。要声称输出更准确，需要能衡量任务质量的独立依据。[期刊全文](https://vision.middlebury.edu/MRF/pdf/MRF-PAMI.pdf)

### 从模拟中提出策略，再换一份证据讲部署

Rosenblum、Ousterhout，*The Design and Implementation of a Log-Structured File System*，ACM TOCS 10(1)，26–52，1992，DOI 10.1145/146941.146943。§3.5（38–40 页，图 5–7）先问旧策略为何在冷热数据并存时表现不佳，使“同样空闲的两个段值得同时清理吗”成为引出年龄与利用率评分的实际问题。把年龄作为稳定性的代理也形成了一个需检验的假设。§5.2（46–47 页，表 II）转到五个部署文件系统；例如 /user6 的磁盘使用率为 75%，清理时为空的段占已清理段的 69%，写成本为 1.4。逐项带回分母和证据环境，才能说清哪条是对策略的受控比较，哪条是部署表现。[期刊全文](https://www.cs.cmu.edu/~15712/papers/rosenblum92.pdf)

### 在工作负载不变量之内讨论内存策略

Kuiper 等，*Saving Private Hash Join*，PVLDB 18(8)，2748–2760，2025，DOI 10.14778/3742728.3742762。§4（2751–2752 页，图 2）从超出内存时的设计约束走到构建和探测路径。§7（2756 页）交代如何计时、多少次取中位数和超时的记法。§9（2757–2759 页，图 4）则先固定负载的总量与执行形状，再比较不同内侧关系大小下的策略。图中的 T 表示触发超时，不能据以计算精确加速比。写系统稿时，先让读者识别哪个负载因素在变，随后再写哪条实现曲线更快。[期刊全文](https://www.vldb.org/pvldb/vol18/p2748-kuiper.pdf)

前两篇分别把比较的可比条件放在公式附近和整套实验的共享基线里。最后两篇分别换证据环境和换工作负载形状。选哪种段落次序，取决于读者要辨别哪一处变化。
