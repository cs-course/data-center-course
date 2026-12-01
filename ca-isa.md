---
marp: true
theme: gaia
title: 计算机系统结构
math: katex
paginate: true
---

# 第2章 计算机指令集

<!-- _class: lead -->

**施展**
武汉光电国家研究中心 & 计算机学院
华中科技大学

---

## 学习目标

- 理解计算机指令集体系架构概念
- 掌握计算机指令集体系架构内容
- 理解指令集和编译器的相互作用
- 了解RISC-V 指令集、 ARMv8 指令集和龙芯指令集


---

## 主要内容

- 2.1 计算机指令集
- 2.2 编址和寻址方式
- 2.3 指令类型及格式
- 2.4 编译器
- 2.5 RISC-V指令集
- 2.6 龙芯指令集


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.1  计算机指令集

- 指令集体系架构（Instruction Set Architecture, ISA），简称指令集
  - 计算机硬件具有标准接口和操作规范
  - 软硬件的分界线
- 本章讨论内容
  - 计算机指令集
  - 编址和寻址方式、指令类型及格式
  - 与指令集相辅相成的编译器
  - 典型指令集，包括 RISC-V 指令集、 ARMv8 指令集和龙芯指令集


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.1.1计算机指令集概述

- 指令集提供了处理器硬件抽象
  - 定义了软硬件系统之间的逻辑接口
  - 决定了CPU微架构的具体功能
  - 在兼容指令集的前提下，软件和硬件系统能各自独立发展
- 复杂指令集 (CISC)体系结构与精简指令集体系架构 (RISC)
  - CISC通常提供数百条指令，为每种特定操作提供一条专用指令，这样降低了对编译器要求，但增加了硬件实现的复杂性
  - RISC指令集仅提供必要的基础指令，由编译器将复杂操作分解为多条基础指令的组合，所有数据处理源和目的都是寄存器，避免运算指令的直接内存操作，进一步采用硬件流水线提升指令执行效率
  - 现有CISC指令集CPU也能在硬件中采用微码 (Microcode)方式实现复杂指令的分解，在内部获得RISC指令集优势。而RISC指令集也适当增加一些专用指令
- 流行指令集
  - Intel 公司的 x86 指令集、 ARM 公司的 ARM 指令集， 开源的 RISC-V 指令集

![w:400](images/ca-ch2/img-000-731f4a52f66c.png)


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
  .w2 { flex: 0 0 46.8%; }
</style>

## 2.1.1计算机指令集概述-处理过程

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>高级C语言编写的程序通过编译过程生成二进制机器码</li><li>机器码映射到硬件表示，CPU内部通过硬件微架构（Microarchitecture）识别、执行指令（机器码）</li><li>微架构实现所有指令到内部计算单元、逻辑判定单元、存储单元和通讯单元等硬件功能模块之间的映射</li><li>每个基本硬件功能单元通过一套特定电路实现</li><li>在兼容指令集的前提下，软件和硬件系统能各自独立发展</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch2/img-001-84e2de1795c0.png" alt="">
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
  .w1 { flex: 0 0 50.7%; }
  .w2 { flex: 0 0 47.8%; }
</style>

## 2.1.1计算机指令集概述-处理器视图

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">CPU视图</p>
<ul><li style="margin-left:0.9em">体系结构寄存器（Architectural registers）</li><li style="margin-left:1.8em">显示寄存器（通用寄存器、状态寄存器和指令计数器等）</li><li style="margin-left:0.9em">内存地址空间</li><li>指令执行过程就是在当前CPU视图状态下，执行一条指令，变迁到下一个CPU视图状态的过程</li><li style="margin-left:0.9em">RISC类型CPU首先更新显示寄存器，之后修改相应的内存地址空间，因此显示寄存器集合就能够代表当前CPU状态</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch2/img-002-b9bd474a44f8.png" alt="">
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

## 2.1.2指令集体系架构

