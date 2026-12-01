---
marp: true
theme: gaia
title: 计算机系统结构
math: katex
paginate: true
---

# 第1章 计算机系统结构概述

<!-- _class: lead -->

**施展**
武汉光电国家研究中心 & 计算机学院
华中科技大学

---

## 学习目标

- 理解计算机系统、处理器和关键部件的发展过程及趋势
- 掌握计算机系统关键组成部件及通用架构
- 理解计算机系统结构定义及分类
- 掌握计算机量化评价方式和核心指标
- 掌握计算机系统设计原则并进行量化分析
- 理解计算机系统性能评价方法和工具


---

## 主要内容

- 1.1 计算机系统
- 1.2 计算机系统结构
- 1.3 计算机系统评价指标
- 1.4 计算机系统设计原则
- 1.5 计算机系统性能评价


---

<style scoped>
  section { font-size: 14px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 100.0%; }
  .w2 { flex: 0 0 36.5%; }
  .w3 { flex: 0 0 28.2%; }
  .w4 { flex: 0 0 32.2%; }
  .w5 { flex: 0 0 33.4%; }
  .w6 { flex: 0 0 33.9%; }
  .w7 { flex: 0 0 29.6%; }
  .cell img { max-height: 230px !important; }
</style>

## 1.1 计算机系统-无处不在的各种计算机

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>计算机广泛应用社会生活的方方面面</li><li style="margin-left:0.9em">微型计算装置、物联网设备、移动手机、便携式计算机、台式计算机、服务器、超级计算机和互联网数据中心</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w2">
<img src="images/ca-ch1/img-001-e81771de4047.jpg" alt="">
</div>
<div class="cell w3">
<img src="images/ca-ch1/img-000-e72045a6810c.jpg" alt="">
</div>
<div class="cell w4">
<img src="images/ca-ch1/img-002-8d410574cbdb.jpg" alt="">
</div>
</div>
<div class="grow">
<div class="cell w5">
<img src="images/ca-ch1/img-004-dbfd9e0fdfed.jpg" alt="">
</div>
<div class="cell w6">
<img src="images/ca-ch1/img-005-3a9bb34a2447.jpg" alt="">
</div>
<div class="cell w7">
<img src="images/ca-ch1/img-003-24dbb2664a0f.jpg" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.1 计算机起源和发展过程-核心动机

- 人类使用机械装置提高力量
- 人类使用机械装置提高速度
- 人类使用机械装置提高计算能力
  - 算得更快、记得更多
  - 提升信息处理能力

- 君子生非异也，善假于物
- -荀子《劝学》


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.1 现代计算机起源和发展过程-计算分类

- 机械计算
  - 算盘，根据口诀执行四则运算，无法自动执行
- 计算方式
  - 模拟计算（风洞、光学和量子计算等）
    - 利用特定物理过程通过输入/输出的映射模拟实现特定计算过程
  - 数字计算：通过数字表示方法进行通用数字计算
- 自动数字计算
  - 1822年提出的差分机（查尔斯·巴贝奇（Charles Babbage）
  - 1943年 电子数字计算机ENIAC（Electronic Numerical Integrator And Computer，电子数字积分计算机）
  - 通用数字计算机


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.1 现代计算机起源和发展过程-图灵机模型（理论模型）

- 图灵机模型-自动机械证明
  - 图灵工作的最初动机来源于数学家希尔伯特提出的“判定问题”形式化证明
    - 1930年，哥德尔《论数学原理及有关系统的形式不可判定命题》
    - 1936年，艾伦·图灵《论可计算数及其在判定问题中的应用》
  - 艾伦·麦席森·图灵为了形式化证明，提出了一种通用计算模型，也就是“图灵机”模型
    - 图灵机假设有一条无限长方格纸带，每个方格可以储存一个符号，纸带可以左右移动
    - 等价于定义一个有限状态机，定义状态及相应状态变迁操作，状态通过纸带位置和内容标识，操作就是移动纸带、读、写格子符号
    - 图灵证明任意复杂的计算都能按照图灵机模型，也就是可以通过执行特定机械操作实现指定计算任务，也就是把计算过程看成一系列机械操作，但控制操作的“有限状态机”依赖于所求解的问题
    - 作为一种抽象，图灵机模型并没有给出物理计算机具体实现方法


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 52.3%; }
  .w2 { flex: 0 0 46.2%; }
</style>

## 1.1.1 现代计算机起源和发展过程-冯·诺依曼计算机系统结构（工程模型）

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>冯·诺依曼计算机系统结构（工程模型）</li><li style="margin-left:0.9em">1946年冯·诺依曼在《电子计算机逻辑设计初探》和《关于离散变量自动计算机的草案》报告中提出了存储程序和程序控制的思想</li><li style="margin-left:0.9em">程序和运行程序所需要的数据以二进制的形式存放到存储器中（统一二进制表达）</li><li style="margin-left:0.9em">“存储程序”是将解题的步骤编制成程序，也就是指令流</li><li style="margin-left:0.9em">“程序控制”是计算机中的控制器逐条取出存储器中指令，结合计算机当前状态，控制各功能部件进行相应的操作，完成数据的加工处理</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch1/img-006-959f529e125d.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.1 现代计算机起源和发展过程-冯·诺依曼计算机系统结构（工程模型）

