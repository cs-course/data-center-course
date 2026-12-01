---
marp: true
theme: gaia
title: 计算机系统结构
math: katex
paginate: true
---

# 第8章 多处理器

<!-- _class: lead -->

**施展**
武汉光电国家研究中心 & 计算机学院
华中科技大学

---

## 学习目标

- 掌握多处理器概念和基本结构
- 掌握多处理器中的互连网络架构及性能分析
- 掌握缓存一致性概念及监听一致性协议原理
- 掌握同步概念及其实现方式
- 理解存储顺序一致性概念


---

## 主要内容

- 8.1 多处理器概念
- 8.2 互连网络
- 8.3 缓存一致性概念
- 8.4 同步
- 8.5 存储顺序一致性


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
  .w1 { flex: 0 0 59.7%; }
  .w2 { flex: 0 0 38.8%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 8.1  多处理器概念

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>单处理器性能提升速率减缓，近年年增长率仅为2.9%，单处理器性能有限；通过增加处理器个数或者处理器核数增加整体计算能力；2003年之后，从低端到高端的各类处理器普遍采用多核、多处理器体系结构</li><li>多处理器属于MIMD模型，其每个核/处理器是通用的，可以独立执行程序，提供线程级并行（Thread-Level Parallelism，TLP) ，共享网络和全局多级存储（缓存、内存和外存）连接在一起</li><li>多处理器通过两种不同的软件模型来开发TLP</li><li style="margin-left:0.9em">任务级并行处理（Job-Level Parallelism，JLP） ：运行一组紧密耦合的线程，协同完成同一项任务</li><li style="margin-left:0.9em">请求级并行(Request-Level Parallelism，RLP) 执行可能由一或多位用户发起的多个相对独立的进程</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-000-a5c56709abf8.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch8/img-001-3a4a45cb6d4a.png" alt="">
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
  section { font-size: 16px; }
  ul { margin: 0; }
  li { margin: 0.1em 0; line-height: 1.25; }
  table { font-size: 0.72em; margin: 0.2em auto; }
  th, td { padding: 1px 5px; }
  img { max-height: 270px; }
</style>

## 8.1.1  多处理器体系结构-1结构

- 多处理器体系结构可以从其存储器物理组织结构进行分类：集中式共享存储器结构和分布式存储器结构

![w:400](images/ca-ch8/img-003-5617730361f8.png)

![w:400](images/ca-ch8/img-002-4be6dbaede10.png)

- 分布式共享存储结构（Distributed Shared Memory，DSM)通过高速互连网络连接多个处理器结点，其中每个处理器结点包含：独立的处理器、存储器、I/O和网络接口，处理器能够共享分散式存储器

- 集中式共享存储器的多处理器结构也称为对称（共享存储器）多处理器（symmetric shared-memory multiprocessors，SMP)结构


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
  .w1 { flex: 0 0 47.6%; }
  .w2 { flex: 0 0 50.8%; }
</style>

## 8.1.1  多处理器体系结构-2存储编址模式

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>从存储地址逻辑空间组织结构方面进行分类。这是程序员能够看到的存储地址空间。总体分为两类：全局共享地址空间和独立分布式地址空间</li><li>全局共享地址空间优势：1.能够与常用的对称式多处理机很好的配合；2.易于编程，采用单一存储空间模型开发应用程序，而把重点放到解决对性能影响较大的数据访问上；3.简化编译器设计；4.当通信数据量较小时，通信开销较低，带宽利用较好。5.可以采用Cache机制来减少远程通信的频度，减少了通信延迟以及对共享数据的访问冲突</li><li>独立分布式内存地址空间结构是指整个系统的存储地址空间是由多个独立内存编址空间构成。即使对于物理共享的存储器，也可以在逻辑上把物理存储器，划分为多个独立编址区域，分配给不同的节点管理。而对于分布式、存储器多处理机，可以让不同结点中的地址空间之间保持逻辑上的相互独立，这样每个结点中的存储器只能由本地的处理器进行访问，远程的处理器不能直接对其进行访问</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-004-e8bc3a1c51c3.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.1.1  多处理器体系结构-3处理器通信机制

- 处理器通信机制分为两类：共享存储器通信机制和消息传递通信机制
- 共享存储通信机制是基于全局共享地址空间，各个处理器用load和store指令对全局共享的存储地址进行存储-载入操作
- 消息传递通信机制是基于独立地址空间，处理器访问各个独立存储空间时，需要显式地传递消息
- 分为同步消息传递和异步消息传递：
  - 同步消息传递，当请求处理器发送一个消息后一直要等到应答完成，它才继续运行
  - 异步消息传递，当请求处理器发送一个消息后可以处理其他事情，数据发送方在得到所需数据后，通知请求处理器进行后续处理
  - 消息传递通信机制的主要优点有四点：1. 硬件简单。2.通信显式，容易分析通信开销。3.显式通信可以让编程者参与开发并行程序。4.同步操作很自然地与发送消息关联，减少同步错误的可能性
- 在共享存储器上也可以支持消息传递，这相对简单。而在消息传递的硬件上支持共享存储器就困难得多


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
  .w1 { flex: 0 0 57.8%; }
  .w2 { flex: 0 0 40.6%; }
</style>

## 8.1.1  多处理器体系结构-4处理器通信机制

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>早期，多个处理器和存储器通过共享总线互连，是典型的SMP结构</li><li>近年，多核处理器迅速发展，多个核心也通过共享总线互连。目前大多数多核多路高性能服务器中，往往采用NUMA结构，前端总线（QPI）实现CPU之间的互连</li><li>CPU通过内存总线和内存直接相连</li><li>CPU通过I/O总线连接高速设备，这些总线控制器都集成到处理器中</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-005-b59bed006f77.png" alt="">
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

## 8.1.2  并行处理的挑战

- 并行较难实现
  - 程序内部并行度可能有限
  - 处理器之间通信的成本较高

![w:880](images/ca-ch8/img-006-e6c9f98aa482.png)


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.1.2  并行处理的挑战

- 并行较难实现
  - 程序内部并行度可能有限
  - 处理器之间通信的成本较高

![w:794](images/ca-ch8/img-007-b64ab134176b.png)


---

## 8.1.2  并行处理的挑战

- 并行度不足、远程通信开销大是多处理器性能提升的难点

![w:434](images/ca-ch8/img-008-4fa8ad7e3d38.png)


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
  .w1 { flex: 0 0 49.1%; }
  .w2 { flex: 0 0 49.4%; }
</style>

## 8.2  互连网络-8.2.1互联网络概念

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>互联网络是计算机部件、计算机节点或计算机系统之间的链接</li><li>可能连接CPU处理器内的多个核、多个CPU处理器、CPU处理器和内存器、一个CPU内存和其他CPU内存、多个计算机、甚至多个计算机网</li><li>是SIMD计算机和MIMD计算机的关键组成部分，理解互联网络能够更好的设计和评价计算机系统</li><li>互连网络的主要设计目标是：在成本、能耗等约束下，在尽可能短的时间内传输更可能多的数据，避免成为系统的瓶颈</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-009-cb7c4d0c751f.png" alt="">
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

## 8.2.1互连网络概念-1互连网络分类

- 分为四种互连网络，片上网络（On-chip networks ，OCNs），系统/存储区域网（System/storage area networks，SANs），局域网（Local area networks，LANs）和广域网（Wide area networks，WANs）
- 片上网络(OCN),也称为片上网络(NoC)，主要用于芯片内微架构内功能单元的互连，包括片内寄存器文件、缓存、计算模块以及功能IP模块
- 系统/存储区域网络(System/storage area networks,SAN),用于多处理器之间、处理器-内存互连。也用于连接服务器和数据中心环境中的存储和I/O组件
- 局域网(Local area networks,LAN),用于在机房、整个建筑物或校园环境中互连计算机。可以将PC互连成集群
- 广域网(Wideareanetworks,WAN)连接分布在全球的计算机系统，这需要互联网络支持


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.1互连网络概念-2互联网络性能

- 互连网络的性能指标
  - 评估互连网络性能的两个基本指标：时延和带宽
- 1.通信时延
  - 指从源结点到目的结点传送一条消息所需的总时间。
  - =软件开销+通道时延+选路时延+竞争时延
- 2.网络时延
  - 通道时延与选路时延的和。
  - 由网络硬件特征决定，与程序行为和网络传输状态无关。


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.1互连网络概念- 2互联网络性能-延迟和带宽