- 指令集体系结构定义了程序员可见的处理器视图
  - 包括全部指令集合、每条指令格式和功能、寄存器和内存视图
  - 指令集是有格式的，让CPU能够机械地正确识别和解析所有指令
  - 指令集格式必须标识所有的功能，这包括指令码、寻址模式、数据类型、指令类型和指令格式，还要为寄存器命名、定义条件码等
  - 指令集体系架构仍然是最为重要的计算机系统结构研究领域。通常从7个方面对于指令集体系结构进行定义和分类
    - 包括1）数据存取模式；2）内存编址模式；3）内存寻址；4）操作数类型及大小；5）操作数；6）控制指令；7）指令格式


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.1.3指令集数据存取模式

- 数据访问操作很大程度决定了ISA
- 内存操作数与每条典型ALU指令中总操作数的典型组合方式
- 最常见通用计算机数据存取模式的优势和劣势

| 内存地址的数目 | 最大操作数个数 | 计算机系统结构类型 | 示   例 |
|:---:|:---:|:---:|:---:|
| 0 | 3 | 寄存器-寄存器 | ARM, MIPS, PowerPC, SPARC, RISC-V |
| 1 | 2 | 寄存器-内存 | IBM 360/370, Intel 80x86, Motorola, 68000, TI TMS320C54x |
| 2 | 2 | 内存-内存 | VAX (有三个操作数格式) |
| 3 | 3 | 内存-内存 | VAX (有两个操作数格式) |

| 类型 | 优     势 | 劣     势 |
|:---:|:---:|:---:|
| 寄存器-寄存器 | 简单、固定长度指令编码。简单代码生产模型。指令执行花费时钟相似。 | 指令数目高于指令中采用内存引用的系统结构。指令多、指令密度低，增加了程序的代码数量。 |
| 寄存器-内存 | 无需独立的载入指令就可以访问数据。指令格式易于编码，可以得到很好的指令密度。 | 在二元运算中，源操作数会被清除，所有操作数是不等价的。在每条指令中对寄存器数目和内存地址进行编码可能会限制寄存器的个数。每条指令的时钟数会随着操作数的位置变化 |
| 内存-内存 | 最紧凑。不为临时值花费寄存器。 | 指令规模变化很大，特别是对于三操作数指令。此外，每条指令的工作延迟也有很大变化。内存访问会造成内存瓶颈。 |


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.2  编址和寻址方式

- 指令集首先需要建立全局存储空间
  - CPU按照地址存取寄存器、内存中的数据，使得访存指令能够根据指令类型和访问地址正确存取数据。因此内存编址方式是指令集最基础内容
- 指令集内存空间通常是字节编址和寻址
- 主流CPU中，字节内的位（bit）次序是一致的，避免位转换
- CPU访问内存的单位是字（word）
  - 64位CPU的基本存取单元是64个bit（双字）
  - 需要提供对字节（8位）、半字（16位）和字（32位）的访问方式。一些指令集扩展提供512位的访问


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.2.1内存编址-数据对象内部字节次序

- 多字节数据对象访问，必须约定存取数据对象内部的字节次序
  - 数据对象中的字节排位方式有大端模式和小端模式
  - x86和ARM架构都采用小端模式
    - CPU的D0线是最低位，而D7线是最高位
    - 以太网的物理层是大端的字节序

![w:386](images/ca-ch2/img-003-df91715eb50a.png)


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