- 现代计算机发展驱动力
  - 计算机技术的高速发展离不开理论科学（软件）、 材料科学（器件）、工程科学（硬件）、应用需求（产业）的共同推动
- 处理器中的电子元件（晶体管）可以抽象为基本数字处理单元
- 计算机系统结构发展动力
  - 50 多年来，晶体管不断缩小，当前晶体管尺寸为纳米（ ns）规模，是十分精细的人工可制造及控制单元。可以认为晶体管是构建复杂计算芯片“城市”的基本“砖石”。随着“砖石”越来越小，而“城市”规模越来越大，芯片已经成为人类目前最精密、最宏伟的工程造物之一
  - 如何基于海量的极小、极简元件构造出庞大而复杂的计算机呢？如何不断扩展计算机的计算速度和能力的极限呢？如何把日益强劲的硬件转化为多样化功能应用呢？
  - 在这极小和极大之间，需要一套科学理论和工程方法来指导计算机宏伟“城市”的设计和建设，这就是计算机系统结构的原理、方法和技术的研究范畴。此外，计算机工程领域是深度产业化的，芯片、元件、系统可能都涉及很多学科和工业领域，因此也需要深刻理解计算机技术发展和产业之间深刻的相互作用关系


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.2 通用计算机系统结构

- 通用计算机结构，包括硬件和软件
  - 计算机硬件包括中央处理器（CPU）、主板、主存储器（内存）、外部存储器（外存）和各种I/O设备
  - 计算机软件采用操作系统管理各种硬件资源，提供抽象层支撑各种应用程序运行
  - 硬件是软件的物理载体，软件是硬件的功能扩展

![w:389](images/ca-ch1/img-007-3dc530625d0b.png)

- 华为鲲鹏服务器系统结构图


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.3 计算机系统类型-通用计算机的专业分化

- 桌面计算机（Desktop Computers）
- 服务器（Servers）
- 物联网/嵌入式计算机（Internet of Things/Embedded Computers）
- 个人移动装置(Personal Mobile Device)
- 集群/数据中心计算系统（Clusters/Warehouse-Scale Computers)

| 特性 | 个人移动设备 | 桌面计算机 | 服务器 | 计算机集群 | 嵌入式设备 |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 价格(元) | 500~10K | 500~30K | 10K~10M | 100K~1B | 10~100K |
| 处理器价格（元） | 100~1K | 500~5K | 1K~20K | 1K~20K | 0.1~100 |
| 关键系统设计目标 | 成本，能耗，性能，响应度 | 性价比，能耗，图形性能 | 吞吐率，可用性，扩展性，能耗 | 性价比，吞吐率，能耗负载成比例 | 成本，能耗，特定程序性能 |


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.4 处理器发展趋势-半导体工艺发展

- 半导体器件是集成电路的基石，是计算机硬件基础
  - 任何物理器件在时间和空间上都有物理限制，电子在器件间传输会消耗时间和能量
- 集成电路的制造工艺是用特征尺寸来衡量
  - 从1971年的10微米下降到2022年的 “4纳米”
  - 特征尺寸线性下降时，晶体管密度将平方上升
  - 晶体管性能的提高与特征尺寸的降低成线性关系


---

## 1.1.4 处理器发展趋势-摩尔定律

- 处理器中晶体管数量的指数级增涨
  - 高登·摩尔（Gordon Moore）提出，最初预测中，称晶体管密度会每年翻一番
  - 实际上晶体管数目每年大约增长40%~55%，或者说每18-24个月翻番
  - 2003年摩尔定律开始放缓，2016年实际增长率为摩尔定律预测的十分之一


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.4 处理器发展趋势-登纳德缩放定律

- 登纳德缩放定律
  - 晶体管密度增加，每个晶体管尺寸变小，相应能耗也会降低，每平方毫米硅芯片能耗几乎保持恒定
  - 登纳德缩放定律从 2004 年开始大幅放缓，2012 年左右接近失效
- 原因
  - 晶体管不再越小、越快、越节能
  - 处理器频率增加受限
  - 微处理器整体功率受限
- 结果
  - 整体而言处理器性能提升变慢，即每20年才能翻倍一次，而不是像1986年至2003年那样每1.5年性能翻番。为了保证集成电路的可靠性，电流和电压不能无限下降，也导致无法显著提高时钟频率
  - 单个处理器内开始包含高效能和高性能异构处理核


---

## 1.1.4 处理器发展趋势-处理器整体发展趋势

- 处理器近四十年整体发展
  - 第一阶段（1978年-1986年），单处理器年增长率大约为25%
  - 第二阶段（1986年到2003年），处理器器件和系统结构技术的共同发展促成了计算机性能年增长率提升到大约为52%
  - 第三阶段（2003年到2011年），单处理器年增长率下降到大约为23%
  - 第四阶段（2011年到2021年），性能年增长率从12%降到3.5%


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 1.1.4 处理器发展趋势-处理器整体发展趋势

- Intel Core i7 4 cores 4.2 GHz (boost 4.5 GHz)

- Intel Core i7 4 cores 4.0 GHz (boost 4.2 GHz)

- Intel Core i7 4 cores 4.0 GHz (boost 4.2 GHz)

