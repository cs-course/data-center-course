---
marp: true
theme: gaia
title: 计算机系统结构
math: katex
paginate: true
---

# 第4章 指令级并行处理

<!-- _class: lead -->

**施展**
武汉光电国家研究中心 & 计算机学院
华中科技大学

---

## 学习目标

- 理解指令级并行概念
- 掌握静态指令调度及其方法
- 掌握动态指令调度及其方法
- 掌握高级动态分支预测原理及其实现方法
- 理解多线程技术、类型及效果
- 理解华为泰山处理器流水线


---

## 主要内容

- 4.1 指令级并行概念
- 4.2 静态指令调度
- 4.3 动态指令调度
- 4.4 高级动态分支预测
- 4.5 基于硬件的推测
- 4.6 多线程
- 4.7 华为泰山处理器


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.1 指令级并行概念

- 在理想情况下，N级流水线（完成指令/时钟周期），则CPI（平均每条指令周期数）为1
- 每个时钟周期同执行指令数量为N，指令并行度（Instruction-Level Parallelism，ILP）为N
- 存在结构、数据和控制冲突，单条流水线实际CPI通常大于1
- 从软件和硬件两个方面提高指令级并行度（ILP）
  - 软件方面，不影响结果的前提下，优化指令顺序以最大化使用硬件的并行能力，称之为静态指令调度
  - 在硬件方面，提升最大指令执行并行度，并通过动态调度指令最大化实际ILP，称之为动态指令调度

![w:400](images/ca-ch4/img-000-11e57f7af0e7.png)

- (A)复杂流水线抽象结构                  (B)流水线处理抽象表示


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
  .w1 { flex: 0 0 54.3%; }
  .w2 { flex: 0 0 44.2%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 4.2 静态指令调度

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>虽然流水线实现冲突检测和重定向硬件，但是不能完全消除冲突及停顿</li><li>复杂流水线结构（例如浮点流水线）中，不同执行部件延迟可能长短不一，更难消除</li><li>编译器可以尝试调度指令来避免流水线停顿；这种方法称为编译器调度或静态指令调度</li><li>在一条CPU流水线中（例如浮点流水线），一条指令与它相关另一类指令的流水线延迟是确定的，通常必须隔开一定的时间周期</li><li>编译器尽量把无关指令插入这两条相关指令之间，从而减少停顿，</li></ul>
</div>
<div class="cell w2">
<table><thead><tr><th>生成结果的指令</th><th>使用结果的指令</th><th>延迟（时钟周期）</th></tr></thead><tbody><tr><td>浮点算术运算</td><td>另一个浮点算术运算</td><td>3</td></tr><tr><td>浮点算术运算</td><td>存储双精度值</td><td>2</td></tr><tr><td>载入双精度值</td><td>浮点算术运算</td><td>1</td></tr><tr><td>载入双精度值</td><td>存储双精度值</td><td>0</td></tr></tbody></table>
</div>
</div>
<div class="grow">
<div class="cell w3">
<ul><li>简单指令级调度针对基本块（Basic Block），也就是除入口外没有其他转入分支，除出口外没有其他转出分支。但基本块内可利用的指令并行度是非常有限。对于典型的RISC程序，平均分支频率在15％到25％之间，也就是基本块仅有3~6条非分支指令</li></ul>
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
  .w1 { flex: 0 0 48.6%; }
  .w2 { flex: 0 0 49.9%; }
</style>

## 4.2.1 基本流水线调度和循环展开 -1 基本调度

<div class="grid">
<div class="grow">
<div class="cell w1">
<table><thead><tr><th>for(i=0;i&lt;=999;i=i+1)<br>x[i]=x[i]+y[i];</th></tr></thead><tbody></tbody></table>
<table><thead><tr><th>Loop:</th><th>fld</th><th>f0,0(x1)</th><th>f0＝数组元素</th></tr></thead><tbody><tr><td></td><td>fadd.d</td><td>f4,f0,f2</td><td>加上f2中的标量</td></tr><tr><td></td><td>fsd</td><td>f4,0(x1)</td><td>存储结果</td></tr><tr><td></td><td>addi</td><td>x1, x1,-8</td><td>使指针减8个字节（双字）</td></tr><tr><td></td><td>bne</td><td>x1, x2,Loop</td><td>x1！=x2时跳转</td></tr></tbody></table>
<ul><li>通过调度，每7个时钟周期完成一次循环迭代，并写回一个数组元素，但对元素进行的实际运算仅占用这7个时钟周期中的3个（载入、求和与存储）。其余4个时钟周期包括循环开销addi，bne和2次停顿</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-001-e29f6370238c.png" alt="">
</div>
</div>
</div>


---

## 4.2.1 基本流水线调度和循环展开 -2 循环展开

![w:208](images/ca-ch4/img-002-112e2c272a4a.png)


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
  .w2 { flex: 0 0 49.2%; }
</style>

## 4.2.1 基本流水线调度和循环展开 -3 循环间调度

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch4/img-003-65b09efd5468.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-004-e4bed23c72cf.png" alt="">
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

## 4.2.2 超长指令字和软件流水 -1 概念

- 多发射处理器大致分为三类
  - 静态调度超标量处理器（在每个周期内发射的指令数是可变的）
  - 动态调度超标量处理器（超标量处理器内部包含多个流水线，但每个时钟可能发射不同数目的指令）
  - VLIW(超长指令字）处理器
    - VLIW处理器每个时钟周期发射固定数目的指令，这些指令可以设置为两种格式之1）长指令和2）固定指令数量的指令包。每周期发射指令之间是并行的，能够显式表示。VLIW处理器依赖于编译器的静态调度

![w:208](images/ca-ch4/img-005-0af55b786b08.png)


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
  .w1 { flex: 0 0 46.8%; }
  .w2 { flex: 0 0 51.7%; }
</style>

## 4.2.2 超长指令字和软件流水 -2 VLIW调度

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>考虑一个VLIW处理器，可以同时执行5种运算，具体是：一个整数运算（包含分支)、两个浮点运算和两个存储器存取。VLIW指令可能包含与每个功能单元相对应的一组指令字段，每个指令字段可能为16~24位，总指令长度介于80~120位之间。Intel Itanium 1和2的每个指令包中包含6个运算（也就是说，它们允许同时发射两个3指令包)</li><li>代码序列必须具有足够并行指令，以填充可用操作槽，使每个功能单元保持工作状态</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-006-1b0455dd7ff2.png" alt="">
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
  .w1 { flex: 0 0 30.5%; }
  .w2 { flex: 0 0 34.5%; }
  .w3 { flex: 0 0 31.9%; }
</style>

## 4.2.2 超长指令字和软件流水 -3 软件流水

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>调整循环方式，把来自不同迭代的相同指令一起发射执行，当然这几条指令在硬件上能够并行执行，这称之为软件流水线</li></ul>
<img src="images/ca-ch4/img-007-9f695775ec6e.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-008-2b0b69dcfa6a.png" alt="">
</div>
<div class="cell w3">
<img src="images/ca-ch4/img-008-2b0b69dcfa6a.png" alt="">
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

## 4.2.3 编译器静态指令调度原则