## 2.2.1内存编址-CPU字对齐模式

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>在许多计算机中，对多字节数据对象进行寻址时都必须和CPU字是对齐的</li></ul>
<p class="eq" style="margin-left:0.9em">s字节的数据对象，字节地址为A， 如果A mod s=0，则对该对象的寻址是对齐的</p>
<ul><li style="margin-left:0.9em">一般CPU和内存硬件连线是固定而且对齐的</li><li>具体的对齐策略由体系结构、操作系统、编译器和语言规范定义</li><li style="margin-left:0.9em">32/64位机器上的Visual C/C++将双精度数据类型对齐到8个字节</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w2">
<table class="wide"><thead><tr><th>字节地址的低3位取值</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th></tr></thead><tbody><tr><td>对象宽度</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr><tr><td>1字节（字节）</td><td>对齐</td><td>对齐</td><td>对齐</td><td>对齐</td><td>对齐</td><td>对齐</td><td>对齐</td><td>对齐</td></tr><tr><td>2字节（半字）</td><td>对齐</td><td></td><td>对齐</td><td></td><td>对齐</td><td></td><td>对齐</td><td></td></tr><tr><td>2字节（半字）</td><td></td><td>未对齐</td><td></td><td>未对齐</td><td></td><td>未对齐</td><td></td><td>未对齐</td></tr><tr><td>4字节（字）</td><td>对齐</td><td></td><td></td><td></td><td>对齐</td><td></td><td></td><td></td></tr><tr><td>4字节（字）</td><td></td><td>未对齐</td><td></td><td></td><td></td><td>未对齐</td><td></td><td></td></tr><tr><td>4字节（字）</td><td></td><td></td><td>未对齐</td><td></td><td></td><td></td><td>未对齐</td><td></td></tr><tr><td>4字节（字）</td><td></td><td></td><td></td><td>未对齐</td><td></td><td></td><td></td><td>未对齐</td></tr><tr><td>8字节（双字）</td><td>对齐</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>8字节（双字）</td><td></td><td>未对齐</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>8字节（双字）</td><td></td><td></td><td>未对齐</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>8字节（双字）</td><td></td><td></td><td></td><td>未对齐</td><td></td><td></td><td></td><td></td></tr><tr><td>8字节（双字）</td><td></td><td></td><td></td><td></td><td>未对齐</td><td></td><td></td><td></td></tr><tr><td>8字节（双字）</td><td></td><td></td><td></td><td></td><td></td><td>未对齐</td><td></td><td></td></tr><tr><td>8字节（双字）</td><td></td><td></td><td></td><td></td><td></td><td></td><td>未对齐</td><td></td></tr><tr><td>8字节（双字）</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>未对齐</td></tr></tbody></table>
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
  .w1 { flex: 0 0 36.8%; }
  .w2 { flex: 0 0 61.7%; }
</style>

## 2.2.2寻址模式

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>指令集确定指令在地址空间进行精确寻址，从而得到要访问数据对象的内存地址、寄存器地址</li><li style="margin-left:0.9em">在访存地址时，由寻址方式指定的实际内存地址称为有效地址</li><li style="margin-left:0.9em">需要解决常数处理</li><li style="margin-left:0.9em">增加寻址模式能够大幅减少指令数量，但也会增加计算机实现的复杂度</li></ul>
</div>
<div class="cell w2">
<ul><li>常用的寻址方式及其示例、含义及用法</li></ul>
<img src="images/ca-ch2/img-004-fdd8eb142a8b.png" alt="">
</div>
</div>
</div>


---

## 2.2.2寻址模式-确定方式

- 常用内存寻址方式（包括立即数寻址）使用频率
- 位移值的分布统计
- 立即数大小分布。x轴给出表示立即值取值大小所需要的位数。0表示立即数字段值为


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
  .w2 { flex: 0 0 49.8%; }
</style>