- Intel Xeon 4 cores, 3.7 GH (boost to 4.1 GHz)

- Intel Xeon 4 cores, 3.6 GH (boost to 4.0 GHz)

- Intel Xeon 4 cores, 3.6 GH (boost to 4.0 GHz)

- Intel Xeon 4 cores, 3.3 GHz (boost to 3.6 GHz)

- Intel Core i7 4 cores, 3.4 GHz (boost to 3.8 GHz)

- Intel Xeon 4 cores, 3.3 GHz (boost to 3.6 GHz)

- Intel Xeon 6 cores, 3.3 GHz (boost to 3.6 GHz)

- Intel Core i7 Extreme 4 cores, 3.2 GHz (boost to 3.5 Ghz)

- 3.5%/year

- 12%/year

- Intel Core Duo Extreme 2 cores, 3.0 GHz

- 23%/year

- Intel Core 2 Extreme 2 cores, 2.9 GHz

- AMD Athlon 64, 2.8 GHz

- AMD Athlon, 2.6 GHz

- Intel Xeon EE 3.2 GHz

- Intel D850EMVR motherboard (3.06 GHz, Pentium 4 processor with Hyper-Threading Technology)

- 52%/year

- IBM Power4, 1.3 GHz

- Intel VC820 motherboard, 1.0 GHz Pentium III processor

- Professional Workstation XP1000, 667 MHz 21264A

- Digital AlphaServer 8400 6/575, 575 MHz, 21264

- AlphaServer 4000 5/600, 600MHz 21164

- Digital Alphastation 5/500, 500MHz

- Digital Alphastation 5/300, 300MHz

- Digital Alphastation 4/266, 266MHz

- IBM POWERstation 100, 150MHz

- Digital 3000 AXP/500, 150MHz

- HP 9000/750, 66 MHz

- IBM RS6000/540, 30MHz

- MIPS M2000, 25MHz

- MIPS M/120, 16.7MHz

- Sun-4/260, 16.7 MHz

- VAX 8700, 22 MHz

- 25%/year

- AX-11/780, 5 MHz


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.4 处理器发展趋势-Intel 微处理器发展

- Intel处理器发展过程

| 微处理器 | 16位地址/总线，微码 | 16位地址/总线，微码 | 5段流水，片上指令和数据缓存，浮点单元 | 2路超标量，64位总线 | 乱序3路超标量 | 乱序超流水，片上2级缓存 | 多核，乱序，4路片上缓存，turbo | 多核，大小核设计，turbo |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 产品 | Intel 80286 | Intel 80386 | Intel 80486 | Intel Pentium | Intel Pentium Pro | Intel <br>Pentium 4 | Intel Core i7 | Intel Core i9 - 12900K |
| 出货年度 | 1982 | 1985 | 1989 | 1993 | 1997 | 2001 | 2015 | 2021 |
| 芯片大小(mm2) | 47 | 43 | 81 | 90 | 308 | 217 | 122 | 208 |
| 晶体管数量 | 134K | 275K | 1.2M | 3.1M | 5.5M | 42M | 1750M | N/A |
| 处理器核数 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 16 |
| 引脚数 | 68 | 132 | 168 | 273 | 387 | 423 | 1400 | 1700 |
| 延迟(clocks) | 6 | 5 | 5 | 5 | 10 | 22 | 14 | 10 |
| 总线带宽(位) | 16 | 32 | 32 | 64 | 64 | 64 | 196 | 196 |
| 时钟(MHz) | 12.5 | 16 | 25 | 66 | 200 | 1500 | 4000 | 5200 |
| 每秒百万指令(MIPS) | 2 | 6 | 25 | 132 | 600 | 4500 | 64K | 100K |
| 延迟(ns) | 320 | 313 | 200 | 76 | 50 | 15 | 4 | 3 |


---

## 1.1.4 处理器发展趋势-处理器发展限制

- 基础元器件物理性能的提升速度在降低
- 芯片功率作用甚至比连线延迟还要重要
- 当前降低能耗和成本、提高性能的唯一途径是应用定制化


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.5 关键部件发展-动态随机存储器

- 动态随机存储器（ Dynamic Random Access Memory， DRAM）
  - 为处理器提供数据快速存储
  - DRAM 同样采用半导体工艺，也遵循摩尔定律
  - DRAM 容量增长速度随时间的变化（每2-4年翻一倍）
- 典型 DRAM 模块的特征

![w:704](images/ca-ch1/img-008-3bbf17e7f1d5.png)


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 1.1.5 关键部件发展-外部存储器

- 外部存储器，也称为外存，主要是用于持久化保存数据，即使掉电之后，数据也不会丢失
  - 闪存固态盘、非易失性内存
  - 磁盘一直是最主要的外存储器件，目前人类社会绝大多数数据仍存放在磁盘中
- 典型磁盘的属性