- 编译器对于静态发射或静态调度的处理器非常重要，它增加软件的指令级并行度，以充分发挥处理器中各功能单元的并发潜力
- 为了获得最终展开后的代码，必须进行如下判定和变换
  - 确认循环间迭代不相关（循环维护代码除外），判定展开循环是有用的。
  - 使用不同寄存器，以避免由于不同运算使用相同寄存器而导致的数据相关。
  - 去除多余的测试和分支指令，并调整循环终止与迭代代码。
  - 观察不同迭代中的载入与Store指令互不相关，判定展开后的循环中的载入和Store指令交换位置之后，分析存储器地址，确定它们没有引用同一地址。
  - 对代码进行调度，保留任何必要相关，以得到与原代码相同的结果
- 3种不同因素会限制循环展开带来的好处
  - （1）每次展开操作分摊的开销数目降低（2）代码规模限制（3）编译器限制


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.3 动态指令调度

- 动态调度通过硬件调度指令的执行顺序以减少停顿，同时保持数据流和异常处理行为
  - 解耦程序代码和硬件流水线实现，针对一种流水线编译的代码无需重新编译就可高效运行在另一种流水线上
  - 实现软件无关性，能够处理编译代码时无法优化的相关性；比如，一些相关可能涉及存储器引用或者与数据值有关的分支；又或可能源自使用动态链接或动态分发的现代编程环境
  - 动态处理预料之外的延迟，比如当发生缓存缺失时，可以执行其他代码。可以拓展动态调度到硬件推测执行，能够获得更多的指令并行优势。但注意，动态调度代价是大量增加硬件开销和复杂度
- 静态调度使用编译器优化程序指令流，减少指令间冲突。动态调度不改变程序指令流，但通过调度能够尽量避免相关性停顿
- 动态调度和静态调度通常共同优化代码


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.3.1 指令动态调度思想

- 顺序发射与执行，如果一条指令停顿在流水线中，后续指令则不能继续进行
- 流水线中两条相邻指令存在相关性，就可能导致冲突和停顿
- 在fadd.d和fsub.d之间（f8）存在反相关，如果流水线在fadd.d之前执行fsub.d(fadd.d在等待fdiv.d),将产生WAR冲突。与此类似，fadd.d和fmul.d之间（f6）存在输出相关。后面将会看到，利用寄存器重命名可以避免这些冲突
- 乱序执行和完成将会导致异常处理变得复杂
  - (1)流水线在执行导致异常的指令时，可能已经完成了按照程序顺序的后续指令
  - (2)流水线在执行导致异常的指令时，可能还没有完成前序指令

| fdiv.d | f0,f2,f4 |
|:---:|:---:|
| fadd.d | f10,f0,f8 |
| fsub.d | f8,f8,f14 |

| fdiv.d | f0, f2, f4 |
|:---:|:---:|
| fadd.d | f6, f0, f8 |
| fsub.d | f8, f10, f14 |
| fmul.d | f6, fl0, f8 |


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.3.2 记分牌调度 -1 概念

- 记分牌的目标是：在没有结构性冲突时，保持每时钟周期1条指令的执行速率。因此，当下一条指令停顿时，如果其他指令不依赖于任何活动指令或停顿指令，则发射和执行这些指令
- 记分牌全面负责指令发射与执行，包括所有冲突检测任务。为了提高并行执行能力，在EX级中同时执行多条指令，因此配置多个功能单元或流水化功能单元。由于这两种功能对于流水线控制来说基本上是等价的，所以假定处理器拥有多个功能单元
- fadd.d和fsub.d之间存在反相关（WAR），例如，当fsub.d目标寄存器和fadd.d的源寄存器为f8时将会发生此种冲突。与此类似，为避免输出相关性，也必须检查WAW冲突，如果fsub.d也把结果写到f10，就会产生这种冲突。后面将会看到，记分牌通过停顿存在WAR和WAW的后续指令，避免了这两种冲突

| fdiv.d   f0,f2,f4 |  |
|:---:|:---:|
| fadd.d   f10,f0,f8 |  |
| fsub.d   f8,f8,f14 |  |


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
  .w1 { flex: 0 0 54.2%; }
  .w2 { flex: 0 0 44.3%; }
</style>

## 4.3.2 记分牌调度 -2 记分牌RISC-V处理器结构

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>CDC6600采用load-store系统结构，有16个功能单元，包括4个浮点单元、5个内存存取单元、7个整数操作单元。在RISC体系结构中同样可以使用记分牌，但主要关注浮点运算</li><li>每条指令需要经历四个执行步骤：</li><li style="margin-left:0.9em">(l)发射：如果一个功能单元空闲，没有其他活动指令以同一寄存器为目标寄存器，则记分牌向功能单元发射指令，并更新其内部数据结构</li><li style="margin-left:0.9em">(2)读取操作数：记分牌监控源操作数是否可用。如果已发射活动指令写目标不是当前指令的源操作数，则该源操作数可用</li><li style="margin-left:0.9em">(3)执行功能单元：类似于RISC-V流水线中的EX段功能，接收到操作数后开始执行。一旦完成执行通知记分牌</li><li style="margin-left:0.9em">(4)写结果：一旦记分牌确定功能单元指令已经完成执行，则检测WAR冲突，如有则停顿这条完成指令</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-010-4167a301b813.png" alt="">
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

## 4.3.2 记分牌调度 -3 记分牌实例

| fdiv.d | f0,f2,f4 |
|:---:|:---:|
| fadd.d | f10,f0,f8 |
| fsub.d | f8,f8,f14 |

- fadd.d和fsub.d都使用f8，存在WAR冲突
- fadd.d有一个源操作数为f8，就是fsub.d的目标寄存器。但fadd.d和前一条指令存在RAW相关。直到fadd.d读取它的操作数为止，记分牌将fsub.d在写结果阶段停顿。一般来说，在以下情况下，不允许一条正在执行的指令写入其结果：
  - 在正在执行的指令前面（即按发射顺序）有一条指令还没有读取其操作数（WAR冲突）
  - 这些操作数之一与正执行指令的结果是同一寄存器（WAW冲突）
- 记分牌未能实现转发技术，一条指令的两个操作数确定可用时，才会从寄存器堆中读取这些操作数。前面简单流水线中，指令会在完成执行之后立即将结果写入寄存器堆（假定没有WAR冲突），而记分牌可能等待间隔几个周期才写入。此外，记分牌中，前一周期结果的写入和后一周期读取操作数不能重叠，会增加一个周期延迟，可通过多端口寄存器堆消除这一拍延迟


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.3.2 记分牌调度 -4 记分牌