## 2.2.3数据类型

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>指令集定义指令操作的数据类型（数据对象）</li><li style="margin-left:0.9em">最常用在指令操作码中的标识来定义操作数的类型，能被硬件识别的标签对数据类型进行标记</li><li style="margin-left:0.9em">操作数类型（整数、单精度浮点、字符等）的有效地址决定了其大小。常见操作数类型包括字符（8位）、半字（ 16位）、字(32位）、单精度浮点（单字）和双精度浮点（双字）</li><li style="margin-left:0.9em">整数几乎都是用二进制补码数字表示；浮点数通常都使用IEEE 754浮点标准</li><li>近年指令集支持向量或矩阵数据类型</li></ul>
</div>
<div class="cell w2">
<ul><li>基准测试程序中访问数据类型的大小分布</li></ul>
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

## 2.3.1 指令类型及格式

- 指令集功能类型和格式
  - 遵循加快经常性事件设计原则，通常简单、基础操作为最频繁执行的指令
  - 指令功能完备性，必要功能指令都需要支持
- 大多数指令集支持的操作类型

| 操作符类型 | 示例 |
|:---:|:---:|
| 算数与逻辑 | 整数算术与逻辑运算：加、 减、 与、或、乘、 除 |
| 数据传送 | Load-Store（在采用内存寻址的计算机上为move指令） |
| 控制 | 分支、跳转、 过程调用与返回、陷入 |
| 系统 | 操作系统调用、 虚拟内存管理指令 |
| 浮点 | 浮点运算：加、 乘、 除、比较 |
| 十进制 | 十进制加、 十进制乘、 二进制到字符的转换 |
| 字符串 | 字符串移动、字符串比较、 字符串搜索 |
| 图形 | 像素与点操作、 压缩／解压缩操作 |


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.3.1 指令类型-80x86实例

- 80x86 中执行最多的前10类指令
  - 来自于5个SPECint92程序的均值，占流行整数程序的96%
  - 主体都是简单指令
- 新应用场景增加新指令
  - 一些特殊强化指令、向量指令
  - 一组同步指令和内存访问一致性指令

| 排位 | 80x86指令 | 整数均值（占所执行指总数的百分比） |
|:---:|:---:|:---:|
| 1 | Load载入 | 22% |
| 2 | 条件分支 | 20% |
| 3 | 比较 | 16% |
| 4 | Store存储 | 12% |
| 5 | 加 | 8% |
| 6 | 与 | 6% |
| 7 | 减 | 5% |
| 8 | 寄存器之间值的移动 | 4% |
| 9 | 调用 | 1% |
| 10 | 返回 | 1% |
| 总计 |  | 96% |

- 80x86 中执行最多的前10类指令


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.3.2 控制流指令-类型及参数选择

- 控制流指令实现程序分支与跳转，分为4种不同类型：
  - 1)  条件分支
  - 2）跳转
  - 3）过程调用
  - 4）过程返回
- 确定分支指令频率

![w:812](images/ca-ch2/img-005-e7f93c9e4611.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.3.2 控制流指令-寻址方式

- 控制流指令需要明确目标地址
  - 分支指令包含地址或者地址计算模式
  - 使用程序计数器（PC）加上偏移量方式寻址，称为PC相对分支指令
- 高级语言表达分支语义
  - case或switch语句：大多数编程语言中都会运行时选择一个候选项
  - 虚拟函数或虚拟方法：C++或Java等面向对象式语言允许根据参数类型调用不同例程
  - 高阶函数或函数指针：C或C++等语言允许以参数方式传递一些函数，提供面向对象编程
  - 动态共享库：允许运行时加载和链接库函数，而不是在运行程序之前进行静态加载和链接
- 通常采用寄存器间接跳转，统计分支偏移量分布确定其距离

![w:400](images/ca-ch2/img-006-a16a7b0452ac.png)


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
  .w1 { flex: 0 0 54.4%; }
  .w2 { flex: 0 0 44.1%; }
  .w3 { flex: 0 0 51.9%; }
  .w4 { flex: 0 0 46.6%; }
</style>

## 2.3.2 控制流指令-条件分支选项

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">条件分支的判定方式</p>
</div>
<div class="cell w2">
<ul><li>条件分支中不同比较类型的使用频率</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch2/img-008-31cd4f686511.png" alt="">
</div>
<div class="cell w4">
<img src="images/ca-ch2/img-007-0a2e3ef28cad.png" alt="">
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

## 2.3.2 控制流指令-过程调用选项

- 过程调用和返回包括控制转移和上下文保存过程
- 返回地址需要保存在特殊链接寄存器，或者保存通用寄存器中
  - 两种基本约定方式：保存在调用位置或者被调用过程内部。调用者保存是指发出调用的过程必须保存它希望在调用之后进行访问的寄存器，因此，被调用的过程不需要为寄存器操心。被调用者保存与之相反：被调用过程必须保存它希望使用的寄存器，而调用者不受限制
  - 多数实际系统都采用这两种机制的组合方式。这一约定在应用程序二进制接口（ABI)中指定，它确定了一些基本规则，指出哪些寄存器应当由调用者保存或被调用者保存


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.3.3 指令格式-指令编码考量