| 磁盘 | 3600RPM | 5400 RPM | 7200 RPM | 10,000 RPM | 15,000 RPM | 15,000 RPM | 15000 RPM |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 产品 | CDC WrenI94145-36 | SeagateST41600 | SeagateST15150 | SeagateST39102 | SeagateST373453 | SeagateST600MX0062 | Seagate ST900MP0126 |
| 出货年度 | 1983 | 1990 | 1994 | 1998 | 2003 | 2016 | 2021 |
| 容量(GB) | 0.03 | 1.4 | 4.3 | 9.1 | 73.4 | 600 | 900 |
| 介质尺寸(inch) | 5.25 | 5.25 | 3.5 | 3.0 | 2.5 | 2.5 | 2.5 |
| 接口 | ST-412 | SCSI | SCSI | SCSI | SCSI | SAS | SAS |
| 带宽(MB/s) | 0.6 | 4 | 9 | 24 | 86 | 250 | 300 |
| 延迟(μs) | 48.3 | 17.1 | 12.7 | 8.8 | 5.7 | 3.6 | 2 |


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.5 关键部件发展-网络器件

- 互连网络
  - 多个计算部件、计算机之间的互连方式
  - 网络器件的性能，尤其是带宽，获得了长足的进步，这也使得基于高速网络的计算机集群得以出现并发展
  - 带宽和延迟
  - 典型网络器件的特征

| 局域网 | 以太网 | 快速以太网 | Gb以太网 | 10 Gb以太网 | 100 Gb以太网 | 400 Gb以太网 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| IEEE标准 | 802.3 | 803.3u | 802.3ab | 802.3ac | 802.3ba | 802.3bs |
| 出货年度 | 1978 | 1995 | 1999 | 2003 | 2010 | 2017 |
| 带宽(MB/s) | 10 | 100 | 1000 | 10k | 100k | 400k |
| 延迟(μs) | 3000 | 500 | 340 | 190 | 100 | 60 |


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.1.5 关键部件发展-计算机内部器件的协同发展

- 带宽和延迟
  - 带宽可以通过多部件方式提升
  - 延迟较难提高

![w:534](images/ca-ch1/img-009-c980731d5865.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.2 计算机系统结构

- 计算机系统结构（Computer Architecture）和计算机体系结构具有相同的英文名
  - 狭义计算机系统结构通常特指计算机体系结构
  - 40年前计算机体系结构一般特指指令集体系架构（Instruction Set Architecture，ISA）
  - 计算机系统结构不再仅限于研究处理器，而是随着计算机类型、功能、形态、实现和应用方式多样化而不断拓展。计算机系统结构体现更一般的研究范畴
  - 处理器微架构（Microarchitecture），微架构用来特指处理器的硬件组织实现方式
- 钱学森定义“系统是由相互作用、相互依赖的若干组成部分结合而成的，具有特定功能的有机整体，而且这个有机整体又是它从属的更大系统的组成部分。”
- 计算机系统结构定义为：满足设计目标需求的计算机软硬部件的系统组织方式
- Patterson从功能和性能角度来，定义计算机系统结构为设计满足目标要求计算平台的科学和艺术
  - 更强调工程目标驱动
  - 我们强调计算机系统结构是构建计算机系统的组织方式，是全面考虑不同规模、不同功能层次的计算机系统设计中个体和整体的组织原则和形式


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 53.4%; }
  .w2 { flex: 0 0 45.0%; }
  .w3 { flex: 0 0 100.0%; }
  .w4 { flex: 0 0 100.0%; }
</style>

## 1.2.1 计算机系统结构定义-整体功能需求

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>如何组织海量晶体管实现应用功能</li><li style="margin-left:0.9em">基本物理单元是晶体管，计算机系统世界的“原子”或者“砖”，基于“原子”，最终实现处理器芯片。存在无限大的设计空间</li><li style="margin-left:0.9em">计算机系统结构通过分层、分模块设计方式，把层间、模块内的设计复杂度控制在一个可接受的范围内，最终实现系统级功能</li><li style="margin-left:0.9em">计算机系统结构也研究计算机系统抽象层的设计方法和实现机制</li></ul>
</div>
<div class="cell w2">
<p class="cap">应用</p>
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch1/img-010-6276c871d8d9.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w4">
<p class="cap">物理</p>
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 39.5%; }
  .w2 { flex: 0 0 58.9%; }
</style>

## 1.2.1 计算机系统结构定义-多种计算机系统需求

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>首先确定计算机系统的必要属性和功能</li><li>其次考虑在成本、可靠性、功耗、安全性等约束下最大化性能</li><li style="margin-left:0.9em">综合设计</li></ul>
<p class="cap">最后充分掌握实现方式细节</p>
</div>
<div class="cell w2">
<p class="cap">五类计算机的功能需求</p>
<img src="images/ca-ch1/img-011-ffbd29dde35e.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 1.2.2 计算机系统结构范畴

- 计算机系统结构研究范畴
  - 单机系统结构
    - 流水线微架构：静态和动态指令调度，超标量和多线程，分支预测、猜测执行等
    - 存储层次结构：缓存策略和算法、多级缓存、虚拟内存、外存I/O和数据管理等
  - 多处理器结构
    - 数据缓存一致性、数据共享和同步机制、网络拓扑结构和通信寻径等

![w:332](images/ca-ch1/img-013-9ab082cefb5c.png)

![w:311](images/ca-ch1/img-014-9da3840ec12d.png)

![w:313](images/ca-ch1/img-012-4b9f659e4d52.png)

- (A)单机研究范畴                         (B)多处理器研究范畴                           (C)整体抽象视图


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.2.3 计算机系统结构并行分类