- 我们进一步给出通信延迟的构成。如图所示，节点A通过互连网络传输一个数据包给节点B。从发送端节点A来看，首先花一段时间准备传输数据包，例如数据打包，也就是发送开销；之后它把这个包通过自己的端口发送出去，从它的角度来看，网络传输时间为数据包大小除以实际带宽。从接收端节点B来看，节点A发送的第一字节需要通过网络才能到达，这段时间称为飞行时间；之后它需要依次一个字节一个字节的接收所有的数据，这就是接收端的网络传输时间；然后进一步进行数据包处理，例如解包，称之为接收开销。因此总的通信延迟等软件开销加上网络延迟，前者包含发送和接收开销；后者包括飞行时间和网络传输延迟。再给大家一个直观的例子，一个片上网络，节点处理数据包处理开销位5ns，飞行时间为0.025ns，网络传输时间为50ns，则一次通讯延迟为60.025ns。


---

## 8.2.1互连网络概念- 2互联网络性能-例题

![w:472](images/ca-ch8/img-010-02ed84e20229.png)


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-1网络拓扑-互联网络的结构参数

- 网络拓扑结构可以使用图表示，通过有向边或无向边描述节点间的连接关系。互连网络的结构特征可以从分析相应的拓扑图特征得出
- 网络拓扑结构的几个关键参数：
  - 网络规模：网络中结点的个数
    - 表示该网络所能链接的部件的数量
  - 结点度：与结点相连接的边数，也就是通道数，可以进一步分为入度和出度
    - 进入结点的边叫入度
    - 从结点出来的边叫出度


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-1网络拓扑-互联网络的结构参数

- 结点距离：网络中任意两个结点间通路所经历边数的最小值
  - 网络直径D：网络中任意两结点间距离的最大值
    - 网络直径应当尽可能地小
  - 等分宽度b：当把一个N结点网络切分为结点数相同的两部分时，在各种可能的切法中。沿切口边数的最小值
    - 线等分宽度：B=b×w，w为通道宽度（用位表示）
    - 该参数主要反映了网络最大流量
  - 对称性：如果从任何结点看，网络拓扑结构都相同的，就称为对称网络。
    - 对称网络比较容易实现，编程也比较容易


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-2互连函数

- 互联网络可以看成是输入节点到输出节点之间额一组互连映射关系，这种关系可以用互联函数来进行形式化表示。在互联函数f的作用下，输入端x连接到输出端f(x)
- 变量x：输入（设x=0，1，…，N－1）
- 函数f(x)：输出
- 互连函数反映了网络输入数组和输出数组之间对应的置换关系或排列关系（置换函数或排列函数）


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-2互连函数

- 互连函数有多种表示方式，如下例所示：
- 一个网络通过开关切换可以形成多个映射关系，所以要用“互连函数族”来定义一个网络。

![w:744](images/ca-ch8/img-011-c7b15a232181.png)


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-2互连函数

- 互联函数f(x)采用循环表示
- j称为该循环的长度
  - 即：（x0 x1 x2 … xj-1）
  - 表示： f(x0)=x1，f(x1)=x2，…，f(xj-1)=x0
- 互连设n=log2N，则可以用n位二进制来表示N个输入端和输出端的二进制地址，互连函数表示为：
- f（xn-1xn-2…x1x0）


---

## 8.2.2互连网络结构-2互连函数-交换函数

![w:640](images/ca-ch8/img-012-385b63a8a761.png)

![w:576](images/ca-ch8/img-013-210850d57540.png)


---

## 8.2.2互连网络结构-2互连函数-交换函数