- 指令格式能让硬件电路快速识别操作和操作数
- 指令格式规格化特定字段，并且编码描述操作、寻址方式等
  - 较早的计算机有1-5个操作数，每个操作数有10种寻址方式，这样导致较大组合空间
  - Load-Store计算机可以将寻址方式嵌入到操作码中统一编码
- 指令进行编码时，确定寄存器字段和寻址方式字段
  - 寄存器数目和寻址方式的数目都对指令大小有显著影响
  - 1）寄存器和寻址方式的数量；
  - 2）寄存器字段和寻址方式字段大小对平均指令长度的影响；
  - 3）编码后的指令长度易于以流水线实施方式处理。指令长度最好为字节的倍数。许多指令集已经选择使用固定长度的指令格式加快硬件译码，但这也会增加代码大小
  - 通用寄存器数目是由 ISA 决定的，寄存器字段单独编码，但平衡寄存器数量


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
  .w3 { flex: 0 0 100.0%; }
</style>

## 2.3.3 指令格式-指令编码类型

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>通用寄存器数目是由 ISA 决定的，寄存器字段单独编码，但平衡寄存器数量</li></ul>
<p class="cap">常见指令编码方式</p>
<ul><li style="margin-left:0.9em">变长编码</li><li style="margin-left:0.9em">定长编码</li><li style="margin-left:0.9em">混合编码方法</li><li style="margin-left:1.8em">采用固定16位格式的RISC指令集</li><li style="margin-left:1.8em">新混合RISC指令集，同时拥有16位和32位指令。这些较短的指令支持较少的运算、较小的地址与立即数字段、较少的寄存器和两地址格式</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch2/img-009-964543590e35.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<ul><li>指令编码的三种基本变体：变长编码、定长编码、混合编码</li></ul>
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
  .w1 { flex: 0 0 55.3%; }
  .w2 { flex: 0 0 43.1%; }
</style>

## 2.4 编译器-编译器架构

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>编译器技术对于设计、实现指令集是至关重要的</li><li style="margin-left:0.9em">编译器把高层语言程序传化为可以在CPU上运行的二进制指令流</li><li style="margin-left:0.9em">几乎所有的台式机和服务器应用程序都是用高级语言编写的。这意味着，绝大多数程序指令都是编译器生成的，所以指令集体系结构最主要的“用户”就是编译器</li></ul>
<p class="cap">编译器整体结构和编译过程</p>
<ul><li style="margin-left:0.9em">每种编程语言都有一个和语言相关的前端，也称之为分析（analysis），把源程序分级成为多个组成要素及其之间的语法结构，通过要经过词法分析、语法分析、语义分析和中间代码生成器，得到中间表示和符号表。之后节点整体成为综合（synthesis），进一步分为于机器无关的高级优化阶段、代码生成阶段、目标机器相关代码的优全局优化阶段。编译器通常需要通过2-4遍扫描优化程序，程度更高的优化会需要更多遍的扫描</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch2/img-010-033e61facff3.png" alt="">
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

## 2.4.1 编译器架构-编译器目标及优化分类

- 编译器的首要目标是确保正确性，其次是确保编译后的代码执行速度
  - 编译器多次扫描将抽象的高级语义表示逐渐转换为更具体、更确定的低层表示，最后达到指令级别。在这个过程中可以控制每层转换的复杂度，从而更容易编写正确的编译器编译器整体结构和编译过程