- 性能提升：采用多个部件，并能让多个任务并行执行
- 迈克尔·弗林：指令流及数据流并行分类
  - 单指令流、单数据流（SISD)，单指令流、多数据流（SIMD)，多指令流、多数据流（MIMD)，多指令流、单数据流（MISD)
- 软件并行：
  - 数据级并行，任务级并行

- (A)SISD              (B) SIMD                  (C) MIMD                   (D) MISD


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3  计算机系统评价指标

- 计算机是针对任务工作负载的服务装置
- 任务具有不同的类型、数据访问模式等特征
- 在给定时间内处理的一系列任务序列称之为工作负载
  - 工作负载具有各种特征，例如任务类型分布、强度变化等

![w:880](images/ca-ch1/img-015-73d79cab2225.png)


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.1  性能指标-执行时间

- 任务执行时间
  - 可被观察、被测量，是评估一个系统性能的核心指标
  - 其快慢是用户最能直观感受到的服务体验
  - 响应时间、服务时间、处理延迟等
- 任务是相对的
  - 应用程序，I/O请求
- 通过任务执行时间相对快慢来评价系统的性能高低（加速比）


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.1  性能指标-吞吐率

- 任务吞吐率
  - 单位时间内完成的任务总数
  - 网络：每秒位数（bps）；存储设备：每秒兆字节数（MB/s）或者每秒I/O数（IOPS；数据库：每秒查询数（QPS）
- 实际吞吐率依赖于工作负载行为
  - 服务装置通常是被动接受并处理任务
  - 单位时间内任务发送数量称之为负载强度
  - 不断增加负载强度到一定值之后，服务装置实际吞吐率不会再增加，这个吞吐率称之为峰值吞吐率，也被称为处理容量或带宽
  - 峰值吞吐率或者带宽是系统内在禀性的反映
  - 如果系统只能串行执行任务，则平均吞吐率就是平均执行时间的倒数
- 队列系统实际吞吐率提升往往也会增加响应时间（排队因素）


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.2  能耗和功率

- 计算机及其部件的运行需要消耗能量，设计者在系统和部件两个层次考虑功率和电流设计
  - 首先必须确定最高功率
  - 主动调节，从而适应电源功率供给及其变化
  - 必须考虑在内部部件之间合理分配能量供给
- 根据热力学第二定律，功耗最终都会变成热能
  - 设计时必须考虑系统的散热能力，从而确定持续功耗
  - 热设计功率(Thermal Design Power，TDP)
    - 当处理器达到最大负荷时所释放的热量，决定了冷却需求
    - TDP既不是峰值功率（通常高1.5倍），也不是一定时间段内的实际平均功率
  - 系统典型供电应该超过TDP，而冷却系统通常设计为匹配或超过TDP
  - 不能提供足够冷却能力，会导致处理器温度超过其最大忍耐值（结温，Junction Temperature）
  - 现代处理器提供两个方法来帮助主动管理过热
    - 当温度接近结温限制，电路会降低时钟速率，从而降低功耗。如果此方法不成功，则强制芯片断电
- 能耗和能耗效率
  - 功率是单位时间消耗的能量，而能耗是一段时间内消耗功率的总和


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.2  能耗和功率-动态功耗

- CMOS芯片来说，传统的主要能耗来自开关晶体管，也称为动态能耗。每个晶体管的能耗与该晶体管驱动的电容性负载（Capacitive　Load）与电压平方的乘积成正比：
- 逻辑转变脉冲0→1→0或1→0→1的能耗。那么一次转换（0→1或1→0）的能耗就是：
- 每个晶体管所需要的功率就是一次转换的能耗与转换频率的乘积：
- 对于一项固定任务，降低时钟频率可以降低功率，但增加执行时间，不一定会降低能耗


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.2  能耗和功率-动态功耗-例子

- 例题 现代微处理器采用可调电压，电压降低15％可能导致频率下降15%。 这对动态能耗和动态功率有什么影响？
- 解答 由于电容值不变，所以能耗变化就是电压平方之比：
- 动态能耗降低为原来的72%。对于功率，需要考虑开关频率的比值：
- 动态功率降低为原来的61%。
- 当改进制造工艺时，晶体管的开关次数以及其开关频率的增高强于负载电容和电压的下降，从而导致功耗和能耗的总体上升。第一代微处理器消耗的功率低于1瓦，第一代32位微处理器（比如Intel 80386)的功耗约为2瓦，而4.0GHz Intel Corei7-6700K的功耗为95瓦。如果这些热量必须从1.5cm左右边长的芯片上消散出去，那实际已经达到了风冷的极限，因此现在处理器（包括GPU）散热是一个重要的工程问题。


---

## 1.3.2  能耗和功率-时钟频率影响

- 如果不能降低电压或提高每个芯片的功率，那么时钟频率的增长速度就会放缓
  - 1978年至1986年间，时钟频率每年提升不到15%，而性能每年提高22%
  - 1986年至2003年间，每年性能提升52%，时钟频率每年增加近40%
  - 2003年之后，时钟频率总增长不到1倍，每年增长不到2%


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.2  能耗和功率-能耗优化方法

