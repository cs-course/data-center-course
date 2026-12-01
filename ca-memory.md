---
marp: true
theme: gaia
title: 计算机系统结构
math: katex
paginate: true
---

# 第5章 内存系统

<!-- _class: lead -->

**施展**
武汉光电国家研究中心 & 计算机学院
华中科技大学

---

## 学习目标

- 理解存储层次设计的任务和工作原理，局部性原理；
- 掌握Cache性能量化指标和优化技术；
- 理解虚拟存储器原理，掌握存储层次设计方法，理解典型存储层次。


---

## 主要内容

- 5.1 内存系统概述
- 5.2 Cache机制
- 5.3 Cache优化
- 5.4 虚拟内存


---

## 5.1 内存系统概述

- 本章的主要知识点包括
  - 存储器的层次结构
  - Cache基本概念和量化指标
  - Cache性能优化的各种策略
  - 虚拟存储器以及典型实例
- 通过本章学习，理解存储系统的设计和优化方法


---

## 处理器内的存储部件

- Intel Core i9-12900K，每个时钟周期可以由每个核心生成两次存储器引用


---

## 处理器物理尺寸影响延迟时间


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.1 内存系统概述——存储系统的基本知识

- 计算机系统结构设计中关键的问题之一 ：
  - 如何以合理的价格，设计容量和速度都满足计算机系统要求的存储器系统？
- 人们对这三个指标的要求
  - 容量大、速度快、价格低
- 三个要求是相互矛盾的
    - 速度越快，每位价格就越高；
    - 容量越大，每位价格就越低；
    - 容量越大，速度越慢。


---

## 5.1.1 存储层次结构

- 解决方法：采用多种存储器技术，构成多级存储层次结构。


---

## 5.1.1 存储层次结构——示例：Intel Core i7处理器封装


---

## 5.1.1 存储层次结构——重要背景