- 编译器设计与实现是一个很复杂的工程，执行优化的程度受限于编译复杂度
- 编译步骤次序和指令集体系结构是相互影响
- 现代编译器执行的优化方面分类：
  - 高层优化，一般对高级语言源代码执行，并将输出结果传送给后续的优化扫描
  - 局域优化，仅对无分支代码段（编译器设计者称为基本块）内的代码进行优化
  - 全局优化，将本地优化扩展到分支范围之外，并引入一组专为优化循环的转换
  - 寄存器分配，将寄存器与操作数关联在一起
  - 与CPU相关的优化，尝试充分利用目标体系结构的特性进行专门优化


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.4.1 编译器架构-寄存器分配

- 编译器基本操作之一是寄存器分配
  - 寄存器是最快的数据存储单元，其分配效果对于CPU执行过程至关重要
- 寄存器使用分为两个过程：寄存器分配和寄存器指派
  - 寄存器分配指在每个时间点，选择一组将被放到寄存器中的变量
  - 寄存器指派为每个变量分配一个寄存器
- 寄存器分配算法称为图（Graph）着色技术
  - 基本思想是构造一幅变量关系图（例如数据相关），从而进行寄存器合理分配，就是使用有限种颜色（不同寄存器）使相关图中两个相邻节点的颜色都不相同（不会冲突）
  - 重点是将活跃变量全部分配到不同寄存器中
  - 图着色最好使用至少16个通用寄存器，对于整数变量进行全局分配


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.4.2 编译优化-典型优化

- 编译质量：代码大小和运行速度
  - 给定程序可以实现为多种指令序列，不同实现具有不同的运行效果
  - 编译器与高级语言之间的关系显著影响生产机器代码的质量
- 针对高级语言用来保存数据的三个独立结构进行分析。
  - 栈：用于本地变量分配
  - 全局数据区：声明为静态分配对象的使用，比如全局变量和常量
  - 堆：用于不符合栈规则的动态对象分配

![w:560](images/ca-ch2/img-011-f71897af1ad9.png)


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.4.2 编译优化-典型优化类型

- 这组示例来源于一组 12 个小型 Fortran 和 Pascal 程序中的优化使用频率
- 在测量过程中，编译器共完成了 11 个局域优化与全局优化
- 给出了这些优化中的 6 种的百分比，剩下 5 种的静态优化所占比例之和为 18%

![w:461](images/ca-ch2/img-012-e9ed6c3710a3.png)

- 主要优化类型及每种类型的示例


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.4.2 编译优化-指令集特性

- 指令集特性可以帮助更好地编写编译器：
  - 指令功能格式的正则性
  - 提供基础原语
  - 平衡多因素
  - 尽量在编译时确定和使用常量
- 设计考量
  - 寄存器数量：新指令集体系结构中至少拥有16个通用寄存器（另外用于浮点数的寄存器不计在内），以简化使用图着色的寄存器分配
  - 正交性：意味着所支持的全部寻址方式都适用于所有传送数据的指令。
  - 简单性：提供原语而非解决方案、简化候选项之间的权衡、不要在运行时绑定常量
  - 在指令集设计中，少就是多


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
  .w2 { flex: 0 0 51.6%; }
</style>

## 2.4.3 多媒体指令

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>科学计算和多媒体应用都需要处理向量，而向量具有内部数据（元素）并行性</li></ul>
<p class="cap">向量计算机的一个主要优势</p>
<ul><li style="margin-left:0.9em">一次载入多个元素，然后将执行与数据传输重叠起来，从而隐藏内存访问的延迟</li><li>SIMD指令通常是向量指令集体系结构的简化版，通常处理较短的向量，具有特定的编译方式</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch2/img-013-dda9c5fd1f75.png" alt="">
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

## 2.4.4 扩展指令集

- 各种应用涌现，需要扩展出特殊指令以更好支持特定应用场景
- 同步和一致性指令
  - 协调多线程并发工作需要引入原子和一致性操作，这也是指令集普遍支持的。原子表示某一处理器内存读写之间的过程不会被打断，内存值也不会被其它处理器修改