- 处理器A比处理器B高20%的功率，但是完成同样的任务， A的执行时间是B的70%，那么A完成这个任务的总能耗为1.2*0.7=0.84
- 对于移动装置，其电池电量是固定的，提高任务能效非常重要
- 功率分配、散热、避免热点已经成为越来越困难的问题
- 在保证时钟频率和电源电压不变的情况下
  - 闲时关闭
  - 动态电压-频率调整(Dynamic voltage-frequency scaling, DVFS)
  - 针对典型情景的设计
  - 超频


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.3  成本和价格

- 计算机应用范围越广，其成本和价格就越成为一个关键因素
- 评估成本是非困难的
  - 成本会不断变化,不同行业和部门能够看到的成本是不同的
  - 决定了是否在新设计中使用某一项新功能或者新技术
- 计算机组件的制造成本是也会随着时间而降低(学习曲线)
- 产量是决定成本的第二个重要因素
  - 产量提升缩短了学习曲线所需要的时间
  - 产量的增加会提高购买与制造效率
  - 产量增加摊销成本

![w:400](images/ca-ch1/img-016-600ca48ea151.png)


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.3  成本和价格-电路成本

- 一个已封装集成电路的成本为：
- 一个晶圆上的合格芯片数，需要知道每个晶圆上的晶片数、合格晶片的百分比（即晶片成品率
- 计算晶片成本公式：
- 更准确的估算公式为：

![w:400](images/ca-ch1/img-017-9d1722cc8c8d.png)

- 芯片制造的过程，左上角是整个晶圆，下面是切割后的晶片组(chiplet)，可以分为多个质量档次，最好晶片制造的芯片能够运行更高的频率


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 1.3.3  成本和价格-电路成本-例题1

- 例题 若晶片边长为1.5cm, 求一个300mm (30cm)晶圆上的晶片数目， 若晶片的边长为1.0cm, 又可以有多少个晶片？
- 解答 当晶片面积为2.25cm2时：
- 由于较大晶片的面积大了2.25倍，所以每个晶圆上的小晶片数大约多2.25倍：

![w:399](images/ca-ch1/img-018-62c2225affae.png)

![w:351](images/ca-ch1/img-019-ff54b3d48344.png)

- Intel Skylack微结构下的晶片图像和功能分区


---

## 1.3.3  成本和价格-电路成本-例题2

- 集成电路成品率的一种简单模型是假定晶圆上的缺陷是随机分布的，成品率与制造工艺的复杂度成反比：
- 例题设每平方厘米上有0.047个缺陷，N为12，若晶片边长为1.5cm和1.0cm，求晶片成品率。
- 解答晶片面积分别为2.25 cm2 和 1.00 cm2。较大晶片的成品率为：
- 较小晶片的成品率为：


---

## 1.3.4  可靠度


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.4  可靠度-例题1

- 例题 设磁盘子系统的组件及MTTF如下：
- 10个磁盘，均为1000000小时MTTF
- 1个ATA控制器，500000小时MTTF
- 1个电源，200000小时MTTF
- 1个风扇，200000小时MTTF
- 1根ATA电缆，1000000小时MTIF
- 采用简化假设：寿命符合指数分布，各故障相互独立，试计算整个系统的MTTF。
- 解答：故障率之和为：
- 即为2.3*10-6，系统的MTTF就是故障率的倒数：
- 略低于5年


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.3.4  可靠度-例题2

- 例题 磁盘子系统经常备有冗余电源以提高可靠性。假设一个电源足以运行磁盘子系统，添加一个冗余电源提高可靠性。假定组件的寿命为指数分布，而且组件故障之间没有相关性。计算冗余电源的可靠性。
- 解答：冗余电源对的MTTF就是两个量的比值，分子是从初始时刻到一个电源发生故障的平均时间，分母是在更换第一个电源之前另一电源也发生故障的几率。因此，如果在修复第一个故障之前发生第二个故障的机会很小，那么电源对的MTTF就很大。
- 由于有两个电源，而且故障独立，则在一个电源发生故障之前的平均时间为MTTF电源/2。发生第二个故障的概率有一个很好的近似：用MTTR除以另一电源发生故障之前的平均时间。因此，冗余电源对的MTTF合理近似为：
- 使用上个例题中的数据，如果假设操作人员平均需要24小时才能注意到电源发生故障并进行更换，则这个容错电源对的可靠性为：
- 使用电源对的可靠程度约为单电源的4150倍。


---

## 1.4  计算机系统设计原则

- 系统分层设计原则
- 并行性设计与挖掘原则
- 局域性挖掘原则
- 加快经常事件原则
- 平衡设计原则
- 性能评价驱动设计原则


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.4.1  计算机设计原则-系统分层设计原则

- 计算机系统整体设计空间巨大且复杂，通过分层抽象设计，保证每层涉及组件数量和复杂度有限
  - 计算机系统涉及范围从纳米级晶体管电路到百万服务器规模的仓储式计算机，包含各种各样硬件和软件部件
- 层间定义相对固定抽象接口，可以抽象为上层的一个基本组件
  - 这样在每层可以进行相对独立的专业化、产业化的设计与开发。每个功能层都可以看成抽象的计算机
  - 可通过垂直层间的高效分工和合作，实现计算机系统的整体演进
