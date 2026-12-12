Shamir 同态电子投票系统（成员 A：密码学模块）

1. 项目简介

本项目是“AI 异常投票模式检测的 Shamir 同态电子投票框架”的密码学核心模块，主要负责 Shamir 门限秘密共享、同态加法计票、多候选人向量编码和性能测试。

通过 Shamir 秘密共享，将投票数据拆分为多个份额，由多个计票受托人分别保存；计票时对份额进行同态加法，最后由达到门限数量的受托人共同重构最终统计结果。

2. 项目目录结构

Shamir_Voting_A/
├── crypto/
│   ├── __init__.py
│   ├── core.py
│   ├── field.py
│   ├── shamir.py
│   ├── tally.py
│   └── vector_codec.py
├── tests/
│   ├── test_crypto.py
│   └── test_core_interface.py
├── bench/
│   └── benchmark.py
├── docs/
│   └── benchmark.md
├── main.py
├── README.md
└── .gitignore

3. 成员 A 负责内容

* Shamir(t,n) 门限秘密共享与秘密重构。
* 基于拉格朗日插值的秘密恢复。
* Shamir 份额同态加法。
* 多候选人投票向量编码与解码。
* 统一密码学核心接口 crypto/core.py。
* 传统逐候选人方案与向量编码方案的性能对比。
* 密码学模块功能测试与实验记录。

4. 核心参数

参数	默认值	含义
T	3	Shamir 秘密重构门限
N	5	计票受托人数量
K	4	候选人数量
B	100000	向量编码基数
p	2^127-1	有限域模数

参数约束：

* 1 ≤ T ≤ N
* 编码基数 B 应大于最大可能的单个候选人总票数。
* B^K < p，避免编码范围超出有限域。
* 秘密份额横坐标使用 1..N。

5. 核心接口

统一接口位于 crypto/core.py，函数签名遵循 interface.md 的冻结约定。

setup(t, n, k, B) -> PublicParams
split(secret, t, n, p) -> list[Share]
add_shares(a, b, p) -> Share
reconstruct(shares, t, p) -> int
encode_vector(vec, B) -> int
decode_vector(total, B, k) -> list[int]

其中：

* setup()：初始化公共参数。
* split()：生成 Shamir 秘密份额。
* add_shares()：对相同横坐标的份额执行同态加法。
* reconstruct()：使用达到门限数量的份额恢复秘密。
* encode_vector()：将多候选人投票向量编码为整数。
* decode_vector()：将累计编码值恢复为各候选人的票数。

6. 运行与测试

建议在项目根目录打开终端运行。

6.1 运行核心模块

python -m crypto.core

6.2 运行单元测试

python -m unittest discover -s tests -v

6.3 运行性能测试

python -m bench.benchmark

7. 当前测试结果

7.1 单元测试

当前核心接口测试共 4 项：

* test_setup
* test_split_and_reconstruct
* test_add_shares
* test_vector_codec

已运行测试命令：

python -m unittest discover -s tests -v

当前测试结果：4 项测试全部通过。

7.2 性能测试

对比传统逐候选人秘密共享方案与向量编码方案：

选票数量	传统方案耗时	向量编码方案耗时	传统份额数	向量方案份额数
1000	0.040014 秒	0.012695 秒	20000	5000
10000	0.396630 秒	0.124078 秒	200000	50000

实验结果显示：

* 两种方案的计票结果一致。
* 向量编码方案的秘密份额数量减少 75%。
* 在本次测试环境下，向量编码方案运行时间更短。

具体实验记录见 docs/benchmark.md。

8. 与其他成员的接口关系

* 成员 A：负责 crypto/core.py 中密码学核心逻辑。
* 成员 B：负责 risk/engine.py 中的异常投票检测逻辑。
* 成员 C：负责后端、数据库、前端及系统集成。

各模块通过冻结的 interface.md 进行对接。未经三人确认，不修改公共接口签名和字段。

9. 当前完成情况与后续工作

成员 A 已完成密码学核心接口、向量编码、同态计票、单元测试和性能基准测试。

后续可继续完善份额完整性验证、协议安全分析，并配合成员 C 完成系统联调。

当前性能测试为密码学模块独立测试结果，不代表完整 Web 系统的端到端性能。