- 记分牌是硬件实现的特定数据结构和处理过程，通过与功能单元的交互来控制指令从一个步骤到下一个步骤。记分牌由三个部分构成，如下所述。
- (1)指令状态：标识该指令处于四个步骤中的哪一步。
- (2)功能单元状态：标识功能单元(FU)的状态。共有9个字段用来描述每个功能单元的状态。
- 忙—标识该单元是否繁忙。
- Op—在此单元中执行的运算（例如，加或减)。
- Fi—目标寄存器。
- Fj，Fk—两个源寄存器编号。
- Qj,Qk—两个生成源寄存器Fj、Fk的功能单元。
- Rj,Rk—标记Fj、Fk已准备就绪但尚未读取。在读取操作数后将其设置为“否”。
- ⑶寄存器结果状态：如果一条活动指令以该寄存器为目标寄存器，则指出哪个功能单元将写入每个寄存器。只要没有向该寄存器写入的未完成指令，则将此字段设置为空。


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
  .w1 { flex: 0 0 48.6%; }
  .w2 { flex: 0 0 49.9%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 4.3.2 记分牌调度 -5 记分牌组成

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch4/img-011-eb36d01873cd.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-012-42680c26671f.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch4/img-013-da6aa4051e87.png" alt="">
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
  .w1 { flex: 0 0 49.9%; }
  .w2 { flex: 0 0 48.5%; }
</style>

## 4.3.2 记分牌调度 -6 记分牌处理过程

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>假定浮点功能单元的EX周期延迟如下：加法为2个时钟周期，乘法为10个时钟周期，除法为40个时钟周期。执行上述代码，fmul.d和fdiv.d分别准备好写入结果状态时，状态表中是什么样的</li><li>解答从第二个fld到fmul.d、fadd.d和fsub.d，从fmul.d到fdiv.d和从fsub.d到fadd.d，存在RAW数据冲突。在fdiv.d和fadd.d以及fsub.d之间存在WAR数据冲突。最后，加法功能单元对于fadd.d和fsub.d中存在结构性冲突。当fdiv.d准备好写入其结果时，如表所示</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-014-b9469b1fd8ce.png" alt="">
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
  .w1 { flex: 0 0 40.1%; }
  .w2 { flex: 0 0 58.3%; }
</style>

## 4.3.2 记分牌调度 -7 记分牌指令执行过程中每步需要的检查             和记录操作

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>为使每条指令能够继续执行，记分牌做的工作，并记录在指令继续执行时需要哪些必要的操作。记分牌记录操作数标志符信息，比如寄存器编号。例如，在发射指令时，必须记录源寄存器。因为我们将寄存器的内容称为Regs[D]，其中D为寄存器名称，所以不存在模糊性。例如，Fj[FU]←S1表会导致寄存器名称S1被放在Fj[FU]中，而不是寄存器S1的内容</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-015-a419b16f5689.png" alt="">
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

## 4.3.2 记分牌调度 -8 记分牌限制

- 记分牌利用可用ILP,在最大程度上降低因为程序RAW所导致的停顿数目。在消除停顿方面，记分牌受以下几个因素的影响。
  - 指令间可用并行数：它确定了可执行的独立指令。如果每条指令都依赖于它前面的指令，就没有调度空间了。
  - 记分牌的项数：它决定了流水线为了査找不相关指令可以向前査找多少条指令。这组作为潜在执行对象的指令被称为窗口。记分牌的大小决定了窗口的大小。
  - 功能单元的数目和类型：它决定了结构性冲突频率。
  - 存在反相关和输出相关：它会导致WAR和WAW停顿。
- 第二个、第三个因素可以通过增加记分牌的大小及功能单元的数目来解决；但是，这些改变可能会增加成本，还可能影响时钟周期。WAW和WAR冲突在动态调度处理器中变得更为重要，这是因为流水线暴露了更多的名称相关。如果采用分支预测方案的动态调度，允许重叠执行一个循环的多个迭代，那么WAW冲突也会变得更为频繁


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.3.2 Tomasulo动态调度机制 -1 概念

- 记分牌通过停顿解决反相关和输出相关
- IBM360/91浮点单元使用一种由Robert Tomasulo发明的支持乱序执行方法。它会跟踪指令的操作数何时可用，将RAW冲突降至最低，并在硬件中引入寄存器重命名功能，将WAW和WAR冲突降至最低
- 现代处理器中存在Tomasulo的许多变体
- 跟踪指令相关，在操作数可用时立即执行指令
- 重命名寄存器以避WAR和WAW冲突
- 软件无关性，无需修改编译器,高浮点性能
- 可以扩展
- 处理流水线推测执行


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
  .w1 { flex: 0 0 51.7%; }
  .w2 { flex: 0 0 46.7%; }
</style>

## 4.3.2 Tomasulo动态调度机制 -2 Tomasulo结构

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>指令从指令单元以先进先出(FIFO)的顺序发送到指令队列</li><li>保留站包括操作、实际操作数以及用于检测和解决冲突的信息。load缓冲区具有三个功能：(1)保存有效地址的组成部分，直到它被计算；(2)跟踪正在内存中等待的未完成load；(3)保存已完成加载正在等待CDB的结果</li><li>store缓冲区具有三个功能：（1）保存有效地址的组件直到它被计算出来，（2）保存待Store指令的内存地址，以及(3)保存待存储的地址和值，直到内存单元可用</li><li>FP单元和load单元的结果放在公共数据总线（CDB）上，再送到FP寄存器文件、保留站和存储缓冲区。FP加法器执行加减法，FP乘法器执行乘法和除法</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-016-c945539744c6.png" alt="">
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
  .w1 { flex: 0 0 44.1%; }
  .w2 { flex: 0 0 54.4%; }
  .w3 { flex: 0 0 50.9%; }
  .w4 { flex: 0 0 47.6%; }
</style>

## 4.3.2 Tomasulo动态调度机制 -3 寄存器重命名

<div class="grid">
<div class="grow">
<div class="cell w1">
<table><thead><tr><th>fdiv.d f0,f2,f4<br>fadd.d f6,f0,f8<br>fsd f6,0(x1)<br>fsub.d f8,f10,f14<br>fmul.d f6,f10,f8</th></tr></thead><tbody></tbody></table>
</div>
<div class="cell w2">
<table><thead><tr><th>fdiv.d f0,f2,f4<br>fadd.d S,f0,f8<br>fsd S,0(x1)<br>fsub.d T,f10,f14<br>fmul.d f6,f10,T</th></tr></thead><tbody></tbody></table>
</div>
</div>
<div class="grow">
<div class="cell w3">
<ul><li>共有两处反相关WAR：fadd.d与fsub.d之间（使用f8），以及fsd 与fmul.d之间； fadd.d和fmul.d之间还有输出相关WAW（使用f6），从而一共可能存在3处冲突。也存在三个真数据相关fdiv.d和fadd.d，fsub.d和fmul.d，fadd.d和fsd</li></ul>
</div>
<div class="cell w4">
<ul><li>这三个名相关都可以通过寄存器重命名来消除。为简便起见，假定存在两个临时寄存器S和T，则利用S和T，可以对这一序列进行改写，使其没有任何相关</li></ul>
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

## 4.3.2 Tomasulo动态调度机制 -4 保留站重命名

- Tomasulo方案中，寄存器重命名功能由保留站实现
  - 保留站会缓存等待发射指令的操作数，并且关联到功能部件
  - 保留站在一个操作数可用时马上提取并缓冲它，这样就不再需要从通用寄存器中获取该操作数
  - 等待执行的指令会指定保留站作为输入源
  - 对寄存器
  - 在发射指令时，会将待用操作数的寄存器说明符更名，改为保留站的名字连续进行写入操作并且重叠执行时，只会使得最后一个操作更新寄存器
  - 在发射指令时，会将待用操作数的寄存器说明符更名，改为保留站的名字，这就实现了寄存器重命名功能
  - 使用保留站，而不是集中式寄存器堆，这使得冲突检测和执行控制是分散式的，每个功能单元保留站中保存的信息决定了一条指令在该单元中执行的时机
  - 结果将直接从缓冲它们的保留站中传递给功能单元，无需经过寄存器
  - 旁路是使用由公共结果总线（Common Data Bus,CDB)完成的，它允许同时载入所有等待一个操作数的单元


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.3.2 Tomasulo动态调度机制 -5 指令执行