- 功能层次化划分是计算机系统设计中常用的思考方式
  - 一层复杂时，可以进一步划分
  - 例如在操作系统可以进一步细化为多个功能层


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 41.8%; }
  .w2 { flex: 0 0 56.6%; }
</style>

## 1.4.1  计算机设计原则-系统分层设计原则

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>计算机系统整体功能栈：电子元件到应用纵向大体分为9个功能层</li><li style="margin-left:0.9em">物理电子层，研究基础电子材料，包括晶体管（Transistors）材料（例如石墨烯）、结构和制造工艺等</li><li style="margin-left:0.9em">器件层（Device），就是构造基础逻辑元器件（Logic Gates），例如与门、与非门等</li><li style="margin-left:0.9em">逻辑电路层（Logic Circuits），包括逻辑组合电路（Combinational Logic）和时序电路（Sequential Logic）</li><li style="margin-left:0.9em">微体系结构层（Microarchitecture）</li><li style="margin-left:0.9em">指令集体系结构层（Instruction Set Architecture，ISA），注意到指令集体系结构是计算机硬件和软件的分界层，对于软件而言，它实现硬件层的抽象；对于硬件而言，它给出基础的功能需求。</li><li style="margin-left:0.9em">运行时系统软件层，包括操作系统、虚拟机、编译器等，为应用提供软件运行时环境</li><li style="margin-left:0.9em">开发语言和环境，提供各种编程语言和编译平台让程序员根据功能需求设计应用程序</li><li style="margin-left:0.9em">算法层，针对一些共性问题提供算法解决方案</li><li style="margin-left:0.9em">第九层是应用层，给用户提供功能性程序满足特定应用需求。</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch1/img-020-7a72b967ba56.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.4.1  计算机设计原则-并行性设计与挖掘原则

- 计算机系统中可以通过增加组件数量提高整体处理能力
  - 空间并行：增加功能相同部件的数量，每个部件独立处理任
  - 时间并行：一组部件合作完成一个任务，每个部件仅执行任务特定环节
  - 计算机系统每层都可以增加并行性（系统并行度）
- 任务具有并行性
  - 指令级并行、请求级并行和线程级并行
- 需要发掘硬件和任务内在并行性

![w:525](images/ca-ch1/img-021-b63844560475.png)


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.4.1  计算机设计原则-局域性挖掘原则

- 局域性原理：程序常常重复使用它们最近用过的数据和指令
- 两种类型：时间局域性和空间局域性
  - 时间局域性是指最近访问过的内容很可能会在短期内被再次访问
  - 空间局域性是指地址相互临近的对象很可能会在短时间内被用到
  - 来源于人类思考问题的方式
- 经验规律是：一个程序 90%的执行时间花费在仅 10%的代码中
- 局域性意味着可以根据程序最近访问的指令，比较准确地预测近期将执行的内容
- 局域性原则也适应于数据访问行为
- 在第5章研究内存系统时详细讨论局域性原理及应用


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.4.1  计算机设计原则-加快经常事件原则

- 加快经常性事件原则就是指重点关注常见情形，常见情形优先于非常见情形
  - 优化频繁出现的场景，会产生更显著的整体效果
  - 也适应于可靠性，能耗优化等方面
- 在计算机系统设计中会大量使用这一简单原则。但前提是必须确定哪些是常见情形，而这通常通过统计和分析过去的负载行为来得到
- 加快经常性事件原则能使性能提高多少，可以使用 Amdahl 定律来量化


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.4.1  计算机设计原则-平衡设计原则

- 根据设计目标要求，协同多个部件完成任务处理流程，需要整体优化设计，保证所有部件平衡工作，避免局部成为瓶颈
  - 整体性能往往取决于瓶颈部件或者关键步骤的性能
  - 努力使得每个部件工作在最佳工作范围，也就是平衡点，从而获得最佳性能
  - 多个系统指标之间也需要平衡，需要根据设计目标，确定更好的综合平衡点
- 一旦组成部件技术进化，可能导致过去较好平衡的系统结构方案可能不再平衡
  - 旧平衡被打破，需要设计新的平衡
  - I/O性能提升改变现有系统性能平衡点


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 51.9%; }
  .w2 { flex: 0 0 46.5%; }
</style>

## 1.4.1  计算机设计原则-性能评价驱动设计原则

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>客观评价计算机系统性能时困难的</li><li style="margin-left:0.9em">由大量软硬部件构成的复杂系统</li><li style="margin-left:0.9em">工作负载也是多样、多变的</li><li style="margin-left:0.9em">先验模型难以准确预测计算机系统的运行时性能</li><li style="margin-left:1.8em">在运行时负载行为难以准确实时预测</li><li style="margin-left:1.8em">多部件协同工作的最佳平衡点会动态变化</li><li>外部市场、应用需求和内部技术发展合力推动计算机系统不断进化</li><li style="margin-left:0.9em">计算机系统结构的演化就是基于不断的性能评价和迭代开发</li><li style="margin-left:0.9em">系统设计者需要在设计时确定性能目标、测试方法和测试平台，这也是计算机领域存在大量标准测试集、标准测试程序及套件的原因</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch1/img-022-8c77048179f6.png" alt="">
</div>
</div>
</div>


---

## 1.4.2 Amdahl定律