![w:672](images/ca-ch8/img-014-0932ea64216b.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-2互连函数-均匀洗牌函数

- 均匀洗牌函数σ：将输入端分成数目相等的两半，按类似均匀混洗扑克牌的方式，交叉地连接到输出端，也称为混洗函数。shuffle函数就是把输入端的二进制编号循环左移一位

![w:813](images/ca-ch8/img-015-1fef8d868857.png)

![w:217](images/ca-ch8/img-016-6cabf230eb63.png)


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-2互连函数-均匀洗牌函数

- 子函数和超函数
  - 互连函数（设为s）的第k个子函数：把s作用于输入端的二进制编号的低k位。
  - 互连函数（设为s）的第k个超函数：把s作用于输入端的二进制编号的高k位。
- 例如：对于均匀洗牌函数
  - 第k个子函数：
  - 即把输入端的二进制编号中的低k位循环左移一位
  - 第k个超函数：
  - 即把输入端的二进制编号中的高k位循环左移一位。

![w:560](images/ca-ch8/img-017-d82cb87ebe97.png)

![w:560](images/ca-ch8/img-018-681a1ac98f71.png)


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-2互连函数-均匀洗牌函数

- 逆函数
  - 对于任意一种函数f(x)，如果存在g(x)，使得
  - f(x)×g(x)=I(x)
  - 则称g(x)是f(x)的逆函数，记为f-1(x)。
  - f-1(x)= g(x)
- 逆均匀洗牌函数：将输入端的二进制编号循环右移一位而得到所连接的输出端编号。
  - 互联函数：
  - 逆均匀洗牌是均匀洗牌的逆函数

![w:560](images/ca-ch8/img-019-f2555f88f78a.png)


---

## 8.2.2互连网络结构- 2互连函数-均匀洗牌函数

- N =8 的均匀洗牌和逆均匀洗牌函数

![w:664](images/ca-ch8/img-020-d1d6025bbe33.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构- 2互连函数-均匀洗牌函数

- 当N =8时，有：

![w:495](images/ca-ch8/img-021-be520f0d4974.png)

![w:531](images/ca-ch8/img-022-1f70fd7ada27.png)


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构- 2互连函数-碟式函数（β）

- 4.蝶式函数（β）
  - 蝶式互联函数：把输入端的二进制编号的最高位与最低位互换位置，便得到了输出端的编号。
  - 第k个子函数：
  - 第k个超函数
  - 蝶式变换与交换变换的多级组合是构成多级立方体网络的基础。

![w:834](images/ca-ch8/img-023-919f35dee2d4.png)

![w:880](images/ca-ch8/img-024-9cff2257b4e1.png)


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构- 2互连函数-反位序函数

- 5.反位序函数
  - 反位序函数：将输入端二进制编号的位序颠倒过来求得相应输出端的编号。
  - 第k个子函数：
  - 第k个超函数

![w:591](images/ca-ch8/img-025-5b21c7842590.png)

![w:880](images/ca-ch8/img-026-cda1a199384c.png)

![w:880](images/ca-ch8/img-027-80f5cff51b54.png)


---

## 8.2.2互连网络结构- 2互连函数-N=8的蝶式函数和反位序函数

![w:574](images/ca-ch8/img-028-3970a094a59b.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构- 2互连函数-移数函数

- 6.移数函数
  - 移数函数：将各输入端都错开一定的位置（模N）后连到输出端。

![w:880](images/ca-ch8/img-029-2f38c9a00e80.png)

![w:575](images/ca-ch8/img-030-d3e6fec9e8c1.png)


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构- 2互连函数-PM2I函数

- 7.PM2I函数（加减2^i函数）
  - P和M分别表示加和减，2I表示2i。
  - PM2I函数：一种移数函数，将各输入端都错开一定的位置（模N）后连到输出端。
  - 互连函数
  - PM2I互连网络共有2n个互连函数。

![w:640](images/ca-ch8/img-031-10347d00b858.png)


---

## 8.2.2互连网络结构- 2互连函数-PM2I函数

- 当N=8时，有6个PM2I函数：

![w:490](images/ca-ch8/img-032-fe5a2e98c52f.png)


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构- 2互连函数-例题解析

- 现有16个处理器，编号分别为0，1，…，15，用一个N=16的互连网络互连。处理器i的输出通道连接互连网络的输入端i，处理器i的输入通道连接互连网络的输出端i。当该互连网络实现的互连函数分别为：
- 时，分别给出与第13号处理器所连接的处理器号

![w:223](images/ca-ch8/img-033-72848c1a8be7.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构- 2互连函数-例题解析

- 解：（1）由                                                                     ，
- 得Cube3（1101）= 0101，即处理器13连接到处理器5。
- 令Cube3（ x3x2x1x0 ） = 1101，得x3x2x1x0= 0101，故与处理器13相连的
- 是处理器5。
- 所以处理器13与处理器5双向互连。
- （2）由PM2+3 = j+23 mod 16，得PM2+3 （13）= 13+23 = 5， 即处理器13
- 连接到处理器5。
- 令PM2+3（j）= j+23 mod 16 =13，得j= 5，故与处理器13相连的是处理器5。
- 所以处理器13与处理器5双向互连。
- （3）由PM2-0（j）= j-20 mod 16，得PM2-0（13）= 13-20 = 12，即处理器
- 13连接到处理器12。
- 令PM2-0（j）= j-20 mod 16 =13，得j= 14，故与处理器13相连的是处理器14。
- 所以处理器13连至处理器12，而处理器14连至处理器13。


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构- 2互连函数-例题解析

- （4）由σ(x3x2x1x0)= x2x1x0x3，得σ(1101)= 1011，即处理器13连
- 接到处理器11。
- 令σ(x3x2x1x0)= 1101，得x3x2x1x0= 1110，故与处理器13相连的
- 是处理器14。
- 所以处理器13连至处理器11，而处理器14连至处理器13。
- （5）由σ(σ(x3x2x1x0))= x1x0x3x2，得σ(σ(1101))= 0111，即处理
- 器13连接到处理器7。
- 令σ(σ(x3x2x1x0))= 1101，得x3x2x1x0= 0111，故与处理器13相连
- 的是处理器7。
- 所以处理器13与处理器7双向互连。


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络

- 互连网络通常可以分为两大类：
  - 静态互连网络
    - 各结点之间有固定的连接通路、且在运行中不能改变的网络。
  - 动态互连网络
    - 由交换开关构成、可按运行程序的要求动态地改变连接状态的网络。
- 下面介绍几种静态互连网络。
- （其中：N表示结点个数）


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-线性阵列

- 1.线性阵列是一维线性网络，N个结点用N-1个两两连接的链路连成一串。
  - 端结点的度为1，其余结点的度为2
  - 网络直径为N-1
  - 等分宽度b=1

![w:346](images/ca-ch8/img-034-c5c68df47e2f.png)


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-环和带弦环

- 2.环形结构：线性阵列首尾相连。有单向环，双向环，是一种对称互连结构
  - 结点的度都是2，等分宽度b=2
  - 双向环：网络直径为N/2
  - 单向环：网络直径为N-1

![w:273](images/ca-ch8/img-035-0f2bec50f279.png)


---

## 8.2.2互连网络结构-3静态互连网络-环和带弦环

- 带弦环：增加的链路愈多，结点度愈高，网络直径就愈小。

![w:541](images/ca-ch8/img-036-50dcb6cb3f46.png)


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-全连接网络

- 全连接网络
    - 结点度：15
    - 直径：1

![w:260](images/ca-ch8/img-037-4b0bd9f99406.png)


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
  .w2 { flex: 0 0 35.8%; }
</style>

## 8.2.2互连网络结构-3静态互连网络-循环移数网络

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">3.循环移数网络</p>
<ul><li style="margin-left:0.9em">通过在环上每个结点到所有与其距离为2的整数幂的结点之间都增加一条附加链而构成。</li></ul>
<p class="eq">一般地，如果｜j-i｜=2r（r=0,1,2,…,n-1，n=log2N），则结点i与结点j连接。</p>
<ul><li style="margin-left:0.9em">结点度：2n－1</li><li style="margin-left:0.9em">直径：n/2</li></ul>
<p class="eq" style="margin-left:0.9em">网络规模N=2n</p>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-038-d3876126e990.png" alt="">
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

## 8.2.2互连网络结构-3静态互连网络-树形和星形

- 4.树形结构：图(a)是一颗5层31个结点的二叉树。对于有N=2k-1个结点，k层的完全平衡的二叉树，最大结点度为3，直径为2(k-1)，等分宽度b=1
- 星形结构：如图(b)，结点度较高，为N-1。直径较小，为常数2，等分宽度b=N/2向下取整
- 5.胖树结构：图(c)，整体结构和二叉树结构类似，但是越往上层，相应的链路带宽也越高。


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
  .w1 { flex: 0 0 72.6%; }
  .w2 { flex: 0 0 25.9%; }
</style>

## 8.2.2互连网络结构-3静态互连网络-网络型和环网型

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="eq">6.网络型和环网形：图（a）是一个3×3的网格形网络。对于规模为N=n×n的2维网格形网络，</p>
<ul><li style="margin-left:0.9em">内部结点的度是4</li><li style="margin-left:0.9em">边结点的度是3</li><li style="margin-left:0.9em">角结点的度是2</li></ul>
<p class="eq" style="margin-left:0.9em">网络直径D=2（n-1）</p>
<ul><li style="margin-left:0.9em">等分宽度为n。</li></ul>
<p class="eq">一个由N=nk 个结点构成的k维网格形网络（每维n个结点）的内部结点度d=2k，网络直径D=k(n-1) 。</p>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-039-a40a4106f9f6.png" alt="">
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

## 8.2.2互连网络结构-3静态互连网络-网络型和环网型

- Illiac网络 ，名称来源于采用了这种网络的Illiac Ⅳ计算机
- 与2维网格形网络结构相比，它把每一列的两个端结点分别连接起来，再把所有行的依次首尾相连为一长串。
- 对于规模为n×n的Illiac网络：
  - 所有结点的度都为4
  - 网络直径n-1，只有纯网格形网络直径的一半。
  - 等分宽度：2n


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
  .w1 { flex: 0 0 74.1%; }
  .w2 { flex: 0 0 24.3%; }
</style>

## 8.2.2互连网络结构-3静态互连网络-网络型和环网型

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">环网</p>
<ul><li>它把Illiac网络结构每一列的两个端结点连接起来。</li><li>不同处是，它把每一行的两个端结点分别连接起来，而不是把所有行串在一起。是环形和网格形组合。</li></ul>
<p class="eq">对于n×n的环网形网</p>
<ul><li style="margin-left:0.9em">结点度4</li></ul>
<p class="eq" style="margin-left:0.9em">网络直径2×n/2</p>
<p class="eq" style="margin-left:0.9em">等分宽度b=2n。</p>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-040-309619772d46.png" alt="">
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

## 8.2.2互连网络结构-3静态互连网络-超立方体

- 7.超立方体
  - 一种二元n-立方体结构
  - 一般来说，一个二元n-立方体由N=2n 个结点组成，它们分布在n维上，每维有两个结点。

![w:640](images/ca-ch8/img-041-43b497c2bac2.png)


---

## 8.2.2互连网络结构-3静态互连网络-超立方体

- 7.超立方体
  - 为实现一个n-立方体，只要把两个（n－1）立方体中相对应的结点用链路连接起来即可。共需要2n-1条链路。
  - n-立方体中结点的度都是n，直径也是n，等分宽度为b=N/2 。


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-带环立方体

- 8.带环立方体（简称3-CCC）
  - 把3-立方体的每个结点换成一个由3个结点构成的环而形成的。

![w:613](images/ca-ch8/img-042-67f1ac3f13ef.png)


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-带环立方体

- 8.带环k-立方体（简称k-CCC）
  - k-立方体的变形，它是通过用k个结点构成的环取代k-立方体中的每个结点而形成的
  - 网络规模为N=k×2k
  - 网络直径为D=2k-1+k/2
    - 比k-立方体的直径大一倍
  - 等分宽度为b=N/（2k）


---

## 8.2.2互连网络结构-3静态互连网络-k元n-立方体

- 9.k元n-立方体

![w:351](images/ca-ch8/img-043-7fec25e7abf1.png)


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-k元n-立方体

- 9.k元n-立方体
  - 环形、网格、环网形、二元n-立方体（超立方体）和Omega网络都是k元n-立方体网络系列的拓扑同构体。
  - 在k元n-立方体网络中，参数n是立方体的维数，k是基数，即每一维上的结点个数。
    - N=kn，（             ，n=logkN）
  - k元n-立方体的结点可以用基数为k的n位地址A =a1a2…an来表示。
    - 其中ai表示该结点在第i维上的位置
  - 通常把低维k元n-立方体称为环网，而把高维k元n-立方体称为超立方体。

![w:260](images/ca-ch8/img-044-8a421ee4f840.png)


---

## 8.2.2互连网络结构-3静态互连网络-静态互连网络特征一览表

![w:464](images/ca-ch8/img-045-e60b7166b2e9.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  img { max-height: 190px !important; }
  li { line-height: 1.1; margin: 0; }
  .cell li { line-height: 1.1; margin: 0; }
  .grid { gap: 6px; }
  .grow { gap: 9px; }
  section { font-size: 16px; }
  ul { margin: 0; }
  li { margin: 0.1em 0; line-height: 1.25; }
  table { font-size: 0.72em; margin: 0.2em auto; }
  th, td { padding: 1px 5px; }
  img { max-height: 270px; }
</style>

## 8.2.2互连网络结构-3静态互连网络-例题

- 例 已知有16个处理器用Illiac网络互连，写出Illiac网络的互连函数，给出表示任何一个处理器PUi（0≤i≤15）与其他处理器直接互连的一般表达式。

![w:349](images/ca-ch8/img-046-88093ffd4813.png)

![w:349](images/ca-ch8/img-046-88093ffd4813.png)


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-例题

- 解： Illiac网络连接的结点数N=16，组成4×4的阵列。每一列的4个处理器互连为一个双向环，第1列～第4列的双向环可分别用循环互连函数表示为：
- （0  4  8  12） 	（12  8  4  0）
- （1  5  9  13） 	（13  9  5  1）
- （2  6  10  14） 	（14  10  6  2）
- （3  7  11  15） 	（15  11  7  3）
- 传送方向为顺时针的4个单向环的循环互连函数可表示为：
- 传送方向为逆时针的4个单向环的循环互连函数可表示为：

![w:560](images/ca-ch8/img-048-8b3f4647a277.png)

![w:400](images/ca-ch8/img-049-7f6fdb53add8.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-例题

- 16个处理器由Illiac网络的水平螺线互连为一个双向环，用循环
- 互连函数表示为：
- （0  1  2  3  4  5  6  7  8  9  10  11  12  13  14  15）
- （15  14  13  12  11  10  9  8  7  6  5  4  3  2  1  0）
- 传送方向为顺时针的单向环的循环互连函数可表示为：
- 传送方向为逆时针的单向环的循环互连函数可表示为：
- 所以，N=16的Illiac网络的互连函数有4个：

![w:560](images/ca-ch8/img-050-c30f6641d895.png)

![w:560](images/ca-ch8/img-051-098f9c0ba334.png)

![w:400](images/ca-ch8/img-052-ff3a74dbb1c1.png)


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-基于静态互连网络的寻径机制

- 确定性寻径和自适应寻径
  - 确定性寻径：通信路径完全由源结点地址和目的地址来决定，也就是说，寻径路径是预先唯一地确定好了的，而与网络的状况无关
    - 二维网格网络的X-Y寻径
    - N元超方体的E-cube寻径
  - 自适应寻径：通信的通路每一次都要根据资源或者网络的情况来选择。
    - 具有拥塞控制，可以避开拥挤的或者有故障的结点，使网络的利用率得到改进
    - 例如：TCP/IP网络


---

## 8.2.2互连网络结构-3静态互连网络-二维网格网络的X-Y寻径

- 二维网格网络的X-Y寻径
  - 先沿X维方向进行寻径，然后再沿Y维方向寻找路径
- 任意一个源结点：s=（x1，y1）    任意一个目的结点：d=（x2，y2）
  - 从s出发，先沿X轴方向前进，直到找到d 所在的列x2；
  - 然后再沿Y轴方向前进，直到找到目标结点（x2，y2）。


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-二维网格网络的X-Y寻径

- 对于图所示的二维网格，确定以下4组“源结点-目的结点”所需要的路经。
- （2，1）到（7，6）
- （0，7）到（4，5）
- （6，4）到（2，0）
- （5，3）到（1，5）
- 解  ：
- 所需要的路径如图所示。其中：
- （2，1）到（7，6）需要用到的是一条东-北路径；
- （0，7）到（4，5）需要用到的是一条东-南路径；
- （6，4）到（2，0）需要用到的是一条西-南路径；
- （5，3）到（1，5）需要用到的是一条西-北路径。


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-超立方体寻径

- 考虑一个由N＝2n个结点构成的n方体，每个结点的编号是形为b＝bn-1bn-2…b1b0的二进制编码。
- 设：源结点s＝sn-1sn-2…s1s0
- 目的结点d＝dn-1dn-2…d1d0
- 现在要确定一条从s到d的步数最少的路径。
  - 将这个n方体的各维表示成i＝1，2，…，n，其中第i维对应于结点地址中的第i－1位。
  - 设v＝vn-1vn-2…v1v0是路径中的任一结点。路径可以根据以下算法唯一地确定：


---

## 8.2.2互连网络结构-3静态互连网络-超立方体寻径

- ① 计算方向位                ，其中i＝1，2，…，n。
  - 令v=s，i=1，反复执行以下步骤：
- ② 如果ri＝1，则从当前结点v寻径到下一结点；否则，就跳过这一步
- ③ i←i+1。如果i≤n，则转第②步，否则退出。

![w:260](images/ca-ch8/img-053-3948416e64de.png)


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-3静态互连网络-超立方体寻径

- 例 假设有一个N=16个结点的4方体，每个结点的二进制编码
- 如图所示。请寻找一条从结点0110到1101的距离最短的路径。
- 解    s=0110,  d=1101
- 第1步：计算方向位（r4r3r2r1）=
- 令 v=s=0110，i=1
- 第2步：r1＝1
- 所以从v=0110寻径到
- i＝i+1=2
- 第3步：r2＝1
- 所以从v＝0111寻径到
- i＝i+1＝3


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  img { max-height: 190px !important; }
  li { line-height: 1.1; margin: 0; }
  .cell li { line-height: 1.1; margin: 0; }
  .grid { gap: 6px; }
  .grow { gap: 9px; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 8.2.2互连网络结构-3静态互连网络-超立方体寻径

- 第4步：r3＝0，所以跳过一步
- i＝i+1＝4
- 第5步：r4＝1
- 所以从v＝0101寻径到                                                  ，结束。
- 因此路径为：0110→0111→0101→1101

- 0111

- 1110

- 1111

- 0110

- 1011

![w:260](images/ca-ch8/img-054-4a88fdf096e1.png)

- 0010

- 1010

- 0011

- 0100

- 1101

- 0101

- 1100

- 0000

- 0001

- 1001


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-总线网络

- 动态网络
  - 动态互连网络能够在运行时改变网络拓扑，主要分为 3 种形式：总线网络、交叉开关网络和多级互连网络
- 总线网络
  - 由一组导线和插座构成，经常被用来实现计算机系统中处理机模块、存储模块和外围设备等之间的互连。
  - 每一次总线只能用于一个源（主部件）到一个或多个目的（从部件）之间的数据传送
  - 多个功能模块之间的争用总线或时分总线
  - 特点
    - 结构简单、实现成本低、带宽较窄


---

## 8.2.2互连网络结构-4动态网络-总线网络

- 2.一种由总线连接的多处理机系统

![w:488](images/ca-ch8/img-055-f0d42cfbd334.png)


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-总线网络

- 3.解决总线带宽较窄问题：采用多总线或多层次的总线
  - 多总线是设置多条总线
  - 有两种做法：
    - 为不同的功能设置专门的总线
    - 重复设置相同功能的总线
  - 多层次的总线是按层次的架构设置速度不同的总线，使得不同速度的模块有比较适合的总线连接。


---

## 8.2.2互连网络结构-4动态网络-总线实例：Intel Server Platform

![w:491](images/ca-ch8/img-056-7c93292ca6e9.jpg)


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-交叉开关网络

- 交叉开关网络
- 1.单级开关网络
  - 交叉点开关能在对偶（源、目的）之间形成动态连接，同时实现多个对偶之间的无阻塞连接。
  - 带宽和互连特性最好。
  - 一个n×n的交叉开关网络，可以无阻塞地实现n!种置换。
  - 对一个n×n的交叉开关网络来说，需要n2套交叉点开关以及大量的连线。
    - 当n很大时，交叉开关网络所需要的硬件数量非常巨大。


---

## 8.2.2互连网络结构-4动态网络-交叉开关网络

- 2.  C.mmp多处理机的互连结构
  - 16台PDP-11处理机与16个存储模块互连
  - 最多可同时实现16台处理机对16个不同存储模块的并行访问


---

## 8.2.2互连网络结构-4动态网络-交叉开关网络

- 3.  Fujitsu向量并行处理机VPP500的开关网络（224×224）


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

- 多级互连网络的构成
  - MIMD和SIMD计算机都采用多级互连网络MIN（Multistage Interconnection Network
  - MIN使用多级开关，使得数据在一次通过网络的过程中可以实现的置换种类更多。
  - 一种通用的多级互连网络
    - 由a×b开关模块和级间连接构成的通用多级互连网络结构
    - 每一级都用了多个a×b开关
      - a个输入和b个输出， 通常a＝b＝2k，k≥1。
    - 相邻各级开关之间都有固定的级间连接


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  img { max-height: 190px !important; }
  li { line-height: 1.1; margin: 0; }
  .cell li { line-height: 1.1; margin: 0; }
  .grid { gap: 6px; }
  .grow { gap: 9px; }
</style>

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

- 通常在N个结点的网络中，多级ICN由n级构成（n = log2N）。
- 经典的多级互连网有多级立方体网、多级混洗交换网和多级PM2I网。

![w:495](images/ca-ch8/img-057-e2a58592bbf4.png)


---

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

- 最简单的开关模块：2×2开关
  - 二元交换开关的四种基本接通状态：“直连”、“交换”、“上播”和“下播”
  - 在进行数据置换时只能使用前2种。


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

- 各种多级互连网络的区别在于所用开关模块、控制方式和级间互连模式的不同。
  - 控制方式：对各个开关模块的控制方式。
    - 级控制：每一级所有开关只用一个控制信号控制，只能同时处于同一种状态。
    - 单元控制：每一个开关都有一个独立的制信号，可各自处于不同的状态。
    - 部分级控制：第i级的所有开关分别用i＋1个信号控制，0≤i≤n－1，n为级数。
  - 常用的级间互连模式：
    - 均匀洗牌、蝶式、多路洗牌、纵横交叉、立方体连接等


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

- 2.多级立方体网络
  - 多级立方体网络包括STARAN网络和间接二进制n方体网络等。
    - 两者仅在控制方式上不同，在其他方面都是一样的。
    - 都采用二功能（直送和交换）的2×2开关。
    - 当第i级（0≤i≤n-1）交换开关处于交换状态时，实现的是Cubei互连函数。
  - 一个N输入的多级立方体网络有log2N级，每级用N/2个2×2开关模块，共需要log2N×N/2个开关。
  - 一个8个入端的多级立方体网络


---

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

- 1.间接二进制n方体网络采用单元控制。具有更大灵活性。
- STARAN网络采用级控制和部分级控制。
  - 采用级控制时，实现交换功能；
  - 采用部分级控制时，实现移数功能


---

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

- 交换
    - 将有序的一组元素头尾对称地进行交换。
  - 例如：对于由8个元素构成的组，各种基本交换的图形：

- 8个元素的基本交换图形

- 8个元素的基本交换图形


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

- 3级STARAN网络在各种级控制信号的情况下所实现的入出端连接以及所实现的交换函数和功能。其中：
  - K2k1k0：控制信号，ki（i=0，1，2）为第i级的级控制信号。
  - 从表中可以看出
- 下面的4行中每一行所实现的功能可以从级控制信号为其反码的一行中所实现的功能加上1组8元变换来获得。
    - 例如：级控制信号为110所实现的功能是其反码001所实现的4组2元交换再加上1组8元交换来获得。


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

| 级控制信号<br>k2k1k0 | 连接的输出端号序列<br>（入端号序列：01234567） | 实现的分组交换 | 实现的互连函数 |
|:---:|:---:|:---:|:---:|
| 000 | 0 1 2 3 4 5 6 7 | 恒等 | I |
| 001 | 1 0 3 2 5 4 7 6 | 4组2元交换 | Cube0 |
| 010 | 2 3 0 1 6 7 4 5 | 4组2元交换＋<br>2组4元交换 | Cube1 |
| 011 | 3 2 1 0 7 6 5 4 | 2组4元交换 | Cube0＋Cube1 |
| 100 | 4 5 6 7 0 1 2 3 | 2组4元交换＋<br>1组8元交换 | Cube2 |
| 101 | 5 4 7 6 1 0 3 2 | 4组2元交换＋<br>2组4元交换＋<br>1组8元交换 | Cube0＋Cube2 |
| 110 | 6 7 4 5 2 3 0 1 | 4组2元交换＋<br>1组8元交换 | Cube1＋Cube2 |
| 111 | 7 6 5 4 3 2 1 0 | 1组8元交换 | Cube0＋Cube1＋Cube2 |


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-动态多级互连网络

- 当STARAN网络用作移数网络时，采用部分级控制，控制信号的分组和控制结果。

| 部分级控制信号 |  |  |  |  |  | 连接的输出端号序列<br>（入端号序列：01234567） | 所实现的移数功能 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 第0级 | 第1级 |  | 第2级 |  |  |  |  |
| A<br>B<br>C<br>D | E<br>G | F<br>H | I | J | K<br>L |  |  |
| 1<br>0<br>0<br>1<br>0<br>1<br>0 | 1<br>1<br>0<br>1<br>1<br>0<br>0 | 0<br>1<br>0<br>0<br>1<br>0<br>0 | 1<br>1<br>1<br>0<br>0<br>0<br>0 | 0<br>1<br>1<br>0<br>0<br>0<br>0 | 0<br>0<br>1<br>0<br>0<br>0<br>0 | 1 2 3 4 5 6 7 0<br>2 3 4 5 6 7 0 1<br>4 5 6 7 0 1 2 3<br>1 2 3 0 5 6 7 4<br>2 3 0 1 6 7 4 5<br>1 0 3 2 5 4 7 6<br>0 1 2 3 4 5 6 7 | 移1 mod 8<br>移2 mod 8<br>移4 mod 8<br>移1 mod 4<br>移2 mod 4<br>移1 mod 2<br>不移 全等 |


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-Omega网络和导径

- 3.Omega网络（多级混洗—交换网络）
  - N输入Omega网络的构成
    - 有log2N级，每级N/2个2×2开关模块，共需要Nlog2N/2个开关。
    - 每个开关模块均采用单元控制方式。
    - 不同开关状态组合可实现各种置换、广播或从输入到输出的其它连接。
    - 级间互连采用均匀洗牌连接方式
    - 每一级包含一个无条件混洗拓扑线路和一列可控的二元交换开关，前后重复，便于制造。
    - 各级编号是n-1，……，0，即按降序排列


---

## 8.2.2互连网络结构-4动态网络-Omega网络和导径

- 8×8的Omega网络
  - 单独一级混洗拓扑线路可完成一次数据混洗（shuffle），
  - 单独一列二元交换开关在处于“交换”状态时可完成一次交换操作（Cube0）


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-4动态网络-Omega网络和导径

- 目的：根据给定的输入/输出对应关系，确定各开关的状态。
- 名称：源-目的地址异或法
- 操作：将任一个输入地址与它要到达的输出地址作异或运算，其结果的biti位控制数据到达的第i级开关，“0”表示“直连”，“1”表示“交换”。
- 例如给定传输101B→011B，二者异或结果为110B，于是从101B号输入端开始，把它遇到的第2级开关置为“交换”，第1级开关置为“交换”，第0级开关置为“直连”。如下图红线所示

![w:560](images/ca-ch8/img-058-feada4554c94.png)


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-9Omega网络和导径-Omega网导径冲突

- N输入互连网络，可能的置换数总共N!个
- N输入的Omega网，一次通过可实现NN/2个    阻塞网络
  - 给定传输101B→011B，二者异或结果为110B，路径红线所示。
  - 给定传输011B→010B，二者异或结果为001B，路径黑线所示。

![w:687](images/ca-ch8/img-059-4a67f0ff49e7.png)


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.2.2互连网络结构-5SAN实例Infiniband

- InfiniBand是IBTA行业协会于2000年10月提出的一种工业级的系统网络通信协议，它提供基于交换机的点到点双向串行链路结构，用于处理器节点之间以及处理器节点与输入/输出节点（如固态盘或存储器）之间的高速互连。
- InfiniBand通过交换机在节点之间直接创建一个专用的受保护通道，并通过适配器执行远程直接内存访问（RDMA）和发送/接收卸载，方便了数据和消息的移动。
- InfiniBand采用远程直接内存访问（RDMA）实现通过网络在应用程序之间直接传输数据的能力，无需操作系统参与的零拷贝传输。
- InfiniBand流量控制是硬件实现的，而TCP是软件实现。


---

## 8.3  缓存一致性概念

- 缓存一致性概念
  - 当多个处理器同时存取内存中的共享数据时也会引入一致性问题

- 处理器n


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.1缓存一致性概念

- 对称式共享存储器系统结构（SMP）为例说明分析缓存（Cache）一致性问题
- 允许共享数据进入Cache，就可能出现多个处理器的Cache中都有同一存储块的副本
- 当其中某个处理器对其Cache中的数据进行修改后，就会使得其Cache中的数据与其他Cache中的数据不一致

- P

- P

- P

- 2

- 1

- 3

- \$

- \$

- \$

- I/O devices

- Memory


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.1缓存一致性概念

- 缓存一致性
  - 如果对某个数据项的任何读操作均可得到其最新写入的值，则认为这个存储系统是一致的。
- 存储系统行为的两个不同方面
  - What: 读操作得到的是什么值
  - When: 什么时候才能将已写入的值返回给读操作
- 需要满足以下条件
  - 处理器P对单元X进行一次写之后又对单元X进行读，读和写之间没有其它处理器对单元X进行写，则P读到的值总是前面写进去的值
  - 处理器P对单元X进行写之后，另一处理器Q对单元X进行读，读和写之间无其它写，则Q读到的值应为P写进去的值
  - 对同一单元的写是串行化的，即任意两个处理器对同一单元的两次写，从各个处理器的角度看来顺序都是相同的(写串行化 )


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.1缓存一致性概念

- 一致性假设
  - 直到所有的处理器均看到了写的结果，这个写操作才算完成(性能代价大)
  - 处理器的任何访存均不能改变写的顺序。就是说，允许处理器对读进行重排序，但必须以程序规定的顺序进行写（性能影响）
- 在多个处理器中用来维护一致性的协议。
  - 关键：跟踪记录共享数据块的状态
- 两类协议（采用不同的技术跟踪共享数据的状态）
  - 监听式协议（snooping）
  - 目录式协议（directory）


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.1缓存一致性概念-监听式协议

- Cache通常连在共享存储器的总线上，当某个Cache需要访问存储器时，它会把请求放到总线上广播出去，其他各个Cache控制器通过监听总线（它们一直在监听）来判断它们是否有总线上请求的数据块。如果有，就进行相应的操作
- 每个Cache除了包含物理存储器中块的数据拷贝之外，也保存着各个块的共享状态信息。

![w:400](images/ca-ch8/img-060-c234d39a4b5e.png)

- 监听一致性协议（Snooping）


---

## 8.3.1缓存一致性概念-目录式协议

- 目录式协议（Directory）

- Interconnection Network


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.2监听一致性协议-1写失效协议

- 多处理器写更新操作处理
  - 写作废协议（写失效）
    - 在处理器对某个数据项进行写入之前，保证它拥有对该数据项的唯一的访问权。(作废其它的副本)
  - 写更新协议
    - 当一个处理器对某数据项进行写入时，通过广播使其它Cache中所有对应于该数据项的副本进行更新
- 写策略
  - 写直达操作
  - 写回操作


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.2监听一致性协议-1写失效协议

- 为了满足一致性需求，需要确保处理器在写入某一数据项之前，获取对该数据项的独占访问。 这种类型的协议被称为写失效协议（Write Invalid Protocol ), 因为它在执行写入操作时会使其他副本失效。到目前为止，这是最常用的协议
- 这是一个失效协议的例子，采用了写回缓存机制。分析两个处理器先写、后读某一数据块的情景。由于写操作需要独占访问，其他所有此数据块副本都必须失效。再次读取时，数据已失效的处理器会在缓存中发生缺失，从而强制读取数据块的新副本。对于写入操作，需要执行写监听一致性协议操作的处理器拥有独占访问，禁止任何其他处理器同时写入。 如果两个处理器尝试同时写同一数据，仅有一个会成功，导致另一处理器的副本失效。另一处理器要完成自己的写入操作，必须首先获得此数据的新副本（新值）。因此，这一协议实现了写入串行化。

![w:560](images/ca-ch8/img-061-200c4a6757b1.png)


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.2监听一致性协议-2基本实现思想

- 失效协议中，共享总线或其他广播介质来执行失效操作。
  - 在写入一个共享块时，执行写入操作的处理器必须获取总线访问权限来广播其失效。如果两个处理器尝试同时写入共享块，当它们争用总线时。多个处理器尝试写入同一块，则由总线实现这些写入操作的串行化。第一个获得总线访问权限的处理器会使它正写入块的所有其他副本失效
- 写回缓存可以为缓存缺失和写入操作使用相同的监听机制：每个处理器都监听放在共享总线上的所有地址。
- 实施监听过程需要标记缓存块状态，每个块的有效位能简化失效、缺失操作
- 在每个结点内嵌入一个有限状态控制器。
  - 该控制器根据来自处理器或总线的请求以及Cache块的状态，做出相应的响应。


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.2监听一致性协议-2基本实现思想

- 监听一致性协议（snooping）中每个Cache除了包含物理存储器中块的数据拷贝之外，也保存着各个块的共享状态信息,在每个处理器结点内，通常是在每个核心中整合有限状态控制器来实施的。这个控制器响应由处理器、总线（或其他广播介质）发出的请求，改变所选缓存块的状态，并使用总线访问数据或使其失效。
- 图（A）展示了监听缓存（Snoopy Cache）结构。从逻辑上来说，可以看作每个块有一个相关联的独立控制器；也就是说，对不同块的监听操作或缓存请求可以独立进行，如图（B）所示。在实际中，单个控制器允许交错执行以不同块为目标的多个操作。

![w:400](images/ca-ch8/img-062-9de837771fd7.png)

![w:400](images/ca-ch8/img-063-c3a96d395c4b.png)


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.2监听一致性协议-3MSI一致性协议

- 每个数据块有三种状态：修改（Modified）、共享（Shared）和无效（Invalid），称之为MSI协议
- 如图所示。共享状态表明专用缓存中的块可能被共享，已修改状态表明在专用缓存中更新了这个块

![w:728](images/ca-ch8/img-064-7f80723b6b87.png)


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.2监听一致性协议-3MSI一致性协议

- 图8.15展示了私有写回缓存的写失效、缓存一致性协议，给出了缓存中每个块的状态及状态转换
- 缓存状态以圆圈表示，在状态名称下面的括号中给出了本地处理器允许执行但不会产生状态转换的访问。导致状态变换的事件以常规字体标记在转换弧上，因为状态转换而生成的总线动作以斜体下划线标记在转换弧上。事件操作应用于专用缓存的块，而不是缓存中的特定地址。因此，在对一个共享状态的块产生读取缺失时，是对这个缓存块的缺失，而不是对不同地址的缺失。

![w:560](images/ca-ch8/img-065-a7f95463594c.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 16px; }
  ul { margin: 0; }
  li { margin: 0.1em 0; line-height: 1.25; }
  table { font-size: 0.72em; margin: 0.2em auto; }
  th, td { padding: 1px 5px; }
  img { max-height: 270px; }
</style>

## 8.3.2监听一致性协议-3MSI一致性协议

- 表给出了由处理器发出请求（在表的上半部分）和发送的总线请求（表的下半部分)及其处理。

| 请求类型 | 对象 | 所寻址缓存块状态 | 缓存操作类型 | 功能与解释 |
|:---:|:---:|:---:|:---:|:---:|
| 读取命中 | 处理器 | 共享或已修改 | 正常命中 | 读取本地缓存中的数据 |
| 读取缺失 | 处理器 | 无效 | 正常缺失 | 将读取缺失放在总线上 |
| 读取缺失 | 处理器 | 共享 | 替换 | 地址冲突缺失：将读取缺失放在总线上 |
| 读取缺失 | 处理器 | 已修改 | 替换 | 地址冲突缺失：写回块，然后将读取缺失放在总线上 |
| 写命中 | 处理器 | 已修改 | 正常命中 | 在本地缓存中写数据 |
| 写命中 | 处理器 | 共享 | 一致性 | 将失效操作放在总线上。这些操作通过称之为更新或者拥有者缺失，因为它们不能提取数据，只能改变状态 |
| 写缺失 | 处理器 | 无效 | 正常缺失 | 将写缺失放在总线上 |
| 写缺失 | 处理器 | 共享 | 替换 | 地址冲突缺失：将写缺失放在总线上 |
| 写缺失 | 处理器 | 已修改 | 替换 | 地址冲突缺失：写回块，然后将写缺失放在总线上 |
| 读取缺失 | 总线 | 共享 | 无操作 | 允许共享缓存或存储器为读取缺失提供服务 |
| 读取缺失 | 总线 | 已修改 | 一致性 | 尝试共享数据：将缓存块放在总线上，并将状态改为共享 |
| 失效 | 总线 | 共享 | 一致性 | 尝试写共享块：使该块失效 |
| 写缺失 | 总线 | 共享 | 一致性 | 尝试写共享块：使缓存块失效 |
| 写缺失 | 总线 | 已修改 | 一致性 | 尝试将独占块写到其他位置，写回该缓存块，并在本地缓存中使其状态失效 |


---

## 8.3.2监听一致性协议-3MSI一致性协议-例子

- M

- S

- I

- 处理器P1中的缓存状态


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

## 8.3.2监听一致性协议-3MSI一致性协议-例子

- 两个处理器存取同一个cache块

- P1 reads
- or writes

- P1

- P1 reads

- P2 reads,
- P1 writes back

- M

- P1 writes

- Write miss

- P2 reads

- P2 writes

- P1 intent to write

- P2 intent to write

- P1 reads

- Read
- miss

- P1 writes

- S

- I

- P2 writes

- P2 intent to write

- P1 writes

- P2

- P2 reads
- or writes

- P1 reads,
- P2 writes back

- M

- Write miss

- P2 intent to write

- P1 intent to write

- Read
- miss

- S

- I

- P1 intent to write


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.3.2监听一致性协议-4扩展一致性协议

- MSI基本协议有许多扩展，通常添加更多的状态和转换，这些添加内容对特定行为进行优化，从而改善性能。
- (1)MESI协议在基本MSI协议中添加了“独占”(Exclusive)状态，用于表示缓存块仅在一个缓存中，而且是干净的。如果块处于独占状态，就可以对其进行写入而不会产生任何失效操作，也就是不会产生总线消息。当然，如果另一个处理器发射一个读取缺失，则状态会由独占改为共享。如果处理器知道这个块在这个本地缓存中是独占的；处理器只是将状态改为已修改。
- (2)MOESI在MESI协议基础之上添加了“拥有”（Owned)状态，用于表示相关块由该缓存拥有，在存储器中已经过时。在MSI和MESI协议中，如果尝试共享处于“已修改”状态的块，会将其状态改为“共享”（在原共享缓存和新共享缓存中都会做此修改），必须将这个块写回存储器中。而在MOESI协议中，会在原缓存中将这个块的状态由“已修改”改为“拥有”，不再将其写到存储器中。


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## H.3.1监听一致性协议-监听协议的局限性

- 性能开销：监听一致性协议可能引入额外的性能开销。为了达成一致，节点之间需要进行通信、交换消息和协商，这会增加网络延迟和计算负载。某些协议可能需要进行多轮的消息交换才能达成一致，进一步增加了延迟。
- 节点故障：监听一致性协议通常会假设节点之间是可靠的，即节点不会发生故障。然而，在实际情况中，节点可能会出现故障、崩溃或离线。当节点发生故障时，协议可能需要额外的机制来处理节点的故障，以保证一致性。
- 异步通信：一些监听一致性协议可能基于异步通信模型，即节点之间的消息传递没有实时保证。在这种情况下，可能无法保证在有限时间内达到一致性，因为消息的传递可能会受到网络延迟、丢包或重排序等因素的影响。
- 扩展性：一致性协议在大规模系统中的扩展性是一个挑战。随着节点数量的增加，协议可能需要更多的通信和计算资源来达成一致。一些协议可能会受到节点数量的限制，无法有效地扩展到数千甚至更多的节点。
- 安全性：一些监听一致性协议可能对于拜占庭容错（Byzantine fault tolerance）具有限制。拜占庭容错是指节点可能出现任意的错误行为，包括恶意节点的存在。一些协议可能对于拜占庭节点的容忍性较低，需要额外的机制来应对安全性威胁。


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
  .w1 { flex: 0 0 49.2%; }
  .w2 { flex: 0 0 49.3%; }
</style>

## H.3.2监听一致性协议-对称共享存储器多处理器性能

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>Cache缺失归因于三种因素，即容量(capacity)，强制（compulsory)和冲突(conflict)。多处理器之间的通信也会导致缺失，被称为一致性缺失，分为两种情况</li><li>第一种情况是所谓的真共享缺失，源自通过缓存一致性机制进行的数据通信</li><li>第二种效果称为假共享缺失，它的出现是因为使用了基于失效的一致性算法，这种算法利用了数据块的有效位，每个缓存块只有一个有效位</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-066-46c4907cd8a4.png" alt="">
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
  .w1 { flex: 0 0 46.4%; }
  .w2 { flex: 0 0 52.1%; }
</style>

## H.3.3分布式共享存储器和目录式-1概念

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>集中式数据结构，在节点扩展后，可成为瓶颈</li><li>近年，多核处理器的发展迫使设计转向某种分布式存储器，以支持各个处理器的带宽要求</li><li>通过分布式存储器来提高存储器带宽和互连带宽，本地存储器通信与远程存储器通信隔离开来，将降低了对存储器系统和互连网络的带宽要求</li><li>监听式一致性协议的替代方法是目录式协议。目录中保存了每个可缓存块的状态。这个目录中的信息包括哪些缓存（或缓存集合）拥有这个块的副本，它是否需要更新等</li><li>每个节点添加一个目录，相关存储器的目录信息可能保存在多核心处理器的内部或者外部，每个目录负责跟踪一些缓存，这些缓存共享该节点内部部分存储器的存储器地址。一致性机制可能会维护多核心节点内部的目录信息，并执行一致性协议</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-067-dcd3c607c98e.png" alt="">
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
  .w1 { flex: 0 0 48.7%; }
  .w2 { flex: 0 0 49.8%; }
</style>

## H.3.3分布式共享存储器和目录式-2基础知识

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>目录式协议也必须实现两种主要操作：处理读取缺失和处理写共享块、清除缓存块的写入操作</li></ul>
<p class="cap">三种状态：</p>
<ul><li style="margin-left:0.9em">共享：一个或多个节点缓存这个块，存储器的值是最新的（所有缓存中都是如此）。</li><li style="margin-left:0.9em">未缓存：所有节点都没有这个缓存块的副本。</li><li style="margin-left:0.9em">已修改：只有一个节点有这个缓存块的副本，它已经对这个块进行了写操作，所以存储副本已经过期。这个处理器被称为这个块的拥有者</li></ul>
<p class="eq">节点之间为保证一致性而发送的可能消息，以及源节点和目标节点、消息内容（p=发出请求的节点编号，A=所请求的地址，D=数据内容，），和消息的功能</p>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-068-45d44a314143.png" alt="">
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
  .w1 { flex: 0 0 100.0%; }
  .w2 { flex: 0 0 48.7%; }
  .w3 { flex: 0 0 49.7%; }
</style>

## H.3.3分布式共享存储器和目录式-3目录式协议举例

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>目录式协议中缓存块的基本状态与监听式协议中完全相同。目录中的状态也与监听协议的状态类似</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w2">
<img src="images/ca-ch8/img-069-340826723e12.png" alt="">
</div>
<div class="cell w3">
<img src="images/ca-ch8/img-070-ad69a36c6926.png" alt="">
</div>
</div>
</div>


---

## 8.4 同步-8.4.1同步原语

- 多个进程或者线程需要并发执行时，需要考虑它们之间如何同步
- 同步机制通常是以软件例程实现的，这些例程依赖于硬件提供的同步指令
- 对于较小型的多处理器或低竞争解决方案，一种关键硬件功能是拥有不可中断的指令或指令序列，它们能以原子方式获取和修改一个值。软件同步机制就是利用这一功能实现的


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.4.1同步原语-1基本硬件原语

- 在多处理器中实施同步时所需要的关键功能就是一组能够以原子方式读取和修改存储器的硬件原语
- 硬件原语：
  - （1）原子交换（atomicexchange）
  - （2）测试并置定（test_and_set）
  - （3）读取并加1（fetch_and_increment）
  - （4）LR(loadlinked或loadlocked)指令对


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.4.1同步原语-2条件载入和存储原语

- 一般利用一对指令构造同步原语，通过第二条指令返回值判断这一对指令是否以原子形式执行
- 在RISC-V中，这种指令对包含一种名为LR链接载入（load reserved，load linked，和load locked）的特殊载入指令和一种名为SC条件存储（store conditional）的特殊存储指令

![w:560](images/ca-ch8/img-071-10e86edfef9a.png)

![w:560](images/ca-ch8/img-072-b789dc63077f.png)


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.4.2旋转锁-1旋转锁实现

- 在拥有原子操作之后，就可以使用多处理器的一致性机制来实施自旋锁（spinlock) ，处理器持续用循环来尝试获取锁，直到成功为止
- 一种是程序员希望短时间获取这个锁，另一种情况是程序员希望当这个锁可用时，锁定过程的延迟较低
- 多处理器支持缓存一致性，就可以使用一致性机制将锁放在缓存中，保持锁值的一致性。将锁放在缓存中有两个好处。第一，仅通过循环针对本地缓存副本完成“自旋”过程（在一个紧凑循环中尝试测试和获取锁），不需要在每次尝试获取锁时都请求全局存储器访问。第二个好处是利用了锁访问存在的局域性

![w:400](images/ca-ch8/img-073-1d7f03dd492e.png)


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
  img { max-height: 190px !important; }
  li { line-height: 1.1; margin: 0; }
  .cell li { line-height: 1.1; margin: 0; }
  .grid { gap: 6px; }
  .grow { gap: 9px; }
  .w1 { flex: 0 0 48.0%; }
  .w2 { flex: 0 0 50.5%; }
</style>

## 8.4.2旋转锁-2旋转锁优化

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>使用LR/SC原语实现上述旋转锁操作。这样的好处是LR命中不产生总线数据传输，下面给出相应的代码。第一个分支形成环绕的循环体，第二个分支解决了两个处理器同时看到锁可用的情况下的争用问题</li><li>改进旋转锁的整体思路是：首先只对本地Cache中锁的副本进行读取和检测，直到发现该锁已经被释放</li></ul>
<img src="images/ca-ch8/img-074-09cc3f507c2a.png" alt="">
<img src="images/ca-ch8/img-075-6f1eeba31264.png" alt="">
</div>
<div class="cell w2">
<p class="cap">处理器争用自旋锁的操作与过程</p>
<img src="images/ca-ch8/img-076-5b240f937f94.png" alt="">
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
  .w1 { flex: 0 0 49.8%; }
  .w2 { flex: 0 0 48.7%; }
</style>

## 8.4.2旋转锁-3同步性能

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>旋转锁的主要优点是当重复访问未变锁值时，总是cache读命中，从而减少其内存访问</li><li>在大规模多处理机中，若所有的处理器都同时争用同一个锁，则会导致大量锁争用和通信开销</li><li>当竞争不激烈且同步操作较少时，主要关心的是一个同步原语操作的延迟。即单个进程要花多长时间，才完成一个同步操作。基本旋转锁操作可在两个总线周期内完成：一个读锁，一个写锁。存在多种方法改进，使它在单个周期内完成操作</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-077-a69cd530bc04.png" alt="">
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
  .w1 { flex: 0 0 44.0%; }
  .w2 { flex: 0 0 54.4%; }
</style>

## 8.5 存储顺序一致性-概念

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>当多个处理器通过共享变量进行通信时，缓存视图一致性（conherence）保证了多个处理器读到存储器内容是一致的，也就是读总是返回最新值</li><li>不同处理器上程序读写多个共享变量次序和内存看到的读写次序可能不一样。其原因在于现代处理器为了优化写性能，会使用写缓存</li><li>如果一个或多个处理器发出的读写次序到达存储器的次序是否相同，则称为存储顺序一致性（consistency）问题</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-078-8f01931053a6.png" alt="">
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
  .w1 { flex: 0 0 48.8%; }
  .w2 { flex: 0 0 49.7%; }
  .w3 { flex: 0 0 100.0%; }
  .w4 { flex: 0 0 100.0%; }
</style>

## 8.5.1存储顺序一致性-1顺序一致性

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>存储顺序一致性的最简单模型称为顺序一致性模型（sequential consistency）。顺序一致性要求在不同处理器之间的访问任意交错时，但是存取内存的顺序都是一样的，就像每个处理器是按顺序执行存储器访问操作</li><li>实现顺序一致性模型的最简单方法是要求处理器立刻执行所有存储器访问，直到该访问操作所导致的其他处理器缓存全部失效均告完成为止</li><li>顺序一致性模型给出了一种简单的编程范例，但它可能会大幅度降低性能，特别是当多处理器数目很多或者互连延迟很长时性能下降严重</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-079-3f96d7b9dc61.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch8/img-080-58860f2f756e.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w4">
<ul><li>可以采用两种不同方案。第一能够保持顺序一致性，但使用延迟隐藏技术来降低代价。第二开发了限制条件较低的存储器一致性模型，支持采用更快速的硬件。这些模型可能会影响程序员看到多处理器执行方式</li></ul>
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 8.5.1存储顺序一致性-2程序顺序

- 从程序员的角度来看，顺序一致性模型是直观和简单，但有性能方面的不足
- 一种更高效的编程模型是程序员通过显示地同步操作控制对共享数据的访问次序
  - 无论什么情况，一个处理器对某一变量的写入操作与另一个处理器对这个变量的访问（或者为读取，或者为写入）之间由一对同步操作隔离开来，一个同步操作在写处理器执行写入操作之后执行，另一个同步操作在第二个处理器执行访问操作之前执行
- 如果变量可以在未由同步操作进行排序的情况下更新，就会产生数据竞赛（data races）
- 程序员可能尝试通过构造自己的同步机制来确保排序，但这种做法需要很强的技巧性
- 几乎所有的程序员都选择使用标准同步库（例如C++）


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## H.5.1存储顺序一致性-1宽松一致性模型基础知识

- 宽松一致性模型的关键思想是允许乱序执行读取和写入操作,但使用同步操作来实施排序，因此，同步程序的表现就像处理器具备顺序一致性一样
- 形式化定义一组规则来描述顺序，其形式为X→Y,也就是说必须在完成操作X之后才能执行操作Y
  - (1)放松W→R顺序，将会得到一种称为完全存储排序或处理器一致性的模型（Total Store Order，TSO）
  - (2)放松W→R和W→W顺序，会得到一种称为部分存储顺序的模型顺序
  - (3)放松四种顺序将会得到许多模型，包括弱排序、PowerPC一致性模型和释放一致性、RISC-V一致性模型。这就是RISC-V、ARMv8、C++和C都采用放松一致性模型的原因
- 放松一致性提供了
- 一般而言，更强的一致性模型能够简化编程，但需要更多的硬件确保执行次序
- 一种最少限制的模型，很容易检查并确保同步的程序将看到顺序一致的执行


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
  .w1 { flex: 0 0 48.2%; }
  .w2 { flex: 0 0 50.3%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## H.5.1 存储顺序一致性-1宽松一致性模型例子

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch8/img-081-3e84e5133493.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch8/img-082-533d8356e9ad.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<ul><li>(a) SC内存模型                                              (b) 放松一致性内存模型</li></ul>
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

## H.5.2包含性及其实现

- 多级缓存提供包含性（multilevel inclusion），也就是缓存层次结构中上一级都是下一级的子集
- 当L1和L2的块大小不同时，一般L2的通常要大得多，而L2中的一个块对应于L1中的多个块，L2的一次缺失所导致的数据替换对应于多个L1块

![w:400](images/ca-ch8/img-083-9bc2ddb5dd1b.png)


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

- 附录H进一步介绍了多处理器相关的扩展内容， 并按照本章相关主题进行了分类
- 在 8.3 节的基础之上讲解了监听协议的局域性（附录 H.3.1）、 对称共享存储器多处理器的性能（附录 H.3.2）和面向分布式共享存储器的目录式一致性协议（附录 H.3.3）
- 在 8.5 节的基础之上讲解了宽松一致性模型（附录 H.5.1）和包含性及实现（附录 H.5.2）


---

## 本章小结

本章知识结构回顾：

- 8.1 多处理器概念
- 8.2 互连网络
- 8.3 缓存一致性概念
- 8.4 同步
- 8.5 存储顺序一致性


---

<!-- _class: lead -->

## 习题