- 一条指令所经历的3个步骤：
  - 发射——从FIFO指令队列的头部获取下一条指令。如果有一个匹配保留站为空，则将这条指令发送到这个站中，如果操作数值当前已经存在于寄存器，也一并发送到站中。如果没有空保留站，则存在结构性冲突，该指令会停顿，直到有保留站或缓冲区被释放为止。如果操作数不在寄存器中，则一直跟踪将生成这些操作数的功能单元。这一步骤将对寄存器进行重命名，消除WAR和WAW冲突。（在动态调度处理器中，这一阶段有时被称为分派。）
  - 执行——如果还有一个或多个操作数不可用，则在等待计算的同时监视公共数据总线。当一个操作数变为可用时，就将它放到任何一个正在等待它的保留站中。当所有操作数都可用时，则可以在相应功能单元中执行运算。通过延迟指令执行，直到操作数可用为止，可以减少RAW冲突的代价。注意，在同一时钟周期，同一功能单元可能会有几条指令同时变为就绪状态。尽管独立功能单元可以在同一时钟周期执行不同指令，如果单个功能单元有多条指令准备就绪，那这个单元就必须从这些指令中进行选择。对于浮点保留站，可以任意作出选择；但是载入和Store指令可能要更复杂一些
  - 写结果——在计算出结果之后，将其写到CDB上，再从CDB传送给寄存器和任意等待这一结果的保留站（包括存储缓冲区）。Store指令一直缓存在存储缓冲区中，直到待存储值和存储地址可用为止，然后存储器总线空闲时，立即写入结果


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.3.2 Tomasulo动态调度机制 -6 保留站结构

- 每个保留站有以下7个字段。
  - Op：对源操作数S1和S2执行的运算。
  - Qj、Qk：将生成相应源操作数的保留站；当取值为0时，表明已经可以在Vj或Vk中获得源操作数，或者不需要源操作数。
  - Vj、Vk：源操作数的值。注意，对于每个操作数，V字段和Q字段中只有一个是有效的。对于Load指令，Vk字段用于保存偏移量字段。
  - A：用于保存为载入或Store指令计算存储器地址的信息。在开始时，指令的立即数字段存储在这里；在计算地址之后，有效地址存储在这里。
  - Busy：指明这个保留站及其相关功能单元正被占用。
  - 寄存器堆有一个字段Qi
  - Qi：一个运算的结果应当存储在这个寄存器中，则Qi是包含此运算的保留站编号。
  - 如果Qi的值为空（或0)，则当前没有活动指令正在计算以此寄存器为目的地的结果，也就是说这个值就是寄存器的内容。
  - 载入缓冲区和存储缓冲区各有一个字段A，一旦完成了第一个执行步骤，这个字段中就包含了有效地址的结果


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

## 4.3.2 Tomasulo动态调度机制 -7 处理过程

- 假定有如下延迟值：Load指令为1个时钟周期，相加指令为2个时钟周期，乘法指令为6个时钟周期，除法指令为12个时钟周期

![w:208](images/ca-ch4/img-017-ffa66e00a76c.png)

| 1. fld f6,32(x2)2. fld f2,44(x3)3. fmul.d f0,f2,f44. fsub.d f8,f2,f65. fdiv.d f0,f0,f66. fadd.d f6,f8,f2 |
|:---:|

- 第4拍时，功能单元和寄存器结果状态

- 用3个表显示了其结果。Add、Mult和Load之后附加的数字表示保留站的标签Addl是第一加法单元计算结果的标签。此外，我们还给出了一个指令状态表。之所以列出这个表是为了帮助读者理解这一算法；它不是硬件的实际组成部分，而是由保留站来保存每个已发射运算的状态

![w:208](images/ca-ch4/img-018-d0cd54f792a9.png)

![w:208](images/ca-ch4/img-019-77cebbc0f33c.png)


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

## 4.3.2 Tomasulo动态调度机制 -8 处理过程时空图

- 假定有如下延迟值：Load指令为1个时钟周期，相加指令为2个时钟周期，乘法指令为6个时钟周期，除法指令为12个时钟周期

| 指令编号 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| fld f6,32(x2) | I | S | C | W |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| fld f2,44(x3) |  | I | S | C | W |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| fmul.d f0,f2,f4 |  |  | I | s | S | E | E | E | E | E | C | W |  |  |  |  |  |  |  |  |  |  |  |  |  |
| fsub.d f8,f2,f6 |  |  |  | I | S | E | C | W |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| fdiv.d f0,f0,f6 |  |  |  |  | I | s | s | s | s | s | S | E | E | E | E | E | E | E | E | E | E | E | C | W |  |
| fadd.d f6,f8,f2 |  |  |  |  |  | I | S | E | C | W |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

- 第二条Load指令已经完成有效地址的计算，但还在等待存储器单元。我们用数组Regs[]引用寄存器堆，用数组Mem[]引用存储器。记住，在任何时刻，操作数由Q字段或V字段指定。注意，fadd.d指令已经发射（它在WB阶段有一个WAR冲突），可能在fdiv.d开始之前完成。
- 为了更好的理解整个执行过程，接下来给出这段代码执行的完整时空图。其中I表示发射，s表示停顿，S表示操作数准备好开始执行，E表示执行过程，C表示执行结束，W表示写回结果。整体时空图如下表所示。六条指令的完成时间分别为第4、5、12、8、24和10。这是典型的顺序发射，乱序执行和乱序完成


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.3.2 Tomasulo动态调度机制 -9 完整处理过程