- 处理器（CPU）曲线显示了平均每秒发出存储请求数的增加（即两次存储器引用之间延迟值的倒数），而存储器（DRAM）曲线显示每秒DRAM访问数的增加（即DRAM访问延迟的倒数），其速度差每年以50%的比例扩大。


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
  .w1 { flex: 0 0 29.7%; }
  .w2 { flex: 0 0 68.8%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 5.1.1 存储层次结构——抽象表达

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch5/img-001-48810182fd44.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch5/img-000-5d03ba3b8c3d.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<p class="cap">多级存储层次</p>
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.1.1 存储层次结构——抽象表达

- 假设第i个存储器Mi的访问时间为Ti，容量为Si，平均每位价格为Ci
  - 访问时间：    T1 < T2 < … < Tn
  - 容量：             S1 < S2 < … < Sn
  - 平均每位价格：C1 > C2 > … > Cn
- 整个存储系统要达到的目标：从CPU来看，该存储系统的速度接近于M1的，而容量和每位价格都接近于Mn的。
  - 存储器越靠近CPU，则CPU对它的访问频度越高，而且最好大多数的访问都能在M1完成。


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.1.1 存储层次结构——抽象表达

- 下面仅考虑由M1和M2构成的两级存储层次：
  - M1的参数：S1，T1，C1
  - M2的参数：S2，T2，C2
- 存储容量S
  - 一般来说，整个存储系统的容量即是第二级存储器M2的容量，即S=S2。
- 每位价格C
  - 当S1<<S2时，C≈C2。

![w:260](images/ca-ch5/img-002-beb4f326aac7.png)


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.1.1 存储层次结构——基本概念回顾

- 命中率H 和不命中率F
  - 命中率：CPU访问存储系统时，在M1中找到所需信息的概率。
    - N1 ── 访问M1的次数
    - N2 ── 访问M2的次数
  - 不命中率 ：F＝1－H

![w:260](images/ca-ch5/img-003-f8f2174ccbe5.png)


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.1.1 存储层次结构——基本概念回顾

- 平均访问时间 TA
  - TA	＝ HT1＋（1－H）（T1＋TM）
  - ＝ T1＋（1－H）TM
  - 或 TA 	＝ T1＋FTM
  - 分两种情况来考虑CPU的一次访存：
    - 当命中时，访问时间即为T1（命中时间）
    - 当不命中时，情况比较复杂。
    - 不命中时的访问时间为：T2＋TB＋T1＝T1＋TM
    - TM ＝T2＋TB
      - 不命中开销 TM：从向M2发出访问请求到把整个数据块调入M1中所需的时间。
      - 传送一个信息块所需的时间为TB。


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.1.2 内存主要类型

- 工作原理
  - 只读存储器（Read Only Memory，ROM）
  - 随机存储器（Random Access Memory，RAM）
    - 动态随机存储器（DRAM, Dynamic Random Access Memory）
      - 同步动态随机存储器（SDRAM）
      - 双倍速率同步动态随机存储器（DDR SDRAM）、DDR2/3/4/5以及性能更高的HBM。
    - 静态随机存储器（Static Random Access Memory，SRAM）
  - 高速缓冲存储器（Cache）
- 介质类型
  - 静态随机存储器（SRAM）
  - 动态随机存储器（DRAM）
  - 铁电存储器（Fe-RAM）
  - 磁性存储器（Magnetic Random Access Memory，MRAM）
  - 相变存储器（Phase Change Memory，PCM）


---

<style scoped>
  section { font-size: 15px; padding: 40px 60px; }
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
  .w1 { flex: 0 0 51.4%; }
  .w2 { flex: 0 0 47.0%; }
</style>

## 5.1.2 内存主要类型——主流DDR内存的带宽和延迟

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>访问时间的性能改进为每年大约5%</li><li>1986年，采纳CMOS制作工艺</li><li style="margin-left:0.9em">DRAM访问性能提高了2倍</li><li>20世纪90年代中期引入各种突发传输模式以及20世纪90年代后期引入SDRAM</li><li style="margin-left:0.9em">显著增加了访问时间的计算复杂度</li><li>DDR4和DDR5设计复杂性再度提高</li><li style="margin-left:0.9em">延迟已经驻足不前</li><li style="margin-left:0.9em">收益则主要体现在内存带宽方面</li></ul>
</div>
<div class="cell w2">
<table><thead><tr><th>年份</th><th>DRAM类型</th><th>频率MT/s</th><th>时钟周期 ns</th><th>列选延迟 周期数</th><th>访问延迟 ns</th></tr></thead><tbody><tr><td>1992</td><td>SDR</td><td>100</td><td>8.00</td><td>3</td><td>24.00</td></tr><tr><td></td><td>SDR</td><td>133</td><td>7.50</td><td>3</td><td>22.50</td></tr><tr><td>2000</td><td>DDR</td><td>333</td><td>6.00</td><td>2.5</td><td>15.00</td></tr><tr><td>2002</td><td>DDR</td><td>400</td><td>5.00</td><td>3</td><td>15.00</td></tr><tr><td>2004</td><td>DDR2</td><td>667</td><td>3.00</td><td>5</td><td>15.00</td></tr><tr><td>2006</td><td>DDR2</td><td>800</td><td>2.50</td><td>6</td><td>15.00</td></tr><tr><td>2010</td><td>DDR3</td><td>1333</td><td>1.50</td><td>9</td><td>13.50</td></tr><tr><td></td><td>DDR3</td><td>1600</td><td>1.25</td><td>11</td><td>13.75</td></tr><tr><td>2016</td><td>DDR4</td><td>1866</td><td>1.07</td><td>13</td><td>13.93</td></tr><tr><td></td><td>DDR4</td><td>2133</td><td>0.94</td><td>15</td><td>14.06</td></tr><tr><td></td><td>DDR4</td><td>2400</td><td>0.83</td><td>17</td><td>14.17</td></tr><tr><td></td><td>DDR4</td><td>2666</td><td>0.75</td><td>19</td><td>14.25</td></tr><tr><td></td><td>DDR4</td><td>2933</td><td>0.68</td><td>21</td><td>14.32</td></tr><tr><td></td><td>DDR4</td><td>3200</td><td>0.62</td><td>22</td><td>13.75</td></tr><tr><td>2022</td><td>DDR5</td><td>4800</td><td>0.42</td><td>40</td><td>16.67</td></tr></tbody></table>
</div>
</div>
</div>


---

## 5.1.2 内存主要类型——新型的非易失内存NVM

![w:620](images/ca-ch5/img-004-af60d32c658d.jpg)


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2 Cache机制

- 层次存储系统可以简化为两层存储：
  - 下层存储容量大，以固定大小存储单元（例如块或者页）全局编址；
  - 上层存储容量小，在存取路径上更接近处理器（其速度也更快一些），也按照下层存储单位单元的形式组织，其存放的数据是下层存储的子集（包含性质）
  - 上层存储称为下层存储的缓存。
- 程序访问的局部性原理：对于绝大多数程序来说，程序所访问的指令和数据在地址上不是均匀分布的，而是相对簇聚的。
- 程序访问的局部性包含两个方面
  - 时间局部性：程序马上将要用到的信息很可能就是现在正在使用的信息。
  - 空间局部性：程序马上将要用到的信息很可能与现在正在使用的信息在存储空间上是相邻的。


---

<!-- _class: lead -->

## 5.2 Cache机制——局部性的主要来源


---

## 5.2 Cache机制——存储器访问局部性经典范例

- 执行时间

- Time

- Donald J. Hatfield, Jeanette Gerald: Program Restructuring for Virtual Memory. IBM Systems Journal 10(3): 168-192 (1971)


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2 Cache机制——存储器层次结构的典型级别

| 级别 | 1 | 2 | 3 | 4 |
|:---:|:---:|:---:|:---:|:---:|
| 名称 | 寄存器 | 缓存 | 主存储器 | 磁盘存储 |
| 典型容量 | 小于0.1MB | 256 KB～8MB | 小于1 TB | 大于2 TB |
| 主要技术 | 具有多个端口的定制存储器、CMOS | 片上CMOS、SRAM | CMOS、DRAM | 磁盘 |
| 访问时间（ns） | 0.15～0.30 | 0.5～1.5 | 30～200 | 5×106 |
| 带宽（MB/s） |  |  |  |  |
| 管理方 | 编译器 | 硬件 | 操作系统 | 操作系统/操作员 |
| 执行方 | 缓存 | 主存储器 | 磁盘 | 其他磁盘和光盘等 |


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2 Cache机制——三级存储系统

- 三级存储系统
  - Cache（高速缓冲存储器）
  - 主存储器
  - 磁盘存储器（辅存）
  - 可看成是由“Cache—主存”层次和“主存—辅存”层次构成的系统。

![w:251](images/ca-ch5/img-005-8d2b0533cd9e.png)

  - 从主存的角度来看
  - “Cache－主存”层次：弥补主存速度的不足
  - “主存－辅存”层次： 弥补主存容量的不足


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

## 5.2 Cache机制——三级存储系统

- “Cache－主存”与“主存－辅存”层次的区别

- 存储层次

- “主存－辅存”层次

- “Cache －主存”层次

- 比较项目

- 为了弥补主存容量的不足

- 目　　的

- 为了弥补主存速度的不足

- 主要由专用硬件实现

- 主要由软件实现

- 存储管理实现

- 访问速度的比值(第一级和第二级)

- 几万比一

- 几比一

- 几十个字节

- 几百到几千个字节

- 典型的块(页)大小

- CPU对第二级的访问方式

- 可直接访问

- 均通过第一级

- 不切换

- 切换到其他进程

- 不命中时CPU是否切换


---

## 5.2.1 缓存组织

- 处理器在等待存储器访问而停顿时的周期数目，称为存储器停顿周期
- 整体执行性能则由CPU执行时间来评价
- 较实际情况进行了充分简化，比如：
  - 将处理缓存命中的时间放在CPU时钟周期里计算
  - 假定处理器在发生缓存缺失时停顿
    - 在5.2.2节将深入分析这些因素


---

## 5.2.1 缓存组织——缺失代价

- 存储器停顿周期取决于缺失数和每次缺失的成本，后者称为缺失代价：
- 提取出指令数（Instruction Count, IC）公因子，便于测量各个分量，包括指令数在内：

- 注意：此处缺失代价其实是一个平均值，但在计算时却被作为常数来使用。在实际存储系统中发生缺失时，缓存后面的存储器可能因为先前的存储器请求仍在处理或存储器刷新而处于繁忙状态，访存时间并不确定


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.1 缓存组织——缺失率

- 缺失率就是缓存访问中导致缺失的访问比例
  - 即导致缺失的访问数除以总访问数
  - 可以用缓存仿真器测量
    - 先按照给定缓存参数配置好仿真器
    - 然后将指令与数据引用的地址跟踪输入仿真器
    - 通过仿真程序来判断有哪些引用命中，哪些缺失，然后汇报命中与缺失总数
  - 许多微处理器提供了用于计算缺失数与存储器引用数的硬件，更方便、高效。
  - 读取和写入操作的缺失率和缺失代价通常不同，故：
  - 简化：合并计算读写操作，求出读取与写入操作的平均缺失率与缺失代价


---

## 5.2.1 缓存组织——例题：CPU执行时间计算


---

## 5.2.1 缓存组织——每条指令的缺失数

- 与"每次存储器引用的缺失数"的关系为：
- 将前述例题中每次存储器引用的缺失率转换为每条指令的缺失：
  - 即：每1000条指令发生30次缺失
- 表示为"每条指令的缺失数"
  - 好处：与硬件实现无关


---

## 5.2.1 缓存组织——例题：CPU执行时间计算（改）


---

## 5.2.1 缓存组织——存储器层次结构的4个问题

- 问题1：一个块可以放在上一级的什么位置，即放何处？	（放置策略）
- 问题2：如果一个块在上一级中，如何找到它，即怎么找？	（查找方法）
- 问题3：在缺失时应当替换哪个块，即换哪块？			（替换方法）
- 问题4：在写入时会发生什么，即怎样写？			（写入方法）


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.1 缓存组织——问题1：放置策略

- 基本结构和原理
  - 存储空间分割与地址计算
  - Cache和主存分块
    - Cache是按块进行管理的，Cache和主存均被分割成大小相同的块，信息以块为单位调入Cache。
      - 主存块地址（块号）用于查找该块在Cache中的位置。
      - 块内位移用于确定所访问的数据在该块中的位置。


---

## 5.2.1 缓存组织——问题1：放置策略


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
  .w1 { flex: 0 0 62.7%; }
  .w2 { flex: 0 0 35.7%; }
</style>

## 5.2.1 缓存组织——问题1：放置策略

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">全相联映象</p>
<ul><li style="margin-left:0.9em">全相联：主存中的任一块可以被放置到Cache中的任意一个位置。</li><li style="margin-left:0.9em">对比：阅览室位置 ── 随便坐</li><li style="margin-left:0.9em">特点：空间利用率最高，冲突概率最低，实现最复杂。</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch5/img-006-4ca0e7d99283.png" alt="">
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
  .w1 { flex: 0 0 65.4%; }
  .w2 { flex: 0 0 33.1%; }
</style>

## 5.2.1 缓存组织——问题1：放置策略

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">直接映象</p>
<ul><li style="margin-left:0.9em">直接映象：主存中的每一块只能被放置到Cache中唯一的一个位置。（循环分配）</li><li style="margin-left:0.9em">对比：阅览室位置 ── 只有一个位置可以坐</li><li style="margin-left:0.9em">特点：空间利用率最低，冲突概率最高，实现最简单。</li><li style="margin-left:0.9em">对于主存的第i 块，若它映象到Cache的第j 块，则:</li><li style="margin-left:1.8em">j＝i mod (M )  （M为Cache的块数）</li></ul>
<p class="eq" style="margin-left:0.9em">设M=2m，则当表示为二进制数时，j实际上就是i的低m位:</p>
</div>
<div class="cell w2">
<img src="images/ca-ch5/img-007-89c5fda93906.png" alt="">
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
  .w1 { flex: 0 0 59.9%; }
  .w2 { flex: 0 0 38.5%; }
</style>

## 5.2.1 缓存组织——问题1：放置策略

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">组相联映象</p>
<ul><li style="margin-left:0.9em">组相联：主存中的每一块可以被放置到Cache中唯一的一个组中的任何一个位置。</li><li style="margin-left:0.9em">组相联是直接映象和全相联的一种折衷</li></ul>
<p class="cap">组的选择常采用位选择算法</p>
<ul><li style="margin-left:0.9em">组的选择常采用位选择算法</li><li style="margin-left:1.8em">主存第i 块映象到第k 组，则:</li><li style="margin-left:1.8em">k＝i mod（G） （G为Cache的组数）</li><li style="margin-left:1.8em">设G＝2g，则当表示为二进制数时，k 实际上就是i 的低 g 位:</li><li style="margin-left:1.8em">低g位以及直接映象中的低m位通常称为索引。</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch5/img-008-5c615a7d7d37.png" alt="">
</div>
</div>
</div>


---

## 5.2.1 缓存组织——问题1：放置策略

- n 路组相联：每组中有n个块(n＝M/G )
    - n 称为相联度
      - 相联度越高，Cache空间的利用率就越高，块冲突概率就越低，不命中率也就越低。
  - 绝大多数计算机的Cache: n ≤4
    - 想一想：相联度一定是越大越好？


---

## 5.2.1 缓存组织——问题2：查找方法

- 当CPU访问Cache时，如何确定Cache中是否有所要访问的块？
- 若有的话，如何确定其位置？
  - 通过查找目录表来实现
    - 主存块的块地址的高位部分，称为标识
    - 每个主存块能唯一地由其标识来确定


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.1 缓存组织——问题3：替换方法

- 所要解决的问题：当新调入一块，而Cache又已被占满时，替换哪一块？
  - 直接映象Cache中的替换很简单
    - 因为只有一个块，别无选择。
  - 在组相联和全相联Cache中，则有多个块供选择。
- 主要的替换算法有三种
  - 随机法
    - 优点：实现简单
  - 先进先出法FIFO
  - 最近最少使用法LRU
    - 选择近期最少被访问的块作为被替换的块。（实现比较困难）
    - 实际上：选择最久没有被访问过的块作为被替换的块。
    - 优点：命中率较高


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.1 缓存组织——问题3：替换方法

- LRU和随机法分别因其缺失率低和实现简单而被广泛采用。
    - 模拟数据表明，对于容量很大的Cache，LRU和随机法的缺失率差别不大。
    - 当缓存较小时，LRU优于其它几种方式。同时，FIFO通常优于随机方式。

| 相联度 | 两路 |  |  | 四路 |  |  | 八路 |  |  |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 大小 | LRU | 随机 | FIFO | LRU | 随机 | FIFO | LRU | 随机 | FIFO |
| 16KB | 114.1 | 117.3 | 115.5 | 111.7 | 115.1 | 113.3 | 109.0 | 111.8 | 110.4 |
| 64KB | 103.4 | 104.3 | 103.9 | 102.4 | 102.3 | 103.1 | 99.7 | 100.5 | 100.3 |
| 256KB | 92.2 | 92.1 | 92.5 | 92.1 | 92.1 | 92.5 | 92.1 | 92.1 | 92.5 |

- 使用10项SPEC2000基准测试，采用64字节的块大小，针对Alpha体系结构


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.1 缓存组织——问题4：写入方法

- “写”在所有访存操作中所占的比例
  - 统计结果表明，对于一组给定的程序：
    - load指令：26％
    - store指令：10％
  - “写”在所有访存操作中所占的比例：
    - 10％/(100％＋26％＋10％)≈7％
  - “写”在访问Cache操作中所占的比例：
    - 10％/(26％＋10％)≈28％


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.1 缓存组织——问题4：写入方法

- “写”操作必须在确认是命中后才可进行
- “写”访问有可能导致Cache和主存内容的不一致
- 两种写策略
  - 写策略是区分不同Cache设计方案的一个重要标志。
  - 直写法（也称为存直达法）
    - 执行“写”操作时，不仅写入Cache，而且也写入下一级存储器。
  - 写回法（也称为拷回法）
    - 执行“写”操作时，只写入Cache。仅当Cache中相应的块被替换时，才写回主存。


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.1 缓存组织——问题4：写入方法

- 两种写策略的比较
  - 写回法的优点：速度快，所使用的存储器带宽较低。
  - 直写法的优点：易于实现，一致性好。
- 采用直写法时，若在进行“写”操作的过程中CPU必须等待，直到“写”操作结束，则称CPU写停顿。
  - 减少写停顿的一种常用的优化技术：
    - 采用写缓冲器


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.1 缓存组织——问题4：写入方法

- “写”操作时的调块
  - 写入分派(写时取)
    - 写不命中时，先把所写单元所在的块调入Cache，再行写入。
  - 无写入分派(绕写法)
    - 写不命中时，直接写入下一级存储器而不调块。
- 写策略与调块
  - 写回法 ── 按写分配
  - 写直达法 ── 不按写分配


---

## 5.2.1 缓存组织——例题：写入分派策略


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.2 缓存性能

- 存储器性能的度量标准
  - 命中时间是指在缓存中命中的时间
  - 存储器平均访问时间的各个分量
    - 可以用绝对时间衡量，如：
      - 一次命中的时间为0.25至1.0ns
    - 也可以用处理器等待存储器的时间周期数来衡量，如：
      - 一次缺失代价为150至200个时钟周期


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.2 缓存性能

- 比较不同大小的指令、数据与统一缓存中每千条指令的缺失数
  - 指令引用所占百分比大约为74%

| 大小(KB) | 指令缓存 | 数据缓存 | 统一缓存 |
|:---:|:---:|:---:|:---:|
| 8 | 8.16 | 44.0 | 63.0 |
| 16 | 3.82 | 40.9 | 51.0 |
| 32 | 1.36 | 38.4 | 43.3 |
| 64 | 0.61 | 36.9 | 39.4 |
| 128 | 0.30 | 35.3 | 36.2 |
| 256 | 0.02 | 32.6 | 32.9 |

- 使用10项SPEC2000基准测试，采用两路相联缓存、64字节的块大小，针对Alpha体系结构


---

## 5.2.2 缓存性能——例题：分离式与统一式缓存缺失率比较


---

## 5.2.2 缓存性能——例题：分离式与统一式缓存缺失率比较


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.2 缓存性能——存储器平均访问时间与处理器性能

- 存储器平均访问时间仅计入缓存缺失造成的停顿
- 能否用以预测实际计算机系统性能？
  - 还有其他原因会导致停顿，如使用存储器的I/O设备产生竞用
  - 存储器层次结构导致的停顿远多余其他原因导致的停顿（历史原因）
  - 常假定所有存储器停顿都是由于缓存缺失导致的
- 采用循序执行处理器，有：
  - 问题：一次缓存命中的时钟周期应看做CPU执行时钟周期的一部分，还是存储器停顿时钟周期的一部分？
  - 广泛接受的是将命中时钟周期看做CPU执行时钟周期的一部分。


---

## 5.2.2 缓存性能——例题：缓存对性能的影响


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.2 缓存性能——例题：缓存对性能的影响

- 如例题所示，缓存特性可能会对性能产生巨大影响
- 此外，对于低CPI、高时钟频率的处理器，缓存缺失会产生双重影响
  - CPI执行越低，固定数目的缓存缺失时钟周期产生的相对影响越高。
  - 在计算CPI时，一次缓存缺失的代价是以处理器时钟周期进行计算的。
    - 因此，即使两个计算机的存储系统具有相同的层次结构，时钟频率较高的处理器在每次缺失时会占用较多的时钟周期，CPI的存储器部分也相应较高。
  - 结论：对于低CPI、高时钟频率的处理器，缓存的重要性更高
    - 因此，如果在评估此类处理器的性能时忽略缓存行为，误差更大。
    - 再次印证了Amdahl定律（访问缓存更为“经常”）。


---

## 5.2.2 缓存性能——例题：缓存组织方式与观测目标的权衡


---

## 5.2.2 缓存性能——例题：缓存组织方式与观测目标的权衡


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.2.2 缓存性能——缺失代价与乱序执行处理器

- 在乱序执行处理器中应该如何定义“缺失代价”？
  - 考虑存储器缺失的全部延迟，还是仅考虑处理器必须停顿时的无重叠延迟？
  - 需要为乱序执行处理器重新定义存储器停顿，以考虑指令执行过程中可能的重叠情况，只有非重叠延迟才是真正造成停顿的关键因素：
  - 由于一些乱序执行处理器会拉长命中时间，所以性能公式的命中时间部分将受到影响。
  - 同时，考虑乱序处理器中的存储器资源征用，缺失延迟也包含没有争用时的延迟和因为争用导致的延迟。
  - 暂不考虑存储资源争用的复杂性，主要关注缺失延迟，为此需要确定以下各项：
    - 存储器延迟长度——在乱序执行处理器中如何确定存储器操作的起止时刻。
    - 延迟重叠的长度——如何确定与处理器相重叠的起始时刻，或者说，在什么时刻存储器操作必然造成处理器停顿。


---

## 5.2.2 缓存性能——例题：乱序执行处理器缓存性能


---

## 5.2.2 缓存性能——例题：乱序执行处理器缓存性能

- 乱序处理器存储器停顿的定义和测量比较复杂
  - 乱序处理器容忍一部分缓存缺失导致的延迟，减小对性能造成伤害
  - 设计师在评估存储器层次结构的权衡时，通常使用乱序处理器与存储器的模拟器，以确保一项帮助缩短平均存储器延迟的改进能够真的有助于提高程序性能


---

## 5.2.2 缓存性能——本节的性能公式汇总

![w:407](images/ca-ch5/img-009-cb26704a4c34.png)


---

## 5.3 Cache优化

- 以存储器平均访问时间公式为框架，列出提高缓存性能的优化方法：
- 基本缓存优化方法可分为以下3类
  - 降低缺失率——更大的块、更大的缓存、更高的关联度。
  - 降低缺失代价——多级缓存，为读取操作设定高于写入操作的优先级。
  - 减少命中时间——在索引缓存时避免地址转换。


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3 Cache优化——导致缺失的原因

- 缓存缺失的3个简单类别
  - 由2019年计算机系统结构领域最高奖（ACM Eckert Mauchly Award）获得者马克·D·希尔提出
  - 强制缺失（Compulsory）——首次访问的块不在缓存中，也被称为冷启动缺失
  - 容量缺失（Capacity）——缓存无法容纳程序执行期间所需要的全部块，一些块必然会被放弃，过后再读取，所以会在强制缺失之外发生容量缺失
  - 冲突缺失（Conflict）——如果块放置策略为组相联或者直接映射，则会有多数块被映射进一个组，组中的某个块将暂时被放弃，过后另行读取，于是在强制缺失、容量缺失之外发生冲突缺失
  - 多处理器场景，还有“第四个C”，即一致性Coherency缺失……


---

<style scoped>
  section { font-size: 12px; padding: 40px 60px; }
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
  h2 { font-size: 1.2em; }
  .cell table { font-size: 0.5em; }
  .grid { gap: 5px; }
  .grow { gap: 8px; }
  .cell ul { margin: 0 0 2px; padding-left: 1em; }
  .cell li { line-height: 1.05; margin: 0; }
  .cell table { font-size: 0.58em; table-layout: fixed; }
  th, td { padding: 0 1px; word-break: break-all; }
  .eq, .cap { margin: 2px 0; }
  .w1 { flex: 0 0 100.0%; }
  .w2 { flex: 1 1 0; }
</style>

## 5.3 Cache优化——导致缺失的原因

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>根据3C分类后的缓存缺失相对百分比</li><li style="margin-left:0.9em">强制缺失在无限缓存中发生</li><li style="margin-left:1.8em">与缓存大小无关</li><li style="margin-left:0.9em">容量缺失在全相联缓存中发生</li><li style="margin-left:1.8em">容量缺失率随容量的增加而降低</li><li style="margin-left:0.9em">冲突缺失在从全相联变为八路组相联、四路组相联乃至更小的相联度时发生</li><li style="margin-left:1.8em">冲突缺失率随相联度的增大而降低</li><li>注意：在不超过128KB时，大小为N的直接映射缓存的缺失率大约与大小为N/2的两路组相联缓存的缺失率相同。</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w2">
<table class="wide"><thead><tr><th>缓存大小（KB）</th><th>相联度</th><th>总缺失率</th><th>缺失率组成（相对百分比）</th><th></th><th></th><th></th><th></th><th></th></tr></thead><tbody><tr><td></td><td></td><td></td><td>强制缺失</td><td></td><td>容量缺失</td><td></td><td>冲突缺失</td><td></td></tr><tr><td>4</td><td>1</td><td>0.098</td><td>0.0001</td><td>0.1%</td><td>0.070</td><td>72%</td><td>0.027</td><td>28%</td></tr><tr><td></td><td>2</td><td>0.076</td><td>0.0001</td><td>0.1%</td><td>0.070</td><td>93%</td><td>0.005</td><td>7%</td></tr><tr><td></td><td>4</td><td>0.071</td><td>0.0001</td><td>0.1%</td><td>0.070</td><td>99%</td><td>0.001</td><td>1%</td></tr><tr><td></td><td>8</td><td>0.071</td><td>0.0001</td><td>0.1%</td><td>0.070</td><td>100%</td><td>0.000</td><td>0%</td></tr><tr><td>8</td><td>1</td><td>0.068</td><td>0.0001</td><td>0.1%</td><td>0.044</td><td>65%</td><td>0.024</td><td>35%</td></tr><tr><td></td><td>2</td><td>0.049</td><td>0.0001</td><td>0.1%</td><td>0.044</td><td>90%</td><td>0.005</td><td>10%</td></tr><tr><td></td><td>4</td><td>0.044</td><td>0.0001</td><td>0.1%</td><td>0.044</td><td>99%</td><td>0.000</td><td>1%</td></tr><tr><td></td><td>8</td><td>0.044</td><td>0.0001</td><td>0.1%</td><td>0.044</td><td>100%</td><td>0.000</td><td>0%</td></tr><tr><td>16</td><td>1</td><td>0.049</td><td>0.0001</td><td>0.1%</td><td>0.040</td><td>82%</td><td>0.009</td><td>17%</td></tr><tr><td></td><td>2</td><td>0.041</td><td>0.0001</td><td>0.2%</td><td>0.040</td><td>98%</td><td>0.001</td><td>2%</td></tr><tr><td></td><td>4</td><td>0.041</td><td>0.0001</td><td>0.2%</td><td>0.040</td><td>99%</td><td>0.000</td><td>0%</td></tr><tr><td></td><td>8</td><td>0.041</td><td>0.0001</td><td>0.2%</td><td>0.040</td><td>100%</td><td>0.000</td><td>0%</td></tr><tr><td>32</td><td>1</td><td>0.042</td><td>0.0001</td><td>0.2%</td><td>0.037</td><td>89%</td><td>0.005</td><td>11%</td></tr><tr><td></td><td>2</td><td>0.038</td><td>0.0001</td><td>0.2%</td><td>0.037</td><td>99%</td><td>0.000</td><td>0%</td></tr><tr><td></td><td>4</td><td>0.037</td><td>0.0001</td><td>0.2%</td><td>0.037</td><td>100%</td><td>0.000</td><td>0%</td></tr><tr><td></td><td>8</td><td>0.037</td><td>0.0001</td><td>0.2%</td><td>0.037</td><td>100%</td><td>0.000</td><td>0%</td></tr><tr><td>64</td><td>1</td><td>0.037</td><td>0.0001</td><td>0.2%</td><td>0.028</td><td>77%</td><td>0.008</td><td>23%</td></tr><tr><td></td><td>2</td><td>0.031</td><td>0.0001</td><td>0.2%</td><td>0.028</td><td>91%</td><td>0.003</td><td>9%</td></tr><tr><td></td><td>4</td><td>0.030</td><td>0.0001</td><td>0.2%</td><td>0.028</td><td>95%</td><td>0.001</td><td>4%</td></tr><tr><td></td><td>8</td><td>0.029</td><td>0.0001</td><td>0.2%</td><td>0.028</td><td>97%</td><td>0.001</td><td>2%</td></tr><tr><td>128</td><td>1</td><td>0.021</td><td>0.0001</td><td>0.3%</td><td>0.019</td><td>91%</td><td>0.002</td><td>8%</td></tr><tr><td></td><td>2</td><td>0.019</td><td>0.0001</td><td>0.3%</td><td>0.019</td><td>100%</td><td>0.000</td><td>0%</td></tr><tr><td></td><td>4</td><td>0.019</td><td>0.0001</td><td>0.3%</td><td>0.019</td><td>100%</td><td>0.000</td><td>0%</td></tr><tr><td></td><td>8</td><td>0.019</td><td>0.0001</td><td>0.3%</td><td>0.019</td><td>100%</td><td>0.000</td><td>0%</td></tr><tr><td>256</td><td>1</td><td>0.013</td><td>0.0001</td><td>0.5%</td><td>0.012</td><td>94%</td><td>0.001</td><td>6%</td></tr><tr><td></td><td>2</td><td>0.012</td><td>0.0001</td><td>0.5%</td><td>0.012</td><td>99%</td><td>0.000</td><td>0%</td></tr><tr><td></td><td>4</td><td>0.012</td><td>0.0001</td><td>0.5%</td><td>0.012</td><td>99%</td><td>0.000</td><td>0%</td></tr><tr><td></td><td>8</td><td>0.012</td><td>0.0001</td><td>0.5%</td><td>0.012</td><td>99%</td><td>0.000</td><td>0%</td></tr><tr><td>512</td><td>1</td><td>0.008</td><td>0.0001</td><td>0.8%</td><td>0.005</td><td>66%</td><td>0.003</td><td>33%</td></tr><tr><td></td><td>2</td><td>0.007</td><td>0.0001</td><td>0.9%</td><td>0.005</td><td>71%</td><td>0.002</td><td>28%</td></tr><tr><td></td><td>4</td><td>0.006</td><td>0.0001</td><td>1.1%</td><td>0.005</td><td>91%</td><td>0.000</td><td>8%</td></tr><tr><td></td><td>8</td><td>0.006</td><td>0.0001</td><td>1.1%</td><td>0.005</td><td>95%</td><td>0.000</td><td>4%</td></tr></tbody></table>
</div>
</div>
</div>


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
  .w1 { flex: 0 0 53.3%; }
  .w2 { flex: 0 0 45.1%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 5.3 Cache优化——不同缓存大小的总缺失率和缺失率组成

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>为了展示相联度的好处，可观察每次相联度下降时所导致的缺失率变化</li><li>一共有4类，其计算方式如下所示：</li><li style="margin-left:0.9em">八路——从全相联（无冲突）到八路相联时产生的冲突缺失</li><li style="margin-left:0.9em">四路——从八路相联到四路相联时产生的冲突缺失</li><li style="margin-left:0.9em">两路——从四路相联到两路相联时产生的冲突缺失</li><li style="margin-left:0.9em">一路——从两路相联到一路相联（直接映射）时产生的冲突缺失</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch5/img-010-5dc298901bdd.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch5/img-011-f51948d9bada.png" alt="">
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
</style>

## 5.3 Cache优化

- 对计算机架构师来说，理论上冲突缺失最容易避免，采用全相联组织就可以避免所有冲突缺失
  - 但是全相联的硬件实现成本非常高昂，可能会降低处理器频率，从而降低整体性能
- 针对容量缺失，除了增大缓存之外没有什么特效方法
  - 如果上一级存储器远小于程序所需要的容量，将造成频繁的替换
    - 会有相当一部分时间用于在两级之间移动数据，一般称为摆动
  - 这也意味着计算机的运行速度将更多地取决于低级存储器的速度，甚至还会因为缺失开销变得更慢
- 另外一种降低缺失率的方法是增大块，这可以降低强制缺失率
  - 但稍后将会看到，更大的块可能会增加其他类型的缺失
    - 增加命中时间或不命中开销……


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.1 降低缺失率——增大块大小以降低缺失率

- 降低缺失率最简单的方法是增大块
  - 局域性原则分为两个部分：时间局部性和空间局部性。较大的块可充分利用空间局部性。
- 块大小过大，缺失率会上升
- 较大的块也会提高缺失代价
  - 减少缓存中的块数，可能会提高冲突缺失率
  - 如果缓存很小，甚至还会提高容量缺失率


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.1 降低缺失率——实际缺失率随块大小的变化

- 不应将块大小增大到会提高缺失率的程度
  - 如果增加存储器平均访问时间，那降低缺失率也没有什么好处
  - 缺失代价的增加造成的性能损失还可能超过缺失率的下降带来的收益

| 块大小（Byte） | 缓存大小 |  |  |  |
|:---:|:---:|:---:|:---:|:---:|
|  | 4KB | 16KB | 64KB | 256KB |
| 16 | 8.57% | 3.94% | 2.04% | 1.09% |
| 32 | 7.24% | 2.87% | 1.25% | 0.70% |
| 64 | 7.00% | 2.64% | 1.06% | 0.51% |
| 128 | 7.78% | 2.77% | 1.02% | 0.49% |
| 256 | 9.51% | 3.29% | 1.15% | 0.49% |


---

## 5.3.1 降低缺失率——例题：存储器平均访问时间比较


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.1 降低缺失率——例题：存储器平均访问时间比较

- 本例中不同大小缓存的存储器平均访问时间随块大小的变化

| 块大小（Byte） | 缺失代价 | 缓存大小 |  |  |  |
|:---:|:---:|:---:|:---:|:---:|:---:|
|  |  | 4KB | 16KB | 64KB | 256KB |
| 16 | 82 | 8.027 | 4.231 | 2.673 | 1.894 |
| 32 | 84 | 7.082 | 3.411 | 2.134 | 1.588 |
| 64 | 88 | 7.160 | 3.323 | 1.933 | 1.449 |
| 128 | 96 | 8.469 | 3.659 | 1.979 | 1.470 |
| 256 | 112 | 11.651 | 4.685 | 2.288 | 1.549 |


---

## 5.3.1 降低缺失率——增大缓存以降低缺失率

- 降低容量缺失率最明显的方法是增大缓存
  - 如表5.5和图5.10中所列数据
- 明显的缺点
  - 可能延长命中时间
  - 增加成本和功耗
- 这一技术在片外缓存中尤其常用


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.1 降低缺失率——提高相联度以降低缺失率

- 采用相联度超过8的方案的实际意义不大
- 2:1 Cache经验规则
  - 容量为N的直接映射Cache的缺失率≈容量为N/2的两路组相联Cache的缺失率
  - 参考图5.10中小于128KB的缓存观测数据
- 提高相联度是以增加命中时间为代价
- 一般的，改善存储器平均访问时间的一个方面，常导致另一方面恶化
  - 增大块可以降低缺失率，但会提高缺失代价
  - 提高相联度可能延长命中时间
    - 然而加快处理器时钟周期时鼓励使用简单的缓存设计


---

## 5.3.1 降低缺失率——例题：提高相联度影响平均访问时间


---

## 5.3.1 降低缺失率——例题：提高相联度影响平均访问时间


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.1 降低缺失率——例题：提高相联度影响平均访问时间

- 以表5.5中的缺失率作为本例参数得出的存储器平均访问时间

| 缓存大小 （KB） | 相联度 |  |  |  |
|:---:|:---:|:---:|:---:|:---:|
|  | 一路 | 两路 | 四路 | 八路 |
| 4 | 3.44 | 3.25 | 3.22 | 3.28 |
| 8 | 2.69 | 2.58 | 2.55 | 2.62 |
| 16 | 2.23 | 2.40 | 2.46 | 2.53 |
| 32 | 2.06 | 2.30 | 2.37 | 2.45 |
| 64 | 1.92 | 2.14 | 2.18 | 2.25 |
| 128 | 1.52 | 1.84 | 1.92 | 2.00 |
| 256 | 1.32 | 1.66 | 1.74 | 1.82 |
| 512 | 1.20 | 1.55 | 1.59 | 1.66 |

- 粗体意味着这一时间长于左侧的时间，即较高的相联度延长了存储器平均访问时间。
- 注意：在本例中，我们没有考虑较慢时钟频率对程序其余部分的影响，因此低估了直接映射缓存的收益。


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.2 降低缺失开销——多级缓存

- 应把Cache做得更快？还是更大？
  - 答案：二者兼顾，再增加一级Cache
    - 第一级Cache(L1)小而快
    - 第二级Cache(L2)容量大
- 性能分析
  - 平均访存时间 ＝ 命中时间L1＋不命中率L1×不命中开销L1
  - 不命中开销L1 ＝ 命中时间L2＋不命中率L2×不命中开销L2
  - 平均访存时间 ＝ 命中时间L1＋不命中率L1×
  - （命中时间L2＋不命中率L2×不命中开销L2）


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.2 降低缺失开销——多级缓存

- 局部缺失率与全局缺失率
  - 局部缺失率＝该级Cache的缺失次数/到达该级Cache的访问次数
    - 例如：上述式子中的缺失率L2
  - 全局缺失率＝该级Cache的缺失次数/CPU发出的访存的总次数
  - 全局缺失率L2＝缺失率L1×缺失率L2
- 评价第二级Cache时，应使用全局缺失率这个指标
  - 指出了在CPU发出的访存中，究竟有多大比例是穿过各级Cache，最终到达存储器的
- 采用两级Cache时，每条指令的平均访存停顿时间：
  - 每条指令的平均存储器停顿时间
  - ＝ 每条指令的缺失数L1×命中时间L2＋
  - 每条指令的缺失数L2×缺失代价L2


---

## 5.3.2 降低缺失开销——例题：多级缓存中各级的性能表现


---

## 5.3.2 降低缺失开销——例题：多级缓存中各级的性能表现


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.2 降低缺失开销——多级缓存

- 对于第二级Cache，我们有以下结论：
  - 在第二级Cache比第一级 Cache大得多的情况下，两级Cache的全局不命中率和容量与和第二级Cache相同的单级Cache的不命中率非常接近。
  - 局部不命中率不是衡量第二级Cache的一个好指标，因此，在评价第二级Cache时，应用全局不命中率这个指标。
- 第二级Cache不会影响CPU的时钟频率，因此其设计有更大的考虑空间
  - 两个问题：
    - 它能否降低CPI中的平均访存时间部分？
    - 它的成本是多少？


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.2 降低缺失开销——多级缓存

- 第二级Cache的参数
  - 容量——第二级Cache的容量一般比第一级的大许多
    - 大容量意味着第二级Cache可能实际上没有容量不命中，几乎只剩下一些强制性不命中和冲突不命中。
  - 相联度——第二级Cache可采用较高的相联度
  - 块大小——第二级Cache可采用较大的块
    - 如64、128、256字节
    - 为减少平均访存时间，可以让容量较小的第一级Cache采用较小的块，而让容量较大的第二级Cache采用较大的块。
- 需要考虑的另一个问题：多级包容性
  - 第一级Cache中的数据是否总是同时存在于第二级Cache中？


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.2 降低缺失开销——使读取缺失的优先级高于写入缺失

- Cache中的写缓冲器导致对存储器访问的复杂化
  - 在读不命中时，所读单元的最新值有可能还在写缓冲器中，尚未写入主存
  - 解决问题的方法(读不命中的处理)
    - 推迟对读不命中的处理（缺点：读不命中的开销增加）
    - 检查写缓冲器中的内容
  - 在写回法Cache中，也可采用写缓冲器


---

## 5.3.2 降低缺失开销——缓存中的“写后读”数据冲突


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.3 减少命中时间

- 命中时间直接影响到处理器的时钟频率
- 在当今的许多计算机中，往往是Cache的访问时间限制了处理器的时钟频率
  - 容量小、结构简单的Cache
    - 硬件越简单，速度就越快
    - 应使Cache足够小，以便可以与CPU一起放在同一块芯片上
  - 某些设计采用了一种折衷方案
    - 把Cache的标识放在片内，而把Cache的数据存储器放在片外


---

## 5.3.3 减少命中时间——虚拟Cache

- 物理Cache
  - 使用物理地址进行访问的传统Cache
  - 标识存储器中存放的是物理地址，进行地址检测也是用物理地址
  - 缺点：地址转换和访问Cache串行进行，访问速度很慢

- 物理Cache存储系统


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.3 减少命中时间——虚拟Cache

- 虚拟Cache
  - 可以直接用虚拟地址进行访问的Cache
  - 标识存储器中存放的是虚拟地址，进行地址检测用的也是虚拟地址
  - 优点：
    - 在命中时不需要地址转换，省去了地址转换的时间
    - 即使不命中，地址转换和访问Cache也是并行进行的，其速度比物理Cache快很多


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3.3 减少命中时间——虚拟Cache

- 并非都采用虚拟Cache(为什么?)
  - 虚拟Cache的清空问题
    - 解决方法：在地址标识中增加PID字段(进程标识符)
    - 三种情况下不命中率的比较
      - 单进程，PIDs，清空
      - PIDs与单进程相比：＋0.3％～＋0.6％
      - PIDs与清空相比：  －0.6％～－4.3%
  - 同义和别名
    - 解决方法：反别名法、页着色

![w:400](images/ca-ch5/img-012-8bf7555f96ad.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.3 Cache优化——缓存优化小结

| 技术 | 命中时间 | 缺失代价 | 缺失率 | 硬件复杂度 | 备注 |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 增大块大小 |  | - | + | 0 | 微小，Pentium使用128字节 |
| 增大缓存 | - |  | + | 1 | 广泛应用，特别是对L2缓存 |
| 提高相联度 | - |  | + | 1 | 广泛应用 |
| 采用多级缓存 |  | + |  | 2 | 昂贵的硬件，若L1块大小≠L2块大小，广泛应用 |
| 读操作优先于写操作 |  | + |  | 1 | 广泛应用 |
| 避免在缓存索引期间进行地址转换 | + |  |  | 1 | 广泛应用 |

- * 从整体上来说，一项技术只能改善一个因素。"+"意味着该技术对该因素有改进，"-"意味着其对该因素有伤害，空白表示没有影响。复杂度是主管的，"0"表示 容易，"3"表示 富挑战性。


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.4 虚拟内存

- 虚拟存储器是“主存—辅存”层次进一步发展的结果
- 虚拟存储器可以分为两类：页式和段式
  - 页式虚拟存储器把空间划分为大小相同的块
  - 段式虚拟存储器则把空间划分为可变长的块
  - 页面是对空间的机械划分，而段则往往是按程序的逻辑意义进行划分

- 逻辑上位于相邻虚拟地址空间中的程序

- 页大小通常固定为4096～8192字节，而段大小是变化的。任意处理器所支持的最大段范围为216字节～232字节，最小段仅有1字节


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.4 虚拟内存——缓存和虚拟存储器的参数取值范围

- 有关虚拟存储器的一般性存储器层次结构思想与缓存类似
  - 也有许多参数不同

| 参数 | 第一级缓存 | 虚拟内存 |
|:---:|:---:|:---:|
| 块（页）大小 | 16～128字节 | 4096～65536字节 |
| 命中时间 | 1～3时钟周期 | 100～200时钟周期 |
| 缺失代价 | 8～200时钟周期 | 106～107时钟周期 |
| 访问时间 | 6～160时钟周期 | 8×105～8×106时钟周期 |
| 传输时间 | 2～40时钟周期 | 2×105～2×106时钟周期 |
| 缺失率 | 0.1%～10% | 0.00001%～0.001% |
| 地址映射 | 物理地址：25～45bit缓存地址：14～20bit | 虚拟地址：32～64bit物理地址：25～45bit |


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.4 虚拟内存——缓存与虚拟存储器之间还有一些其他区别

- 缓存与虚拟存储器之间还有一些其他区别
  - 发生缓存缺失时的替换主要由硬件控制，而虚拟存储器替换主要由操作系统控制
    - 缺失代价越大，正确做出决定就显得越重要
    - 所以操作系统可以参与其中，花费一些时间来决定要替换哪些块
  - 处理器地址的大小决定了虚拟存储器的大小，但缓存大小与处理器地址大小无关
  - 除了在层次结构中充当主存储器的低一级后援存储之外，辅助存储还用于文件系统
    - 事实上，文件系统占用了大多数辅助存储，它通常不在地址空间中


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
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
  .w1 { flex: 0 0 59.2%; }
  .w2 { flex: 0 0 39.2%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 5.4.1 存储器层次结构

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">重温存储器层次结构的4个问题</p>
<ul><li style="margin-left:0.9em">块可以放在主存储器的什么位置？</li><li style="margin-left:1.8em">虚拟存储器的缺失代价涉及外存储设备的访问，代价非常高</li><li style="margin-left:0.9em">如果一个块在主存储器中，如何找到它？</li><li style="margin-left:1.8em">分页和分段都依靠一种按页号或段号索引的数据结构，这种数据结构包含块的物理地址</li><li style="margin-left:0.9em">在虚拟存储器缺失时应当替换哪个块？</li><li style="margin-left:1.8em">操作系统的最高指导原则是将页错误降至最低</li><li style="margin-left:1.8em">几乎所有操作系统都采取LRU这一指导原则</li><li style="margin-left:0.9em">在写入时发生了什么？</li><li style="margin-left:1.8em">上下两级存储器在访问时间上存在巨大差异</li><li style="margin-left:1.8em">总是采用写回策略</li></ul>
</div>
<div class="cell w2">
<ul><li>如果虚拟地址为32位、4 KB页、每个页表项（Page Table Entry，PTE）大小为4字节，则页表的大小为</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w3">
<p class="cap">即4 MB</p>
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.4.2 快速地址变换

- 地址变换缓冲器TLB
  - TLB是一个专用的高速缓冲器，用于存放近期经常使用的页表项
  - TLB中的内容是页表部分内容的一个副本
  - TLB也利用了局部性原理
- TLB中的项由两部分构成：标识和数据
  - 标识中存放的是虚地址的一部分。
  - 数据部分中存放的则是物理页帧号、有效位、存储保护信息、使用位、修改位等。


---

## 5.4.2 快速地址变换

- AMD Opteron的数据TLB的组织结构
  - 包含40个项
  - 采用全相联映象
  - AMD Opteron的地址转换过程
- 一般TLB比Cache的标识存储器更小、更快
  - 保证TLB的读出操作不会使Cache的命中时间延长


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 5.4.3 页大小

- 页大小的选择问题
- 即：在偏向较大页与偏向较小页之间进行平衡的问题
  - 页表的大小与页大小成反比
    - 因此，增大页的大小可以节省存储器（或其他用于存储器映射的资源）
  - 在5.3.1节中曾经提到，分页较大时，可以允许缓存命中时间较短的较大缓存
  - 与传递较小页相比，通过向辅助存储传递较大页（有可能通过网络）的效率更高一些
  - TLB项目的数量受限
    - 所以分页较大意味着可以高效地映射更多存储器，从而可以降低TLB缺失数量


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 本章附录

- 附录 E 进一步介绍了内存系统相关的高级内容，并按照本章相关主题进行了分类
  - 延伸5.3.3节介绍如何避免在索引缓存期间进行地址转换，以缩短命中时间（附录 E.1）
  - 缓存优化小结，总结5.3.1、5.3.2、5.3.3各小节主要内容（附录 E.2）
  - 虚拟存储器和缓存（附录 E.3）


---

## 本章小结

本章知识结构回顾：

- 5.1 内存系统概述
- 5.2 Cache机制
- 5.3 Cache优化
- 5.4 虚拟内存


---

<!-- _class: lead -->

## 习题
