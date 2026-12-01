---
marp: true
theme: gaia
title: 计算机系统结构
math: katex
paginate: true
---

# 第7章 数据级并行

<!-- _class: lead -->

**施展**
武汉光电国家研究中心 & 计算机学院
华中科技大学

---

## 学习目标

- 理解数据级并行概念及其实现分类
- 掌握向量处理概念及实现方式
- 掌握SIMD指令集概念及实现方式
- 掌握图形处理单元概念体系及实现方式
- 理解向量体系结构、多媒体扩展指令集和 GPU 的异同


---

## 主要内容

- 7.1 数据级并行
- 7.2 向量处理器
- 7.3 SIMD指令集
- 7.4 图像处理器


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

## 7.1 数据级并行

- 现实世界中，很多应用包括科学计算、音视频多媒体处理、大数据处理、机器学习等，需要处理向量、矩阵和多维张量数据（统称为向量）
- 针对向量的运算，能转化为多个内部分量的独立运算，分量之间具有天然的数据级并行度（Data Level Parallelism)
- SIMD计算机可以对多个分量同时执行相同的操作，单条SIMD指令能同时发射多个分量运算，减少指令取值和译码操作。因此SIMD在向量计算方面比SIMD和MIMD具有更高的能效
- SIMD计算机有三种典型的系统结构：
  - 向量体系结构
  - 多媒体SIMD指令集扩展
  - 图形处理单元(GPU)

![w:400](images/ca-ch7/img-000-e90d9107222a.png)