---

## 1.4.2 Amdahl定律-例题1

- 假设希望改进面向Web服务的处理器。新处理器执行Web服务应用程序的计算速度是原处理器的10倍。假定原处理器有40％的时间忙于计算，60%的时间等待I/O,进行这一改进后，所得到的总加速比为多少？
- 解答 改进比例=0.4；局部加速比＝10；总加速比为：


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.4.2 Amdahl定律-例题2

- 例题 图形处理器中经常需要的一种运算是求平方根。浮点(FP)平方根的实现在性能方面有很大差异。假设FP平方根 (FPSQR)占用一项关键图形基准测试中20％的执行时间。第一种方案：升级FPSQR硬件，使这一运算速度提高到原来的10倍。第二种方案是让图形处理器中所有FP指令的运行速度提高到原来的1.6倍，FP指令占用该应用程序一半的执行时间。试比较这两种设计方案。
- 解答 可以通过计算加速比来比较两种方案。
- 提高整体FP运算的性能要稍好一些， 原因是它的使用频率较高。也就是加快经常性事件原理的一种体现。


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.4.3 处理器性能公式（Iron定律）

- 处理器以时钟周期作为运行时间单位，可以用时钟周期的绝对时间（例如，1ns)或频率（例如，1 GHz)来描述时钟周期。程序花费CPU时间可以有两种表示方法：
- 或者
- 除了程序执行时间之外，我们还需要关心程序执行的指令数(IC)。之后，就可以计算执行每条指令所需的平均时钟周期数(CPI)。设计师使用每个时钟周期所能执行的指令数(IPC)作为性能指标，它是CPI的倒数。CPI的计算公式为：
- 这个指标可以反映不同指令集及其实现的特点。利用IC*CPI计算时钟周期数，代入上面的公式，就可以通过CPI来计算CPU时间：
- 将第一个公式逐项按单位展开，可以看到各部分是怎样组合在一起的：


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.4.3 处理器性能公式（Iron定律）

- 在设计处理器时，采用以下公式计算处理器总时钟周期数目：
- 其中，ICi表示一个程序中第i种指令的执行次数，CPIi表示第i种指令执行所需的平均时钟周期数。利用这一公式，CPU时间可以用以下方法来计算：
- 总CPI为：
- CPI此种计算形式使用了各种指令CPIi和该指令在一个程序中所占的比例（即ICi除以指令数）。CPIi应当通过实际测量得出，因为多种因素影响，包括流水线、缓存缺失和存储系统等。
- 考虑前面给出的性能示例，这里改为使用指令执行频率的测试值和指令CPI测量值，在实际中，后者是通过模拟或硬件测试获得的。这就是需要使用上述基于实际测试的设计原则


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.4.3 处理器性能公式（Iron定律）-例题1

- 例题 假设已经进行以下测量：
- FP操作频率＝25%
- FP操作的平均CPI=4.0
- 其他指令的平均CPI=1.33
- FPSQR的频率＝2%
- FPSQR的CPI=20
- 假定有两种设计方案，一种方案将FPSQR指令的CPI降至2，另一种是把所有FP指令的CPI降至2.5。使用处理器性能公式对比这两种方案。
- 解答 首先，观察到仅有CPI发生变化，时钟频率和指令数保持不变。首先求出没有任何改进时的原CPI


---

## 1.4.3 处理器性能公式（Iron定律）-例题2

- 从原CPI中减去节省的CPI就可以求出改进FPSQR后的CPI：
- 采取相同方式可以计算改进所有FP指令后的CPI，也可以将FP的CPI和非FP指令的CPI相加，采取后一种方法的计算过程为：
- 改进FP指令后的CPI比改进FPSQR指令后CPI更低，所以性能更好一些。改进FP指令所带来的加速比为：
- 使用Amdahl定律可以计算出相同的加速比


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 1.5  计算机系统性能评价

- 性能测量方法：
  - 基准程序测试方法
    - 基准测试：选择最常用、最具代表性（覆盖面）的程序作为标准测试程序，运行在实际机器之上，收集统计运行结果
    - 基准测试应用程序集（称为基准测试套件）
      - 例如标准性能评估机构（SPEC）
  - 工作负载测试方法
    - 完全运行测量真实应用程序是最客观的，但是安装、调试和配置可能过于复杂
    - 宏基准测试程序（Macrobenchmark）：模拟部分或者全部真实应用程序的行为
    - 微基准测试程序（Microbenchmark ）：创建负载组合请求类型、大小、强度等
  - 基于追踪记录（Trace）测试方法
    - 从真实生产系统中抓取实际的请求行为并记录到追踪文件（trace）中，在测试系统时，可以重放这些记录，模拟相应的真实生产负载


---

## 1.5.1 性能测量方法


---

## 1.5.2 性能综合评价方法


---

## 1.5.2 性能综合评价方法-实例

- SPEC-SSJ测试集


---

## 本章附录

- 补充处理器价格和成本知识


---

## 本章小结

本章知识结构回顾：

- 1.1 计算机系统
- 1.2 计算机系统结构
- 1.3 计算机系统评价指标
- 1.4 计算机系统设计原则
- 1.5 计算机系统性能评价


---

<!-- _class: lead -->

## 习    题