| 指令状态 | 等待条件 | 操作或记录工作 |
|:---:|:---:|:---:|
| 发射<br>FP操作 | 站r空 | if (RegisterStat[rs].Qi≠0){RS[r].Qj ←RegisterStat[rs].Qi}else {RS[r].Vj←Regs[rs]; RS[r].Qj←0};if (RegisterStat[rt].Qi≠0){RS[r].Qk←RegisterStat[rt].Qielse {RS[r].Vk←Regs[rt]; RS[r].Qk←0};RS[r].Busy←yes; RegisterStat[rd].Q←r; |
| 载入或存储 | 缓存区r空 | if (RegisterStat[rs].Qi≠0){RS[r].Qj←RegisterStat[rs].Qi}else {RS[r].Vj←Regs[rs]; RS[r].Qj←0};RS[r].A←imm; RS[r].Busy←yes; |
| 仅载入 |  | RegisterStat[rt].Qi←r; |
| 仅存储 |  | if (RegisterStat[rt].Qi≠0){RS[r].Qk←RegisterStat[rs].Qi}else {RS[r].Vk←Regs[rt]; RS[r].Qk←0}; |
| 执行<br>FP操作 | (RS[r].Qj = 0) 和(RS[r].Qk = 0) | 计算结果：操作数在Vj和Vk中 |
| 载入/存储操作步骤1 | RS[r].Qj=0或r是载入-存储队列头 | RS[r].A←RS[r].Vj + RS[r].A; |
| 载入步骤2 | 载入步骤1完成 | 从Mem[RS[r].A]读 |
| 写结果<br>FP操作或载入 | r处执行完成且CDB可用 | ∀(if (RegisterStat[x].Qi=r) {Regs[x] ←result;RegisterStat[x].Qi←0});∀ (if (RS[x].Qj=r) {RS[x].Vj←result;RS[x].Qj←0});∀ (if (RS[x].Qk=r){RS[x].Vk←result;RS[x].Qk←0});RS[r].Busy←no; |
| 存储 | r处执行完成且RS[r].Qk = 0 | Mem[RS[r].A]←RS[r].Vk;RS[r].Busy←no; |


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
  .w1 { flex: 0 0 49.2%; }
  .w2 { flex: 0 0 49.2%; }
  .w3 { flex: 0 0 49.2%; }
  .w4 { flex: 0 0 49.2%; }
  .w5 { flex: 0 0 100.0%; }
</style>

## 4.3.2 Tomasulo动态调度机制 -10 循环处理

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch4/img-020-348025b5486d.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-021-ff21b1942a6d.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<ul><li>如果能够准确预测分支，保留站也可以同时执行多条指令。循环展开不需要修改代码也能实现，是由硬件使用保留站动态展开的，这些保留站可以充当额外的寄存器，实现重命名。</li><li>第10个拍已经发射了该循环两个连续迭代中的所有指令，但一个浮点Load指令恰好完成，但还没有发送到CBD上。表4.9显示了此刻的保留站、寄存器状态表和载入缓冲区与存储缓冲区（整数ALU运算被忽略，假定预测选中该分支）。一旦系统达到这一状态，如果乘法运算可以在4个时钟周期内完成，流水线中可以保持该循环的两个副本。达到稳定状态之后，仍需要处理迭代操作，一次循环延迟为6个时钟周期。这需要有更多的保留站来保存正在运行的指令。在后面将会看到，在采用多指令发射对Tomasulo方法进行扩展时，它可以保持每个时钟周期处理一条以上指令的速度</li></ul>
</div>
<div class="cell w4">
<img src="images/ca-ch4/img-022-79ff13de13b0.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w5">
<img src="images/ca-ch4/img-023-00d2a1139012.png" alt="">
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
  .w1 { flex: 0 0 100.0%; }
  .w2 { flex: 1 1 0; }
</style>

## 4.3.2 Tomasulo动态调度机制 -11 循环处理时空图

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch4/img-020-348025b5486d.png" alt="">
<ul><li>如果能够准确预测分支，保留站也可以同时执行多条指令。循环展开不需要修改代码也能实现，是由硬件使用保留站动态展开的，这些保留站可以充当额外的寄存器，实现重命名。</li><li>第10个拍已经发射了该循环两个连续迭代中的所有指令，但一个浮点Load指令恰好完成，但还没有发送到CBD上。表4.9显示了此刻的保留站、寄存器状态表和载入缓冲区与存储缓冲区（整数ALU运算被忽略，假定预测选中该分支）。一旦系统达到这一状态，如果乘法运算可以在4个时钟周期内完成，流水线中可以保持该循环的两个副本。达到稳定状态之后，仍需要处理迭代操作，一次循环延迟为6个时钟周期。这需要有更多的保留站来保存正在运行的指令。在后面将会看到，在采用多指令发射对Tomasulo方法进行扩展时，它可以保持每个时钟周期处理一条以上指令的速度</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w2">
<table class="wide"><thead><tr><th>指令编号</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th><th>13</th><th>14</th><th>15</th><th>16</th><th>17</th></tr></thead><tbody><tr><td>fld f0,0(x1)</td><td>I</td><td>S</td><td>E</td><td>E</td><td>E</td><td>E</td><td>E</td><td>E</td><td>E</td><td>C</td><td>W</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>fmul.d f4,f0,f2</td><td></td><td>I</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>S</td><td>E</td><td>E</td><td>E</td><td>C</td><td>W</td><td></td></tr><tr><td>fsd f4,0(x1)</td><td></td><td></td><td>I</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>S</td><td>C</td></tr><tr><td>addi x1,x1,8</td><td></td><td></td><td></td><td>I</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>bne x1,x2,Loop</td><td></td><td></td><td></td><td></td><td>I</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>fld f0,0(x1)</td><td></td><td></td><td></td><td></td><td></td><td>I</td><td>S</td><td>E</td><td>E</td><td>E</td><td>C</td><td>W</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>fmul.d f4,f0,f2</td><td></td><td></td><td></td><td></td><td></td><td></td><td>I</td><td>s</td><td>s</td><td>s</td><td>S</td><td>E</td><td>E</td><td>E</td><td>C</td><td>W</td><td></td></tr><tr><td>fsd f4,0(x1)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>I</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>s</td><td>S</td><td>C</td></tr><tr><td>addi x1,x1,8</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>I</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>bne x1,x2,Loop</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>I</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></tbody></table>
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.3.2 Tomasulo动态调度机制 -12限制和应用

- Load指令和Store指令访问的是不同地址，就可以放心地乱序执行
- 如果Load指令和Store指令访问相同地址，则会在内存地址上产生数据相关：
  - □根据程序顺序，Load指令位于Store指令之前，交换它们会导致WAR冲突
  - □根据程序顺序，Store指令位于Load指令之前，交换它们会导致RAW冲突
  - 处理器可以检査：根据程序顺序排在该Load指令之前的任何未完成Store指令是否与该Load指令共享相同数据存储器地址。对于Store指令也是如此，如果按照程序顺序排在它前面的Load指令或Store指令与它访问的存储器地址相同，那它必须等到所有这些指令都执行完毕之后才能开始执行
- 如果能够准确预测分支，Tomasulo可以提供非常高的性能。其缺点是复杂性，它需要大量硬件
- 多发射处理器中普遍采用
  - (1)尽管Tomasulo算法是在Cache出现之前设计的，但Cache出现以及其固有的不可预测的延迟，从而更需要动态调度。乱序执行可以让处理器在等待解决缓存缺失的同时继续执行指令，从而消除了全部或部分缓存缺失代价。
  - (2)随着处理器的发射功能变得越来越强大，设计人员越来越关注难以调度的代码（比如，大多数非数值代码）的性能，所以诸如寄存器重命名、动态调度和推测等技术变得越来越重要。
  - (3)无需编译器针对特定流水线结构来编译代码，Tomasulo算法就能实现高性能


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.4 高级动态分支预测 -4.4.1 相关分支预测

- 动态指令调度加速指令执行速度，导致分支预测错误代价更大
- 分支预测器
  - 局部分支预测器-每个分支自己过去的行为
  - 全局分支预测器-分支之间的关联
    - 利用其他分支行为来进行预测的分支预测器称为相关预测器或全局预测器

| if (aa==2)aa=0;<br>if (bb==2)bb=0;<br>if (aa!=bb) { |
|:---:|

|  | add | x3,x1,#-2 |  |  |
|:---:|:---:|:---:|:---:|:---:|
|  | bnez | x3,L1 | ;branchb1 | (aa!=2) |
|  | add | x1,x0,x0 | ;aa=0 |  |
| L1: | add | x3,x2,#-2 |  |  |
|  | bnez | x3,L2 | ;branchb2 | (bb!=2) |
|  | add | x2,x0,x0 | ;bb=0 |  |
| L2: | sub | x3,x1,x2 | ;x3=aa-bb |  |
|  | beqz | x3,L3 | ;branch b3 | (aa=bb) |

- 将这些分支标记为bl、b2和b3。注意到，分支b3的行为与分支bl和b2的行为有关。如果分支bl和b2条件均为真，且aa和bb均被赋值为0，所以b3分支成功


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.4.1 相关分支预测 -2 全局预测器

- （m,n）预测器利用最近m个分支的行为从2m个分支预测器中进行选择，其中每个预测器都是单个分支的n位局部预测器，其中m个分支的全局历史可以记录在m位移位寄存器中，其中每一位记录是否执行了该分支转移
- 将分支地址的低位与m位全局历史串联在一起，就可以对分支预测缓冲区进行寻址
- 一个64项的(2,2) 预测器，分支的低4位地址（字地址）和2个全局位（表示最近执行的两个分支的行为）构成一个6位索引，可用来对64个计数器进行寻址

![w:400](images/ca-ch4/img-025-a1cc704f8134.png)

- 一个(m,n)预测器需要的位数为：
- 没有全局历史的2位预测器就是(0,2)预测器

![w:400](images/ca-ch4/img-026-238b48375547.png)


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
  .w1 { flex: 0 0 47.5%; }
  .w2 { flex: 0 0 50.9%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 4.4.1 相关分支预测 -3 例子

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch4/img-027-46dc3a0e1c42.png" alt="">
</div>
<div class="cell w2">
<ul><li>对比了前面具有4K项的(0,2)预测器与具有1K项的(2,2)预测器的错误预测率。可以看出，这种相关预测器的性能不但优于具有相同状态位数的简单2位预测器，还经常会优于具有无限项数的2位预测器。结合本地分支信息和全局分支历史的预测器称为混合预测器，最著名的是gshare预测器。在gshare中，索引是通过异或分支地址和最近的条件分支结果</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch4/img-028-cd460650172c.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.4.2 竞赛预测器 ：局部预测器与全局预测器

- 单一预测器都有其限制，竞赛预测器采用了多个预测器，通常同时包含全局预测器和局部预测器，在它们基础之上采用额外的选择器裁判结果。竞赛预测器既可以以中等规模的预测位(8K-32K位）实现更好的预测准确度，还可以更有效地利用超大预测位
- 为每个分支设置一个2位饱和预测器，根据每种预测器（局部、全局，甚至包括两者的组合方式）在最近预测中的正确情况，在两个不同预测器中进行选择。在简单的2位预测器中，饱和计数器要在两次预测错误之后才会改变优选预测器。局部预测器包括一个两级预测器。上级是一个局部历史表，包括1024个10位项；每个10位项对应这一项最近10个分支输出。即，如果这个分支被选中10次或更多次，那么这个局部历史表中的相应项都是1。如果这个分支被交替选中和未选中，那么历史项中则包括交替O和1。这个10位历史信息最多可以预测10个分支。局部历史表的选定项用来对一个有IK项的表进行索引，这个表由3位饱和计数器组成，可以提供局部预测。这种组合共使29K位，可以提高分支预测的准确度

![w:400](images/ca-ch4/img-029-18702a12e994.png)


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
  .w1 { flex: 0 0 50.4%; }
  .w2 { flex: 0 0 48.0%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 4.4.2 竞赛预测器 ：局部预测器与全局预测器 -2 性能

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>Intel Core i7使用了一个两级预测器，它的第一级预测器较小，设计用来满足周期约束条件：每个时钟周期预测一个分支，还有一个较大的二级预测器作为备份。每个预测器都组合了3个不同预测器：（l）简单的两位预测器；（2）全局历史预测器；（3）循环退出预测器。对于一个被检测为循环分支的分支，循环退出预测器使用计数器来预测被选中分支的确切数目（也就是循环迭代的数目）。对于每个分支，通过跟踪每种预测的准确度从预测器中选择佳预测，就像一个竞赛预测器。除了这一多级主预测器之外，还有一个独立单元为间接分支预测目标地址，还使用了栈来预测返回地址</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-030-b6bd7af55ecb.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<ul><li>19个SPECCPU2006基准测试的数据。整数基准测试的平均值稍高于FP(4％对3%)。更重要的是，一些基准测试的错误率高很多</li></ul>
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

## 4.5 基于硬件的推测-4.5.1.基于硬件推测机制

- 通过预测分支的输出，然后在假定预测正确的前提下执行程序；也就是说，通过推测，持续提取、发射和执行指令，就好像分支预测总是正确的；当预测错误时，能够恢复到前一个正确状态重新执行。只要预测正确率高、恢复代价可控，就有很好的整体收益
  - （1）用动态分支预测选择要执行哪些指令
  - （2）利用推测，可以在解决控制相关问题之前执行指令，并且能够撤消错误推测序列的影响
  - （3）进行动态调度，以应对基本模块不同组合方式的调度
- 基于硬件的推测根据预测的数据值流来选择何时执行指令
  - 必须将指令结果旁路到其他需要的指令，这样显示寄存器从一条指令的实际完成操作中分离出来
  - 但是必须保证这条指令能够被撤消，直到确认这条指令执行的确定性
- 推测执行的关键思想是允许指令乱序执行，但强制顺序提交，在指令提交之前可以恢复CPU状态
- 重排序缓冲区（ROB）：在指令执行中引入提交阶段需要添加一组硬件缓冲区，用来保存已经完成执行但还没有提交的指令结果


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.5.1 基于硬件推测机制 -2 ROB

- 重排序缓冲区（ROB) 提供了很多内部隐式寄存器（相对于体系结构显式寄存器）
- ROB从指令完成到其提交完毕之前保存结果
- ROB是指令的操作数来源
- ROB中每条条目都包含五个字段：指令类型、目的地字段、值字段和就绪字段

![w:307](images/ca-ch4/img-031-e0bd5e97c3b6.png)

- ROB包含存储缓冲区。Store指令仍然分两步执行，但第二步是由指令提交来执行的
- 每条指令在提交之前都在ROB拥有一个位置，所以我们使用ROB条目编号而不是保留站编号来标记结果
- 保留站中跟踪每一条指令分配ROB


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.5.1 基于硬件推测机制 -3 指令执行

- 指令执行时执行以下4个步骤：
  - (1)发射：从指令队列获得一条指令。如果存在空保留站而且ROB中有空条目，则发射该指令；如果寄存器或ROB中已经含有这些操作数，则将其发送到保留站。更新控制项，指明这些缓冲区正在使用中。为该结果分配的ROB条目编号也被发送到保留站，以便在将结果放在CDB上时，可以使用这个编号来标记结果。如果所有保留站都被占满或者ROB被占满，则指令发射过程停顿，直到这两者都可用为止。
  - (2)执行：如果还有一个或多个操作数不可用，则在等待计算寄存器的同时监视CDB。这一步骤检査RAW冲突。当保留站已取得这两个操作数时，执行该运算。指令在这一阶段可能占用多个时钟周期，载入操作在这一阶段仍然需要两个步骤。此时执行Store指令只是为了计算有效地址，所以在这一阶段只要求基址寄存器可用。
  - (3)写结果：当结果可用时，将它写在CDB上（还有在发射指令时发送的ROB标签），并从CDB写到ROB并写到任何等待这一结果的保留站，将保留站标记为可用。对于Store指令需要执行一些特殊操作。如果要存储的值已经准备就绪，则将它写到ROB条目的Value字段。如果要存储的值仍不可用，CDB必须进行监视，直到该数值被广播时，再更新该Store指令ROB条目的Value字段。为简单起见，我们假定这一过程在存储操作的写结果阶段进行。
  - (4)提交：这是完成指令的最后一个阶段，在此之后将仅留下它的结果。根据要提交的指令是预测错误的分支、Store指令，或是任意其他指令（正常提交），在提交时共有3种不同的操作序列。当一个指令到达ROB的头部而且其结果出现在缓冲区中，则进行正常提交；此时，处理器用结果更新显示寄存器，并从ROB清除该指令。提交Store指令与正常提交类似，但更新的是存储器而不是结果寄存器。当预测错误的分支到达ROB的头部时，它指出推测是错误的。ROB被刷新，执行过程从该分支的后续正常指令处重新开始。如果对该分支的预测正确，则该分支完成提交。
- 指令一旦提交完毕，它在ROB的相应项将被回收，寄存器或存储器目的地被更新，不再需要ROB项。如果ROB填满，那么只需要停止发射指令，直到有空闲条目为止。下面展示这一机制如何工作的。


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
  .w1 { flex: 0 0 100.0%; }
  .w2 { flex: 0 0 32.3%; }
  .w3 { flex: 0 0 32.3%; }
  .w4 { flex: 0 0 32.3%; }
  .w5 { flex: 0 0 100.0%; }
</style>

## 4.5.1 基于硬件推测机制 -4 例子1

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>用3个表给出了结果。注意，尽管fsub.d指令已经完成执行，但它不会在fmul.d提交之前提交。保留站和寄存器状态字段中的基本信息与Tomasulo算法中相同。区别在于，Qj和Qk字段以及寄存器状态字段中的保留站编号被ROB条目编号代替，我们已经将Dest字段加到保留站中。Dest字段指定一个ROB条目，也就是这个保留站条目所生成结果的目的地</li><li>fmul.d位于ROB的头部，此处两个fld指令只是为了便于理解。尽管fsub.d和fadd.d指令的结果已出，可用作其他指令的数据源，但它们在fmul.d指令提交之前不会提交。fdiv.d正在执行过程中，但由于它的延迟要比fmul.d长，所有不会独自完成。“值”列表示所保存的值；#X格式表示ROB条目X的值字段。重排序缓冲区1和2实际上已经完成，但为了提供更多信息，也一并列在表中。我们没有给出载入/存储队列的条目，这些条目是按顺序保存的。</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w2">
<img src="images/ca-ch4/img-034-397433556f61.png" alt="">
</div>
<div class="cell w3">
<img src="images/ca-ch4/img-032-a08ca5f4bf43.png" alt="">
</div>
<div class="cell w4">
<img src="images/ca-ch4/img-033-632debc2eb1d.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w5">
<img src="images/ca-ch4/img-035-803d994e2296.png" alt="">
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

## 4.5.1 基于硬件推测机制 -5 处理流程

| 指令状态 | 等待条件 |  | 操作或记录工作 |  |  |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 发射<br>所有指令 |  | 保留站（r）和ROB（b）都可用 |  | if (RegisterStat[rs].Busy)/*in-flight instr. writes rs*/{h RegisterStat[rs].Reorder;if (ROB[h].Ready)/* Instr completed already */{RS[r].Vj←ROB[h].Value; RS[r].Qj←0;}else {RS[r].Qj←h;} /* wait for instruction */} else {RS[r].Vj←Regs[rs]; RS[r].Qj←0;};RS[r].Busy←yes; RS[r].Dest←b;ROB[b].Instruction←opcode; ROB[b].Dest←rd;ROB[b].Ready←no; |  |
| 浮点运算与存储 |  |  |  | if (RegisterStat[rt].Busy) /*in-flight instr writes rt*/<br>{h←RegisterStat[rt].Reorder;<br>if (ROB[h].Ready)/* Instr completed already */<br>{RS[r].Vk←ROB[h].Value; RS[r].Qk←0;}<br>else {RS[r].Qk←h;} /* wait for instruction */<br>} else {RS[r].Vk←Regs[rt]; RS[r].Qk←0;}; |  |
| 浮点运算 |  |  |  | RegisterStat[rd].Reorder←b; RegisterStat[rd].Busy←yes;<br>ROB[b].Dest←rd; |  |
| 载入 |  |  |  | RS[r].A←imm; RegisterStat[rt].Reorder←b;<br>RegisterStat[rt].Busy←yes; ROB[b].Dest←rt; |  |
| 存储 |  |  |  | RS[r].A←imm; |  |
| 执行浮点指令 | (RS[r].Qj == 0) and(RS[r].Qk == 0) |  | 计算结果—操作数位于Vj和Vk中 |  |  |
| 载入步骤1 | (RS[r].Qj == 0) ，而且队列中没有更早的Store指令 |  | RS[r].A←RS[r].Vj + RS[r].A; |  |  |
| 载入步骤2 | 载入步骤1完成，ROB中所有先前Store指令都有不同地址 |  | 从Mem[RS[r].A]读出 |  |  |
| 存储 | （RS[r].Qj=0）其Store指令位于队列头部 |  | ROB[h].Address←RS[r].Vj + RS[r].A; |  |  |
| 写所有所Store指令的结果 | r中的指令执行完毕，且CDB可用 |  | b←RS[r].Dest; RS[r].Busy←no;8x(if (RS[x].Qj==b) {RS[x].Vj←result; RS[x].Qj←0});8x(if (RS[x].Qk==b) {RS[x].Vk←result; RS[x].Qk←0});ROB[b].Value←result; ROB[b].Ready←yes; |  |  |
| 存储 | r中的指令执行完毕，且(RS[r].Qk == 0) |  | ROB[h].Value←RS[r].Vk; |  |  |
| 提交 | 指令位于ROB头部（条目h）其ROB[h].ready ==yes |  | d←ROB[h].Dest; /* register dest, if exists */if (ROB[h].Instruction==Branch){if (branch is mispredicted){clear ROB[h], RegisterStat; fetch branch dest;};}else if (ROB[h].Instruction==Store){Mem[ROB[h].Destination] ROB[h].Value;}else /* put the result in the register destination */{Regs[d] ←ROB[h].Value;};ROB[h].Busy←no; /* free up ROB entry *//* free up dest register if no one else writing it */if (RegisterStat[d].Reorder==h) {RegisterStat[d].Busy←no;}; |  |  |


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
  .w1 { flex: 0 0 59.0%; }
  .w2 { flex: 0 0 39.5%; }
</style>

## 4.5.2. 推测实现 -1 显示寄存器重命名概念

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>通过寄存器重命名消除名相关（WAR和WAW），通过推测执行方法能够减轻分支相关带来的停顿</li><li>记分牌、Tomasulo和ROB(重排序缓冲区）提供了隐式重命名方式，体系结构显式寄存器被运行时分配到内部临时寄存器</li><li>明确使用更大的物理寄存器集，并与寄存器重命名方法结合在一起，称之为显式寄存器重命名方法</li><li style="margin-left:0.9em">使用统一物理寄存器文件中的临时物理寄存器（隐式寄存器）在运行时保存体系结构显式寄存器和临时值</li><li style="margin-left:0.9em">重命名映射是一种简单的数据结构，它提供当前与某个指定体系结构寄存器相对应的寄存器的物理寄存器编号</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-036-ed8234c6c686.png" alt="">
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

## 4.5.2. 推测实现 -2 显示寄存器重命名特定

- 与ROB方法相比，显式重命名方法的一个优点是简化了指令提交过程，它只需要两个简单操作：
  - 记录体系结构寄存器编号与物理寄存器编号之间的映射
  - 释放所有用于保存体系结构寄存器“旧”值的物理寄存器
- 寄存器重命名和重排序缓冲区都在高端处理器中使用，这些高端处理器现在能够同时运行40或50条指令（包括在缓存中等待的Load指令和Store指令)
- 显式寄存器重命名结合重排序表实现推测执行和错误恢复

![w:400](images/ca-ch4/img-037-c65ee87ee22d.png)

- 在每个分支预测时建立检查点，就是保持当前寄存器映射表和空间物理寄存器列表。但预测错误时，通过恢复上述两个表、回滚重排序缓存来恢复到上一个检查点状态


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.5.2. 推测实现 -3 推测代价

- 推测需要硬件资源、时间和能量，错误预测的恢复过程还会进一步降低性能
- 需要支持更高的指令执行速率
- 推测导致异常事件可能造成重大性能损失
  - 仅允许以推测模式处理低成本的异常事件（比如，第一级缓存缺失)
  - 推测对能耗效率取决于负载的任务强度和预测正确度
- 当预测正确性很高，基于重命名的推测机制导致指令运行速度加强
  - 处理器中load和store指令的到达速度也会相应增加
  - 存储器的读写带宽不足，导致结构冲突
    - 通过高速缓存、写缓存和读数据预测（借鉴分支预测方式）来解决
  - load和store指令对于存储器也存在数据相关
    - load和store指令频繁采用间接寻址，引入存储器地址别名分析机制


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
  .w1 { flex: 0 0 44.7%; }
  .w2 { flex: 0 0 53.7%; }
</style>

## 4.5.3 指令动态调度边界

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">动态调度存在收益上限</p>
<p class="cap">硬件模型</p>
<ul><li style="margin-left:0.9em">(1)无限寄存器重命名</li><li style="margin-left:0.9em">(2)完美分支预测</li><li style="margin-left:0.9em">(3)完美跳转预测</li><li style="margin-left:0.9em">⑷完美存储器地址别名分析</li><li style="margin-left:0.9em">(5)完美缓存</li><li>假设(2)与假设(3)消除了所有控制相关。而假设(1)和假设(4)消除了除真数据相关之外的所有数据相关。这4条假设结合在起来，就意味着：对于程序执行中的任何一条指令，在它所依赖的先前指令执行完毕之后，可以将该指令调度到紧随其后的时钟周期上</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-038-0f3fda432a7e.png" alt="">
<ul><li>每个时钟发射最多64个任意指令，设置不同的并行度和窗口大小，测量各种整数和浮点程序的实际IPC。与窗口大小相比重命名寄存器较少，但保证重命名寄存器的数量等于发射宽度，允许处理器利用整个窗口内的并行性，所有操作都有1个周期的延迟。可以看出，对于整型程序，飞行指令窗口达到256时，就达到的并行极限。而浮点操作，由于有更长的延迟，更大窗口有更多的收益，但256之后，收益越来越小。这证明了ILP是有极限的，本质上是指令间存在真数据相关（因果过程），不可能同时完成</li></ul>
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

## 4.6 多线程 -4.6.1 多线程技术

- 多线程技术支持多个线程（指令流）以重叠方式在一个或者多个处理器/核上执行
- 为每个线程创建独立的寄存器堆、独立PC等硬件单元
- 实现多线程的硬件方法主要有三种：
- 粗粒度多线程
  - 多线程停顿较长时才切换线程
- 细粒度多线程
  - 可以在每个时钟周期切换线程，多个线程的指令可以交错执行
- 同时多线程
  - 细粒度多线程的一种变体，其关键在于通过寄存器重命名和动态调度可以执行来自独立线程的多个指令，而不用考虑这些指令之间的相关性

![w:378](images/ca-ch4/img-039-af2ea6695f20.png)


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 4.6.2 同时多线程超标量处理器 -1 概念

- 同时多线程的提出主要考虑到，动态调度处理器已经拥有支持这一方案所需要的大量硬件，包括大量虚拟寄存器。通过为每个线程添加专用的重命名表、保持独立的PC、支持提交来自多个不同线程的指令，也可以在乱序处理器上实现多线程，从而充分的利用硬件单元的资源同时执行多个不同线程的指令

![w:400](images/ca-ch4/img-040-c416de8f56e0.png)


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
  .w1 { flex: 0 0 46.7%; }
  .w2 { flex: 0 0 51.7%; }
</style>

## 4.6.2 同时多线程超标量处理器 -2 性能收益

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch4/img-041-11d9cd3ab665.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-042-e08678af323f.png" alt="">
<ul><li>Java基准测试的平均加速比为1.28，PARSEC基准测试为1.31(使用非加权调和均值）。能耗效率平均值分别为0.99和1.07(调和均值)。注意到，能效高于1.0就意味着这一特性在缩短执行时间方面的收益高于增大平均功率方面的不足。两个Java基准测试的加速比很小，因此，对能耗效率的负面影响严重。</li></ul>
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
  .w1 { flex: 0 0 36.2%; }
  .w2 { flex: 0 0 62.2%; }
</style>

## 4.7 华为泰山处理器

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>华为泰山V110采用13~17级流水线，具有动态检测功能的双发射、静态调度的超标量，它允许处理器每个时钟发出两条指令。</li><li>右图显示了华为泰山流水线的基本结构，整体分为取指、译码、分派、发射、计算和写回阶段，只是每个阶段可以进一步分为多个流水级</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch4/img-043-b9dbb4ff114f.png" alt="">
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

## 本章附录

- 附录D进一步扩展了指令集并行相关的高级内容
- 附录D在 4.2 节的基础之上增加了基本流水线调度和循环展开（附录 D.2.1）、超长指令字和软件流水（附录 D.2.2）和编译器静态指令调度原则（附录 D.2.3）
- 在4.3节的基础之上增加了记分牌调度（附录 D.3.1）、高级动态分支预测（附录 D.4）、基于硬件的推测（附录 D.5）
- 在4.6节的基础之上增加了多线程技术（附录 D.6.1）


---

## 本章小结

本章知识结构回顾：

- 4.1 指令级并行概念
- 4.2 静态指令调度
- 4.3 动态指令调度
- 4.4 高级动态分支预测
- 4.5 基于硬件的推测
- 4.6 多线程
- 4.7 华为泰山处理器


---

<!-- _class: lead -->

## 习题