![w:216](images/ca-ch7/img-001-257ccf55088a.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 7.2 向量处理器 -7.2.1向量指令集体系结构

- 计算机硬件通过指令集识别数据类型，因此向量指令集首先必须定义、识别、存储和处理向量
  - 标量内存连续放置
  - 向量内存可能离散放置（因此不像标量一样简单标识）
  - 向量存取流水化
- 向量体系结构
- RV64V指令集体系结构的主要组件如下：
  - 向量寄存器
  - 向量功能单元
  - 向置载入/存储单元
  - 标量寄存器集合

![w:400](images/ca-ch7/img-002-024579996435.png)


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
  .w1 { flex: 0 0 59.5%; }
  .w2 { flex: 0 0 39.0%; }
</style>

## 7.2.1 向量指令集体系结构 -2 向量计算单元实现方式

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>向量操作同时让多个数据元素执行同样的操作</li><li>系统可以采用时间或者空间并行方式对向量数据元素进行运算</li><li style="margin-left:0.9em">在使用完全流水线处理（时间并行）时，每一拍启动一组数据元素执行操作，当然流水线有装入和清空时间，越长向量能获得更高流水线使用效率</li><li style="margin-left:0.9em">向量设计可以采用慢而宽的执行单元</li><li style="margin-left:0.9em">采用多个部件并行处理方式，单周期内对许多元素同时进行操作</li><li>现实中往往采用折中方案，使用多个流水化功能单元，每条流水线称之为车道</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-003-6a497dca575a.png" alt="">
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
  .w1 { flex: 0 0 56.4%; }
  .w2 { flex: 0 0 42.0%; }
</style>

## 7.2.1 向量指令集体系结构 -3 向量链接方式

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">链接(chaining)</p>
<ul><li style="margin-left:0.9em">如果前后相邻的向量指令存在真数据相关，那么无需等待前一个向量全部元素执行完，而是当前一个向量功能执行的元素完成后直接重定向第二向量功能单元，也就是把两个前后功能单元组装成更长的流水线</li><li>每个向量指令只会因为等待每个向量的第一个元素而停顿，然后后续元素会沿着流水线顺畅流动。因此真数据相关操作是可被“链接”在一起的</li><li>允许处理器同时读、写一个特定的向量寄存器，但同一时间读写不同元索。最近的链接实现采用灵活设置，允许向量指令链接到几乎任意其他活动向量指令，只要不导致结构性冲突就行。所有现代向量体系结构都支持灵活链接</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-004-1ca05e591e5d.png" alt="">
</div>
</div>
</div>


---

## 7.2.1 向量指令集体系结构 -3 RV64V向量指令集

![w:438](images/ca-ch7/img-005-c1e838cce7c8.png)

![w:582](images/ca-ch7/img-006-add312fdc360.png)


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
  .w1 { flex: 0 0 17.0%; }
  .w2 { flex: 0 0 37.1%; }
  .w3 { flex: 0 0 42.8%; }
</style>

## 7.2.2 向量处理器工作方式

<div class="grid">
<div class="grow">
<div class="cell w1">
<table><thead><tr><th>Y=a×X+Y</th></tr></thead><tbody></tbody></table>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-007-6743803b7e8f.png" alt="">
</div>
<div class="cell w3">
<img src="images/ca-ch7/img-008-85ef17dc37cb.png" alt="">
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
  .w1 { flex: 0 0 53.6%; }
  .w2 { flex: 0 0 44.8%; }
</style>

## 7.2.2 向量处理器工作方式 - 向量执行时间

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>向量操作的执行时间主要取决于三个因素：</li><li style="margin-left:0.9em">（1)操作向量的长度、（2)结构冲突、（3)数据相关</li><li style="margin-left:0.9em">给定向量长度和初始速率，初始速率就是向量单元生成新结果的速率，一条车道每个周期产生1个结果</li><li>现代向量计算机通常采用多条并行流水线（车道）的向量功能单元，在每个时钟周期可以生成两个或多个结果</li><li>引入编组指令组(convoy)的概念，它是一次执行的一组向量指令</li><li style="margin-left:0.9em">convoy中的指令不能包含任何结构性冲突，如果存在这种冲突，则需要串行化执行不同convoy</li><li style="margin-left:0.9em">分析convoy的执行时间，其执行所花费的时间称之为钟鸣（chime)。执行由m个convoy构成的向量序列需要m次钟鸣</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-009-a1931e03afd7.png" alt="">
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
  .w1 { flex: 0 0 44.5%; }
  .w2 { flex: 0 0 53.9%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 7.2.3 多车道

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>向量指令形式和传统标量指令相同，但一条向量指令就能让数十、上百个运算操作执行。这来源于多个深度流水化向量功能单元具有的高度时间和空间并行能力</li><li>向量算术指令让所有源向量寄存器第N个元素同步运算，构造出高度流水化的向量单元，这种模式形成一条处理通道</li><li>可以通过添加更多车道来提高向量功能单元的峰值吞吐量</li><li>每个车道都包含向量寄存器堆的一部分和来自每个向量功能单元的一个执行流水线。以每个时钟周期一个元素组的速度执行向量指令</li><li>标量处理器（或控制处理器）向所有车道广播标量值</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-010-88125606d85e.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<ul><li>向量寄存器分散在各个车道中。每个车道保存每个向量寄存器每4个元素中的1个。此图显示了三个向量功能单元，包括一个浮点加法、浮点乘法和载入-存储单元。向量算术单元各包含4条流水线，每个车道1条，它们共同完成一条向量指令</li></ul>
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
  .w1 { flex: 0 0 54.4%; }
  .w2 { flex: 0 0 44.0%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 7.2.4 处理变长向量

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>向量寄存器是固定长度的，其最大元素数目定义为MVL（Maximal Vector Length）</li><li>实际向量长度是多样的，通常不等于MVL</li><li>增加一个向量长度寄存器（VLR)。VLR控制所有向量运算的长度，包括向量载入与存储运算</li><li>引入分段开采(strip mining)技术，把长向量切成一组等于或者小于MVL的“短”向量，每次执行一个</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-012-859afeec5d18.png" alt="">
<table><thead><tr><th>for(i=0;i&lt;n;i=i+1)<br>Y[i]=a×X[i]+Y[i];</th></tr></thead><tbody></tbody></table>
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch7/img-011-2896f82231d8.png" alt="">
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
  .w1 { flex: 0 0 45.8%; }
  .w2 { flex: 0 0 52.6%; }
</style>

## 7.2.5 处理分支向量

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>向量处理时，元素处理存在条件（IF语句）、稀疏矩阵是向量化程度低的两个主要原因</li></ul>
<p class="cap">常见扩展称为向量掩码控制</p>
<ul><li>掩码寄存器使用布尔向量来控制一条向量指令中每个元素运算的条件执行</li><li>在启用向置掩码寄存器时，任何向量指令都只允许位为1的相应向量元素来执行</li><li>向量掩码寄存器全置为1，后续向量指令将针对所有向量元素执行</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-013-14612fc56df8.png" alt="">
<img src="images/ca-ch7/img-014-30f0b37e7d89.png" alt="">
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
  .w1 { flex: 0 0 50.5%; }
  .w2 { flex: 0 0 48.0%; }
</style>

## 7.2.6 高带宽内存组

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>如果存储器组发生停顿，则会降低有效并发处理吞吐量</li><li style="margin-left:0.9em">在无停顿情况下执行向量操作，那么向量初始化速率就等于提取或存储新字的速度。</li><li style="margin-left:0.9em">保持每个时钟周期提取或存储一个字的速率，存储器系统必须提供足够的数据读写带宽。将访问对象分散在多个独立存储器体中，保证所需速率</li><li>需要大量存储器体可以高效地处理访问多行或多列数据的向量载入或存储指令</li><li style="margin-left:0.9em">许多向量计算机每个时钟周期可以执行多个载入或存储操作，存储器体的周期时间通常比处理器周期时间高几倍。为了支持多个并发内存操作，存储器系统需要有多个体，并能够独立控制对这些体的寻址。</li><li style="margin-left:0.9em">大多数向量处理器支持载入或存储非连续数据字的功能。在此类情况下，需要进行独立的体寻址，而不是交叉寻址。</li><li style="margin-left:0.9em">大多数向量计算机支持多个处理器共享存储器，所以每个处理器会生成其自己的独立寻址流</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-015-83d228803510.png" alt="">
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
  .w1 { flex: 0 0 66.1%; }
  .w2 { flex: 0 0 32.3%; }
  .w3 { flex: 0 0 100.0%; }
  .w4 { flex: 0 0 100.0%; }
</style>

## G.2.1 处理多维数组

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>向量中相邻元素在内存中的位置可能并不一定连续</li><li>要么行中的元素在内存中不相邻，要么列中的元素在内存中不相邻</li><li>对于等间隔数据访问，可以通过收集（gather）指令把等间距放置的元素装载到一个寄存器中素，元素之间地址距离称为步幅</li><li>利用具有步幅功能的向量载入-存储指令，向量处理器可以处理大于1的步幅，这种步幅称为非单位步幅。向量处理器的主要优势之一就是能够访问非连续存储器位置，并对其进行调整，放到一个紧密存储结构中</li><li>为了支持大于1的步幅，会使存储器系统变得复杂。在引入非单位步幅之后，就有可能频繁访问同一个组。当多个访问对一个存储器组产生竞争时，就会发生存储器组冲突，从而使某个访问陷入停顿。如果满足以下条件则会产生组冲突，从而产生停顿</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-016-fb07e744ef90.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch7/img-018-b23c39d0ff51.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w4">
<img src="images/ca-ch7/img-017-d22b18ebbb49.png" alt="">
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
  .w1 { flex: 0 0 57.4%; }
  .w2 { flex: 0 0 41.0%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## G.2.2 处理稀疏矩阵

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>向量计算机需要处理常见的稀疏矩阵</li><li>支持稀疏矩阵的主要机制是采用索引向量的集中-分散操作。这种运算目的是支持在稀疏矩阵的压缩表示（即不包含零）和正常表示（即包含零）之间进行转换。集中操作是获取索引向量，并在此向量中提取元素。元素位置的确定是将基础地址加上索引向量中给定的偏移量，指向向量寄存器中的一个紧凑（dense）向量。在以紧凑形式对这些元素进行操作之后，再使用同一索引向量，通过分散（Scatter）存储操作，以扩展方式存储这一稀疏向量</li><li>集中-分散操作允许以向量模式运行带有稀疏矩阵的代码</li><li>在GPU中，所有载入操作都是集中，所有存储都是分散</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-019-29846e79ed32.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch7/img-020-29592755cdfe.png" alt="">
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
  .w1 { flex: 0 0 50.5%; }
  .w2 { flex: 0 0 48.0%; }
</style>

## G.2.3 向量体系结构编程

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>向量体系结构的优势在于编译器可以在编译时判定某段代码是否可以向量化</li><li>运行在向量模式取决于程序本身的结构</li><li>两种代码版本在CrayY-MP上运行时，以向量模式运行的运算比例。第一个版本仅对源代码进行了编译器优化，而第二个版本则利用了CrayResearch程序员团队给出的一些提示。对向量处理器上的应用程序性能进行多次研究后发现，编译器向量化水平的变化范围很大。提示优化版本在代码的向量化上显示出显着的优势，编译器本身无法很好地向量化。但两种情况下，所有代码都有50%以上向量化。平均向量化从大约70%提高到大约90%</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-021-fe90b1fb2dca.png" alt="">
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

## 7.3 SIMD指令集 -7.3.1 SIMD多媒体扩展指令集

- 向量处理器是支持向量指令集的完整向量专用处理器硬件形态，通常仅用在高性能超算领域
- 商业处理器在兼容已有软件基础之上，以多媒体扩展集方式支持向量处理
- 和向量指令一样，SIMD指令规定了对数据向量的相同操作。一些向量机器拥有大型寄存器堆，比如RV64V向量寄存器，8个向量寄存器中的每一个都可以保存64个64位元素，SIMD指令与之不同，它指定的操作数较少，因此使用的寄存器堆也较小
- SIMD扩展主要进行了以下3项简化：（1）无向量长度寄存器；（2）无步长或者集中-分散数据传输指令；（3）无掩码寄存器。

![w:400](images/ca-ch7/img-022-9fd2a07276f8.png)

![w:400](images/ca-ch7/img-023-158756c3dc47.png)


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
  .w1 { flex: 0 0 43.6%; }
  .w2 { flex: 0 0 54.8%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 7.3.1 SIMD多媒体扩展指令集 -2 Intel

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>1996年增加的MMX指令，确定了64位浮点寄存器，所以基本指令可以同时执行8个8位运算或4个16位运算</li><li>1999年推出了流式SIMD扩展(SSE)，增加了宽128位的独立寄存器，所以现在的指令可以同时执行16个8位运算、8个16位运算或4个32位运算。它还能并行执行单精度浮点运算</li><li>2010年扩展了高级向量扩展（AVX)，再次将寄存器的宽度加倍，变为256位，并提供了一些指令，将针对所有较窄数据类型的运算数目翻了一番</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-024-c6d530f14498.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch7/img-025-6ed746f6d6cb.png" alt="">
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
  .w1 { flex: 0 0 44.6%; }
  .w2 { flex: 0 0 53.9%; }
</style>

## 7.3.1 SIMD多媒体扩展指令集 -3 例子

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>多媒体SIMD扩展优势在于简单：</li><li style="margin-left:0.9em">尽量复用现有硬件，添加标准算术单元</li><li style="margin-left:0.9em">无需维护额外向量处理状态</li><li style="margin-left:0.9em">有限向量长度减少对于存储器带宽的需要</li><li style="margin-left:0.9em">SIMD复用现有内存访问和缺页处理机</li><li>SIMD扩展对于操作数的每个SIMD指令用独立的数据传送（这些操作数在存储器中是对齐的），所以它们不能跨越页面边界。固定长度的简短SIMD“向量”还能够引入一些符合新媒体标准的指令</li><li>由于SIMD多媒体扩展的特有本质，使用这些指令的最简便方法就是通过库或用汇编语言编写</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-026-a45d8937b7a5.png" alt="">
</div>
</div>
</div>


---

## G.3.1 Roofline可视性能模型

- SIMD处理器实际性能同时依赖于数据读写和计算能力，通常使用Roofline模型直观比较各种SIMD体系结构的浮点性能
- 运算强度定义为运行程序的浮点运算数除以访存总字节数。一些计算核的算术强度正比于问题规模
- 可获得的GFLOP/s=Min(峰值存储器带宽x运算强度，峰值浮点性能）


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 7.4图像处理器

- 图像处理器（Graphics Processing Units，GPU）最早作为主机的显示卡用来加速图形处理和视频显示
- 后来NVIDIA为代表GPU厂商提供专用编程语言能够利用GPU的计算能力，GPU成为一种通用计算平台（General-Purpose GPU，GPGPU）
- 目前已经在高性能图像处理领域（例如高画质游戏）、机器学习和超算等计算密集型领域广泛应用，也是人工智能、加密货币等产业的硬件基础
- GPU目前仍作为计算加速器，而不是通用处理器，因此需要和主机CPU合作运行
- NVIDIA开发一种类似C的编程语言和编程环境，从而帮助GPU程序员开发异构并行计算，称为计算统一设备体系结构 (Compute Unified Device Architecture，CUDA)，提供一种跨CPU和GPU平台的并行C/C++编程语言，类似于OpenGL
- GPU的编程模型基于CUDA线程，作为基础的并行调度单元


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 7.4.1 GPU编程模型

- CUDA程序示例：
  - 为了区分GPU(设备）与主机CPU，CUDA使用_device_或_global_表示前者，使用_host_表示后者
  - 被声明为_device_或_global_functions的CUDA变量被分配给GPU存储器,可以供所有多线程SIMD处理器访问
  - 对于在GPU上运行的函数name进行拓展函数调用的语法为

![w:560](images/ca-ch7/img-027-6b129bfb22f8.png)

![w:400](images/ca-ch7/img-029-a4f3b7177851.png)

![w:400](images/ca-ch7/img-028-88fd8b31c4da.png)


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
  .w1 { flex: 0 0 46.1%; }
  .w2 { flex: 0 0 52.3%; }
</style>

## 7.4.2 GPU计算结构

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>GPU基本概念体系。使用CUDA术语来描述软件,而用向量处理器相关概念介绍硬件。再将它们对应到NVIDIA GPU的官方术语</li><li>以GPU-NVIDIA为例，使用Pascal体系结构阐述上面CUDA并行编程语言的术语。GPU硬件包含一组用来执行线程块网络（向量化循环体）的多线程SIMD处理器，也就是说，GPU是一个由多线程SIMD处理器组成的多处理器</li><li>NVIDIA-GPU架构围绕可扩展的多线程流式多处理器(SM:StreamingMultiprocessors)阵列构建。网格的块被枚举并分发到具有可用执行能力的多处理器。一个线程块的线程在一个SM上并发执行，多个线程块可以在一个SM上并发执行</li><li>采用了一种称为SIMT（Single-Instruction,Multiple-Thread:单指令，多线程）的独特架构</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-030-7673a32e29e0.png" alt="">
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

## 7.4.2 GPU计算结构 -2 软件硬件映射

- GPU能很好地解决数据级并行问题。这两种类型拥有集中-分散数据传送和掩码寄存器，GPU处理器的寄存器要比向量处理器更多
- 向量计算机通常是编译时用软件来实现指令调度等功能，而GPU使用运行时硬件调度实现相应功能
- GPU在单个多线程SIMD处理器中使用多线程机制来隐藏存储器延迟。如要在向量体系结构和GPU编写高效代码，程序员还需要考虑SIMD操作分组
- 网格是运行在GPU上、由一组线程块构成的代码


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 7.4.2 GPU计算结构 –3 多线程SIMD处理器

- GPU有许多并行功能单元，每个都是深度流水化的，而不是像向量处理器中仅向量处理单元流水化，具有独立PC的完整处理器，使用线程进行编程
- SIMD线程调度程序包括一个记分牌，标识哪些SIMD指令线程已经做好运行准备，然后将它们发送给分发单元，以在多线程SIMD处理器上运行
- 两级硬件调度程序：
  - （1)线程块调度程序，将线程块（向量化循环体）分配给多线程SIMD处理器，确保线程块被分配给其局部存储器拥有相应数据的处理器
  - （2)SIMD处理器内部的SIMD线程调度程序，由它来调度应当何时运行SIMD指令线程

![w:400](images/ca-ch7/img-031-9c92cb5c333d.jpg)


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 7.4.2 GPU计算结构 –4 SIMD指令的线程调度

- 每个SIMD处理器中的车道数在各代GPU中是不同的
- SIMD指令线程是相互独立的，SIMD线程调度程序可以选择任何已经准备就绪的SIMD指令线程，而不需要立刻执行线程序列中的下一条SIMD指令
- SIMD线程调度程序在不同时间以不同顺序选取SIMD指令线程
- 调度器选择一个就绪SIMD指令线程并同步向所有SIMD发出指令执行SIMD线程的车道。因为SIMD指令的线程是独立的，调度器每次可能会选择不同的SIMD线程

- 为了能够执行多个SIMD指令线程，需要在创建SIMD指令线程时在每个SIMD处理器上动态分配一组物理寄存器，并在退出SIMD线程时加以释放


---

## 7.4.2 GPU计算结构 –4 SIMD指令的线程调度

![w:459](images/ca-ch7/img-032-2086404e1838.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## G.4 GPU指令集体系结构 -2 PTX操作类型

- 与通用处理器不同，NVIDIA编译器的指令集目标是硬件指令集的一种抽象。PTX(并行线程执行）为编译器提供了一种稳定的指令集，可以实现各代GPU之间的兼容性
- 向程序员隐藏了硬件指令集。PTX指令描述了对单个CUDA线程的操作，通常与硬件指令一对一映射，但一个PTX指令可以扩展到许多机器指令
- PTX使用无限数量的逻辑一次写寄存器，而编译器需要把PTX寄存器分配到具体的物理向量寄存器（这和超标量处理器正好相反，后者有固定数量的体系结构显示寄存器，而内部有大量临时寄存器）

![w:400](images/ca-ch7/img-034-99ef636485cc.png)

![w:385](images/ca-ch7/img-033-e9aa84c171e8.png)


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
  .w1 { flex: 0 0 50.4%; }
  .w2 { flex: 0 0 48.0%; }
</style>

## G.4 GPU指令集体系结构 -3 基本PTX线程指令

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>基本指令集。所有指令可以由1位断言寄存器进行判定，这些寄存器可以由设置断言指令（setp）来设定。控制流指令位函数call和return，线程exit、branch以及线程块内线程的屏障同步（bar.sync）。在分支指令之前放置断言就可以提供条件分支。编译器或PTX程序员将虚拟寄存器声明为32位或64位有类型或无类型值</li></ul>
<img src="images/ca-ch7/img-035-2886b146a8ed.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-036-0ab9434b6e00.png" alt="">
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

## G.4 GPU指令集体系结构 -4 例子

- CUDA编程模型为每个循环迭代指定一个CUDA线程，为每个线程块指定一个唯一的识别编号（blockIdx)，也为块中的每个CUDA线程指定一个唯一识别编号（threadIdx)
- GPU与向量体系结构不同，它们没有分别用于顺序数据传送、步幅数据传送和集中-分散数据传送的指令。所有数据传送都采用集中-分散方式

![w:400](images/ca-ch7/img-037-39fe7d46675f.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## G.4 GPU条件分支

- 向量体系结构和GPU在处理IF语句方面非常相似，前者主要以软件实现这一机制，硬件支持非常有限，而后者则利用了更多的硬件
- GPU分支硬件使用显式断言寄存器、内部掩码、分支同步桟和指令标记来控制分支何时分为多个执行路径，这些路径何时会汇合
- GPU硬件指令级别，控制流包括分支、跳转、索引跳转、调用、索引调用、返回、退出和管理分支同步栈的特殊指令
- GPU硬件为每个SIMD线程提供了私有栈；一个堆栈项包含一个标识符标记、一个目标指令地址和一个目标线程活动掩码
- PTX汇编程序通常会将用PTX分支指令编码的简单外层IF/THEN/ELSE语句优化为设有断言的GPU指令，不采用任何GPU分支指令
- PTX汇编程序识别出循环分支，并生成GPU分支指令，跳转到循环的顶部，用特殊栈指令来处理各个跳出循环的车道，并在所有车道完成循环之后，使这些SIMD车道汇合
- GPU设定断言指令（表7.7中的setp)对IF语句的条件部分求值
- PTX汇编程序在每个SIMD线程中的适当条件分支指令上设置“分支同步”标记，这个标记会在找中压入当前活动掩码
- 如果所有掩码位都被设置为1,那么THEN结束的分支指令将略过ELSE部分的指令。当所有掩码位都为零时，对于THEN部分也有类似优化，条件分支将跳过THEN指令


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## G.4 GPU条件分支 -2 例子

- IF语句可以编译为以下PTX指令（假定R8已经拥有经过调整的线程ID),*Push、*Conp、*Pop表示由PTX汇编程序插入的分支同步标记，用于压入旧掩码、对当前掩码求补，弹出恢复旧掩码
- IF_THEN_ELSE语句中的所有指令通常都是由SIMD处理器执行

![w:400](images/ca-ch7/img-038-81e74096fd86.png)

![w:400](images/ca-ch7/img-039-d1d37131215a.png)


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
  .w1 { flex: 0 0 52.4%; }
  .w2 { flex: 0 0 46.0%; }
</style>

## G.4 GPU存储器结构

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>GPU存储器由所有网格共享，本地存储器由线程块中的所有SIMD指令线程共享，专用存储器由单个CUDA线程私有。多线程SIMD处理器中的每个SIMD车道获得片外DRAM的一个私有部分，称之为私有存储器，用于栈帧、溢出寄存器和不能放在寄存器中的私有变量。SIMD车道不共享私有存储器</li><li>每个多线程SIMD处理器本地的片上存储器称为本地存储器。它是一个小的暂存内存，具有几十周期的存取延迟和每周期128字节的高带宽，可以用于本线程和线程块需要临时保存的数据</li><li>主机通用CPU可以读取或写入GPU存储器。但本地存储器不能供主机使用，它是每个多线程SIMD处理器专用的。私有存储器也不可供主机使用</li><li>GPU通常不是依赖大型缓存来保存应用程序的整个工作集，而是使用较少的流式缓存，依靠大量的S1MD指令多线程来隐藏DRAM的较长延迟</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch7/img-040-dae368053ebf.png" alt="">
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
  h2 { font-size: 1.3em; }
  .cell li { line-height: 1.1; margin: 0; }
  .cell table { font-size: 0.62em; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 150px !important; }
  .grid { gap: 7px; }
  .grow { gap: 9px; }
  .w1 { flex: 0 0 45.5%; }
  .w2 { flex: 0 0 53.0%; }
  .w3 { flex: 0 0 48.3%; }
  .w4 { flex: 0 0 50.2%; }
  .w5 { flex: 0 0 100.0%; }
</style>

## G.4 Pascal GPU体系结构新特性

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>Pascal双SIMD线程调度器模块图</li></ul>
</div>
<div class="cell w2">
<ul><li>Pascal GP100 GPU的多线程SIMD处理器的框图</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch7/img-041-043f3d5fae4b.png" alt="">
</div>
<div class="cell w4">
<img src="images/ca-ch7/img-042-ace69b3e3789.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w5">
<ul><li>高带宽内存：PascalGP100使用堆叠式高带宽内存(HBM2)</li></ul>
<p class="cap">芯片到芯片的高速互连</p>
<p class="cap">统一虚拟内存和分页机制支持</p>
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

## 7.4.3 向量体系结构、扩展指令集和GPU的异同 -1

- GPU 和向量体系结构、多媒体扩展指令集有许多相似之处。但是每个领域大量似是而非的概念会让人迷惑，难以理解数据级并行及相应处理硬件的本质。
- 一个向量的每个元素可以并行处理，具有数据级并行潜力，可以从空间和并行性时间并行性两个方面进行处理
- SIMD 处理器，顾名思义是一条指令对多个数据元素进行同时处理，那么就需要设置多个处理单元，每个单元处理一个元素。因此 SIMD 更强调空间并行性，需要多个车道。
- 而向量体系结构在提出时，由于硬件成本很高，更多采用流水线的方式从空间并行性角度提高性能。而 GPU 则结合了上面两种类型，同时挖掘时间并行性和空间并行性。


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 7.4.3 向量体系结构、扩展指令集和GPU的异同 -2

- GPU与向量处理器与有很多类似。单个SIMD处理器像独立MIMD处理核一样，就好像是向量计算机拥有多个向量处理器，两者之间最大的区别是多线程机制
- RV64V寄存器堆拥有整个向量，也就是说，由64个双精度值构成的连续块。相反，GPU中的单个向量会分散在所有SIMD车道的寄存器中
- SIMD处理器的工作方式与向量处理器非常类似。但实际上，GPU中的车道要多很多，所以GPU“钟鸣”更短一些
- 与向量化循环最接近的GPU术语是网格，PTX指令与向量指令最接近，这是因为SIMD线程向所有SIMD车道广播PTX指令
- 两种体系结构中的存储器访问指令，所有GPU载入都是集中指令，所有GPU存储都是分散指令
- 这两种体系结构采用了非常不同的方法来隐藏存储器延迟。向量体系结构通过计算功能的深度流水化访问让向量的所有元素分担这一延迟，GPU使用多线程隐藏存储器延迟
- 关于条件分支指令，两种体系结构都使用掩码寄存器来实现
- 向量计算机的控制处理器在向量指令的执行过程中扮演着重要角色，GPU中没有控制处理器
- 向量计算机中的标量处理器执行向量程序的标量指令，标量处理器可能要比向量处理器慢一些


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 7.4.3 向量体系结构、扩展指令集和GPU的异同 -3

- 从高层角度来看，具有多媒体SIMD指令扩展的多核计算机的确与GPU有一些相似之处。这两种多处理器的处理器都使用多个SIMD车道，只不过GPU的处理器更多一些，车道数要多很多
- GPU使用的流式缓存要小一些，多核计算机使用大型多级缓存，以尝试完全包含整个工作集
- 它们都使用64位地址空间，不过GPU中的物理主存储器要小得多。尽管GPU支持页面级别的存储器保护，但它们都不支持需求分页
- 在传统计算机中，标量处理器和多媒体SIMD指令紧密集成在一起；它们由GPU中的I/O总线隔离，它们甚至还有独立的主存储器。GPU中的多个SIMD处理器使用单一地址空间，但这些缓存不是像传统的多核计算机那样是一致的。多媒体SIMD指令与GPU不同，它不支持集中-分散存储器访问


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

## G.4.5 向量体系结构、扩展指令集和GPU的异同 -4

- GPU实际上就是多线程SIMD处理器，只不过与传统的多核计算机相比，它们的处理器更多、每个处理器的车道更多，多线程硬件更多

![w:191](images/ca-ch7/img-044-ff912e4348fd.png)

![w:233](images/ca-ch7/img-043-80da584136da.png)


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 本章附录

- 附录 G 进一步介绍了向量计算机相关的高级内容，并按照本章相关主题进行了分类
- 在 7.2 节的基础之上讲解了 RV64V 向量指令集（附录 G.2.1）、处理多维数组（附录G.2.2）、向量处理稀疏矩阵（附录 G.2.3）和向量体系结构编程（附录 G.2.4）
- 在 7.3 节的基础之上讲解了 Roofline 可视性能模型（附录 G.3.1）
- 在 7.4 节的基础之上讲解了 GPU 指令集体系结构（附录 G.4.1）、 GPU 条件分支（附录 G.4.2）、 GPU 存储器结构（附录 G.4.3）、 Pascal GPU 体系结构新特性（附录 G.4.4）、概念辨析（向量体系结构、扩展指令集和 GPU 概念辨析）（附录 G.4.5）。


---

## 本章小结

本章知识结构回顾：

- 7.1 数据级并行
- 7.2 向量处理器
- 7.3 SIMD指令集
- 7.4 图像处理器


---

<!-- _class: lead -->

## 习题