- 虚拟化指令集
  - 在主机操作系统中进一步分层，底层是虚拟机控制器（Virtual Machine Monitor,VMM)，上层支持运行多个虚拟机。这也是计算机系统分层原则的体现。但是现有操作系统和应用是运行在不同CPU级别的，一些特权指令和敏感指令不能在应用层执行，为了解决这个问题，在软件层面可以使用解释执行、动态二进制翻译、扫描和翻译和半虚拟化技术，但是这增加额外的处理流程和延迟
- 安全扩展指令集
  - 当前CPU提供基于硬件的内存加密，将内存中的特定应用代码和数据隔离开来，以免受到拥有更高权限的进程的影响，例如旁路攻击


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.5 RISC-V指令集

- 加州大学伯克利分校在2010年发布的第五代RISC通用指令集架构，融合了ARM、MIPS等RISC指令系统的优势，重新设计了的一套开源指令系统
- 采用大量通用寄存器、易于流水线化和一组精简指令，包括32位和64位指令集
- 核心指令集RV32I以及4个标准扩展集：RV32M（乘除法）、RV32F（单精度浮点）、RV32D（双精度浮点）、RV32A（原子操作），核心指令集RV32I只包括47条指令，其指令格式规整，易于硬件实现，可用于嵌入式应用
  - 提供模块化可选扩展，包括乘法（RV32M），单精度浮点（RV32F）和双精度浮点（RV32D）
  - 寻址模式：偏移量（12-16 位大小）、立即数（8-16 位大小）和间接寄存器
  - 数据大小和类型：8 位、16 位、32 位和 64 位整数和 64 位 IEEE 754 浮点数
  - 支持简单操作指令包括：加载、存储、加、减、移动 寄存器-寄存器和移位
  - 支持条件指令包括比较相等、比较不相等、比较小于、分支（带有 PC 相对地址至少 8 位长）、跳转、调用和返回
  - 使用固定指令编码模式，也支持可变指令编码。提供的 ISA 压缩指令集扩展从而减少代码大小
  - 提供至少 16 个，最好是 32 个通用寄存器，确保所有寻址模式适用于所有数据传输指令


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.5 RISC-V指令集

- RV32I指令系统，该指令系统包括47条整型指令，可支持操作系统的运行
- RV32I为定长指令集，但操作码字段预留了扩展空间，可以扩展为变长指令，但指令字长必须是双字节对齐，RISC-V包括6种指令格式

![w:850](images/ca-ch2/img-014-6461528d7a22.jpg)


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 2.6龙芯指令集

- 国产自主可控的龙芯系列通用处理器
  - LoongArch仍采用RISC指令集原则，32位定长指令、32个通用寄存器、32个浮点/向量寄存器，具体包括基础指令337条、虚拟机扩展10条、二进制翻译扩展176条、128位向量扩展1024条、256位向量扩展1018条，共计2565条原生指令。相对于MIPS，LoongArch单条指令支持的立即数从MIPS的最大16位扩展到最大24位，分支跳转偏移也从64K扩展到1M字节。此外，MIPS只有3种指令格式，LoongArch重新设计了指令格式，类型扩大到了9种，包含3种无立即数格式和6种有立即数格式

![w:400](images/ca-ch2/img-015-3af251de6df1.png)


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 本章附录

- 附录内容说明
  - 附录 B 进一步介绍了指令集相关的扩展知识， 并按照本章的相关主题进行了分类
  - 在 2.2 节基础之上增加了寻址方式-实例（附录 B.1.1）、数据类型-实例（附录 B.1.2）
  - 在 2.3 节基础之上增加了控制流指令-实例（附录 B.2.1）和指令格式（附录 B.2.2
  - 在 2.4 节基础之上增加了编译优化-实例（附录 B.3.1）和多媒体指令-例子（附录 B.3.2）
  - 介绍了 ARM 指令集（附录 B.4）。


---

## 本章小结

本章知识结构回顾：

- 2.1 计算机指令集
- 2.2 编址和寻址方式
- 2.3 指令类型及格式
- 2.4 编译器
- 2.5 RISC-V指令集
- 2.6 龙芯指令集


---

<!-- _class: lead -->

## 习    题
