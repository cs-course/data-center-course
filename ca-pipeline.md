---
marp: true
theme: gaia
title: 计算机系统结构
math: katex
paginate: true
---

# 第3章 指令流水线

<!-- _class: lead -->

**施展**
武汉光电国家研究中心 & 计算机学院
华中科技大学

---

## 学习目标

- 理解通过微架构实现指令集
- 掌握指令流水线原理及性能分析
- 掌握和分析指令流水线冲突
- 掌握数据冲突原因及解决思路
- 掌握分支冲突原因及解决思路
- 掌握流水线具体实现方法


---

## 主要内容

- 3.1 指令集实现
- 3.2 指令流水线
- 3.3 流水线冲突
- 3.4 流水线实现
- 3.5 浮点流水线


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.1 指令集实现

- 指令集ISA 是软硬件的分界线，指令集的硬件实现称为微架构
  - 解析指令格式，并执行相应功能
  - 具体过程对于程序员和软件来说是透明的
- 微架构
  - 指令执行流水线、超标量处理（多指令发射）、缓存机制、内存存取调度策略、猜测执行、时钟门、预取机制、电压/频率调节、纠错等功能
- 保证软件的兼容性，指令集保持不变，但是微架构会不断优化
  - 早期的处理器设计者主要考虑电路的正确性，当前的处理器设计者主要考虑处理器架构的执行性能、扩展功能、控制能耗和效率提升等方面。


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

## 3.1.1 基本逻辑电路

- 微结构硬件由逻辑电路部件构成
  - 一个逻辑电路实现输入线和输出线的功能映射
  - 通过真值表描述输入和输出之间的逻辑关系
  - 进一步分解为基本门电路的组合
- 传播延迟（propagation delay）
  - 输入信号的改变导致输出信号的改变，改变过程需要时间
- 逻辑电路包括
  - 组合电路：输出严格依赖于输入的组合
    - 基本门电路（例如与、或、非、异或等）、多路选择器、
    - 解码器、可编程逻辑阵列等
  - 时序电路：输出依赖于前期的数据输出和当前的数据输入
    - 锁存器（Latch）和D触发器(Flip-Flop)

![w:400](images/ca-ch3/img-000-2edac065271b.png)

- 逻辑电路模型

![w:360](images/ca-ch3/img-001-09c7ebf5b425.png)

- 时序电路


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.1.1 基本逻辑电路

- 组合逻辑和时序路径电路可以构造出更复杂的逻辑电路部件
- 数据存储部件
  - (A)是一个32位的指令计数器
  - (B)是32位寻址的指令存储器结构
  - (C)是32个32位寄存器组，能够实现两端读和单端写
  - (D)是32位寻址的数据存储器结构

- (A)指令计数器    (B)指令存储器                (C)寄存器文件                        (D)数据存储器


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
  .w1 { flex: 0 0 69.1%; }
  .w2 { flex: 0 0 29.3%; }
  .w3 { flex: 0 0 100.0%; }
  .w4 { flex: 0 0 100.0%; }
</style>

## 3.1.2 处理器单周期实现-基本原理

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>CPU运行就是自动执行有限状态机</li><li>在当前CPU状态下（Architectural State），读取、执行一条指令及处理相应数据之后，产生新的CPU状态，每个时钟周期执行一步</li><li>从微架构角度来看，处理器硬件对于一条指令的执行进一步分为数据路径和控制路径</li><li style="margin-left:0.9em">数据路径包含数据存储和计算部件</li><li style="margin-left:1.8em">指令计数器、指令寄存器、寄存器组、算术逻辑运算单元和主存等单元</li><li style="margin-left:1.8em">当前所有数据存储单元的值确定了CPU当前系统状态</li><li style="margin-left:0.9em">控制路径就是控制指令在数据路径中的执行过程</li><li style="margin-left:1.8em">控制路径中获取指令，并告诉数据路径如何执行这条指令</li><li style="margin-left:1.8em">控制器根据当前指令，控制指令和数据在数据路径中有序受控流动</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-002-c24aea372835.png" alt="">
<p class="cap">(A) 处理过程</p>
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch3/img-003-468323b3494b.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w4">
<p class="cap">(B) 数据和控制路径</p>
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
  .w1 { flex: 0 0 64.0%; }
  .w2 { flex: 0 0 34.4%; }
</style>

## 3.1.2 处理器单周期实现-基本执行过程

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>在RISC处理器上执行add rd,rs1,rs2的数据路径和时序</li></ul>
<p class="cap">第一个阶段</p>
<p class="eq">MA:=PC means RegSel=PC; RegW=0; RegEn=1; MALd=1</p>
<p class="cap">第二个阶段</p>
<p class="eq">B:=Reg[rs2] means RegSel=rs2; RegW=0; RegEn=1; BLd=1</p>
<p class="eq">A:=Reg[rs1] means RegSel=rs1; RegW=0; RegEn=1; BLd=1</p>
<p class="cap">第三个阶段</p>
<p class="eq">Reg[rd]:=A+B means ALUop=Add; ALUEn=1; RegSel=rd; RegW=1</p>
<p class="cap">最后</p>
<p class="eq">Reg[rd]=Reg[rs1]+Reg[rs2]</p>
<p class="eq">PC=PC+4</p>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-004-9a77a0eed637.png" alt="">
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
  .w2 { flex: 0 0 49.7%; }
  .w3 { flex: 0 0 48.4%; }
  .w4 { flex: 0 0 50.0%; }
</style>

## 3.1.2 处理器单周期实现-数据和控制路径

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>简单RISC-V处理器的完整数据路径和控制路径</li></ul>
</div>
<div class="cell w2">
<ul><li>单周期实现处理器中指令执行的五个阶段</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch3/img-005-8c647dd965ad.png" alt="">
</div>
<div class="cell w4">
<img src="images/ca-ch3/img-006-8d871721a635.png" alt="">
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

## 3.1.2 处理器单周期实现-关键路径

- 单周期处理器中，时钟周期是由最长的指令执行时间决定的
- 需要分析其关键路径(最长组合逻辑电路通道)的总延迟，并做针对性优化
- 也可把一个长时钟周期分解为多个短时钟周期（微指令思想）

- LOAD指令执行关键路径和延迟

- 不同类型指令的关键路径和延迟

![w:557](images/ca-ch3/img-007-3fd2d48c0e87.png)

| 执行阶段 | IF | ID | EX | MEM | WB | 整体延迟 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 执行部件 | 内存 | 寄存器 | 逻辑运算 | 内存 | 寄存器 |  |
| R型指令 | 200 | 50 | 100 |  | 50 | 400 |
| I型指令 | 200 | 50 | 100 |  | 50 | 400 |
| 取数据指令 | 200 | 50 | 100 | 200 | 50 | 600 |
| 写数据指令 | 200 | 50 | 100 | 200 |  | 550 |
| 分支 | 200 | 50 | 100 |  |  | 350 |
| 跳转 | 200 |  |  |  |  | 200 |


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
  .w1 { flex: 0 0 71.5%; }
  .w2 { flex: 0 0 26.9%; }
  .w3 { flex: 0 0 100.0%; }
  .w4 { flex: 0 0 100.0%; }
</style>

## 3.1.2处理器单周期实现-微码例子

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">微码的单总线数据路径实现</p>
</div>
<div class="cell w2">
<p class="cap">微码程序</p>
</div>
</div>
<div class="grow">
<div class="cell w3">
<p class="eq">Instruction Fetch: 	MA,A:=PC</p>
<p class="eq">PC:=A+4</p>
<ul><li>wait for memory</li></ul>
<p class="eq">IR:=Mem</p>
<ul><li>dispatch on opcode</li></ul>
<p class="eq">ALU:		A:=Reg[rs1]</p>
<p class="eq">B:=Reg[rs2]</p>
<p class="eq">Reg[rd]:=ALUOp(A,B)</p>
<ul><li>goto instruction fetch</li></ul>
<p class="eq">ALUI:		A:=Reg[rs1]</p>
<p class="eq">B:=ImmI	  //Sign-extend 12b immediate</p>
<p class="eq">Reg[rd]:=ALUOp(A,B)</p>
<ul><li>goto instruction fetch</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w4">
<p class="cap">微指令写使用寄存器传输:</p>
<p class="eq">MA:=PC means RegSel=PC; RegW=0; RegEn=1; MALd=1</p>
<p class="eq">B:=Reg[rs2] means RegSel=rs2; RegW=0; RegEn=1; BLd=1</p>
<p class="eq">Reg[rd]:=A+B means ALUop=Add; ALUEn=1; RegSel=rd; RegW=1</p>
</div>
</div>
</div>


---

## 3.2 指令流水线

- 单周期实现的不足
  - 单周期处理器虽然可以实现指令集，但从硬件角度来看，整体利用率不高，并且不同指令执行周期长短不一
  - 一个部件使用时，其他部件可能完全空闲
- 为了提升硬件利用率和整体性能，需要引入流水线结构
  - 使得所有部件都在工作


---

## 3.2 指令流水线-实例

- 时间

- 5-stage pipeline CPI≠5!!!


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.2.1 流水线概念

- 在计算机流水线中，流水线中的每个步骤执行指令的一个处理环节，不同步骤能够并行执行不同指令的相应操作。每一步骤称为流水级或流水段
- 流水级前后相连形成流水线，指令从一端进入，依次通过流水级，在另一端流出
- 所有流水级都必须同时工作，处理器周期的长度由最缓慢流水线级所需时间决定
- 指令执行吞吐率非流水线=1/(T+R)
- 指令执行吞吐率流水线=1/(T/K+R)

![w:400](images/ca-ch3/img-009-3016e0f27fed.png)

![w:400](images/ca-ch3/img-008-25c98c675768.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.2.2 RISC流水线

- 以 RISC-V 整数流水线为例，实现载入、存储、分支和 ALU 指令类型
- 五阶段指令执行过程
  - 分为指令获取阶段IF，指令解码/读寄存器阶段ID，逻辑运算阶段EX，存取内存阶段MEM和写寄存器阶段WB
  - 每条指令仍需要 5 个周期才能执行完成，但在每个时钟周期内， 5 个流水线段执行 5 条的不同指令。其性能最多可达到非流水线处理器的 5 倍
- 每条指令的上下文数据随着指令一起流动
  - 需要引入几个不属于计算机指令集定义的临时寄存器，用于保存级间临时数据
  - 流水线时空图

![w:400](images/ca-ch3/img-010-82022dbdb86d.png)

![w:400](images/ca-ch3/img-011-ed169905f7db.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.2.2 RISC流水线-流水及处理过程

- （1）指令提取周期（IF）
- （2）指令译码/寄存器提取周期（ID）
- （3）执行/有效地址周期（EX）

- IR←Mem[PC];
- NPC←PC+4;

- A←Regs[rs1];
- B←Regs[rs2];
- Imm←符号扩展IR中的立即数;

![w:574](images/ca-ch3/img-012-0c96e5e2256a.png)


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.2.2 RISC流水线-流水级处理过程

- （4）存储访问周期（MEM）
- （5）写回周期(WB）

- LMD←Mem[ALUOutput] or
- Mem[ALUOutput]←B;

![w:786](images/ca-ch3/img-013-59a917913947.png)


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.2.2 RISC流水线-具有段级寄存器的五段流水线

- 段级寄存器的五段流水线
  - 级间寄存器、多路选择器
- 每个流水阶段上的事件

![w:507](images/ca-ch3/img-014-6fc4bf9b5e76.png)


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.2.2 RISC流水线-流水线抽象图

- 流水线处理结构特征
  - 从时空图角度抽象
  - 从流水线控制处理过程抽象
    - 控制路径
    - 数据路径

- (A)流水线时空图抽象表示                            (B)流水线处理抽象表示


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.2.3流水线基本性能

- 流水线中流水级之间的失衡和流水化开销会限制流水线深度
- 流水线时钟周期包含流水线寄存器延迟和时钟偏差

![w:604](images/ca-ch3/img-015-6c5c693e9482.png)


---

## 3.2.3流水线基本性能-例题

![w:677](images/ca-ch3/img-016-5c363c59a9d5.png)


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.3 流水线冲突

- 现实流水线中存在指令之间的冲突（hazard），达不到理想加速比
  - hazard表达有潜在冲突的可能，只有特定情况才会发生，一些书中翻译为冒险，但为清晰表达冒险本质上来源于各类潜在冲突，本书表达为冲突
- 主要有三类流水线冲突
  - 结构冲突，多条指令重叠执行时，同时竞争某一硬件部件，从而导致结构冲突。
  - 数据冲突，并发执行的前后指令访问相同的数据，可能导致数据冲突。
  - 控制冲突，分支指令及其他改变程序计数器的指令会改变指令流，导致控制冲突。


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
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
  .w1 { flex: 0 0 54.8%; }
  .w2 { flex: 0 0 43.7%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 3.3.1 有停顿流水线性能

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>为了避免冲突，流水线控制经常停顿一些指令的执行，让其他指令能够继续执行</li><li>一般原则是后面的指令让前面的指令先执行</li><li style="margin-left:0.9em">在流水线中，当一条指令被停顿时，之前的指令继续执行，而其后的所有指令也被停顿，这也会导致指令发射暂停，导致流水线性能下降</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-018-b15f67cfeffc.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch3/img-017-3112a9ce8f7a.png" alt="">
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

## 3.3.2 结构冲突

- 结构冲突是指流水线方式工作时，多条并发指令组合存在硬件资源冲突
- 解决方法
  - 增加空间并行度（增加硬件资源）
  - 增加时间并行度（细化流程进行流水化）
  - 停顿指令
- 单内存端口结构冲突
  - 指令和数据提供独立的存储器访问
  - 分离指令缓存和数据缓存（Harvard结构）

![w:512](images/ca-ch3/img-019-a12495a68360.png)


---

## 3.3.2 结构冲突-例题

![w:535](images/ca-ch3/img-020-7ab3115debe4.png)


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

## 3.3.3 数据冲突

- 数据冲突就是流水线中前后指令存取操作数的时序不同于程序顺序执行的时序
- 三种数据冲突
  - I1读、I2写（简写为WAR）
  - I1写、I2读（简写为RAW）
  - I1写、I2写（简写为WAW）
  - RAR没有影响

![w:596](images/ca-ch3/img-022-c7b32bb2ac7c.png)

![w:619](images/ca-ch3/img-023-7f5f0790b8ee.png)

![w:309](images/ca-ch3/img-021-ad1e81918474.png)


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
  .w1 { flex: 0 0 51.2%; }
  .w2 { flex: 0 0 47.2%; }
</style>

## 3.3.3 数据冲突-重定向EX

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>一种消除真数据相关的方法是重定向（forwarding）技术，也称为转发、旁路或者短路</li><li style="margin-left:0.9em">来自EX/MEM和MEM/WB流水线寄存器的ALU结果总是被会送到ALU的输入端</li><li style="margin-left:0.9em">转发硬件检测到前ALU操作已经对当前ALU操作的源寄存器进行了写入操作，则控制逻辑选择转发结果作为ALU输入，而不是选择从寄存器堆中读取的值</li><li style="margin-left:0.9em">采用转发技术后，如果sub停顿，则add将会完成，不会触发旁路。当两条指令之间发生中断时，这关系同样成立</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-024-d20162d8d73a.png" alt="">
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
  .w1 { flex: 0 0 100.0%; }
  .w2 { flex: 0 0 30.5%; }
  .w3 { flex: 0 0 68.0%; }
</style>

## 3.3.3 数据冲突-重定向MEM

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>转发技术加以推广，将结果直接传送给需要它的功能单元</li></ul>
<p class="cap">MEM级也可能需要定向技术</p>
</div>
</div>
<div class="grow">
<div class="cell w2">
<img src="images/ca-ch3/img-025-d49b8f571563.png" alt="">
</div>
<div class="cell w3">
<img src="images/ca-ch3/img-026-a59ea9fb4277.png" alt="">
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
  .w1 { flex: 0 0 46.7%; }
  .w2 { flex: 0 0 51.7%; }
</style>

## 3.3.3 数据冲突-停顿

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>不是所有数据冲突都可以通过旁路方式处理</li></ul>
<img src="images/ca-ch3/img-027-688d16376342.png" alt="">
<img src="images/ca-ch3/img-028-a1a38c5aad86.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-029-fa6e70bb6770.png" alt="">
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

## 3.3.4 分支冲突

- 条件分支
  - 分支必须执行之后，才能确定下一条指令
  - 分支成功导致后续指令作废，需要从分支目标读取新指令（3个周期延迟，2个停顿）

![w:812](images/ca-ch3/img-030-4d854e70e331.png)

![w:516](images/ca-ch3/img-031-9cd691e349d5.png)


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

## 3.3.4 分支冲突-降低流水线分支代价

- 确定分支方向和分支目标地址的工作放到 ID 阶段完成
  - 尽早确定分支（1个周期停顿）
- 分支处理机制
  - 停顿机制
  - 预测分支不成功
  - 预测分支成功
  - 隐藏分支延迟、分支延迟槽

  - 预测分支不成功

![w:400](images/ca-ch3/img-032-266278d3da55.png)

- IF/ID.NPC,PC←if((ID/EX.opcode==branch)&ID/EX.cond){ ID/EX.ALUOutput}else{PC+4}

  - 分支延迟槽

![w:400](images/ca-ch3/img-033-a420551d37f9.png)


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.3.4 分支冲突-分支延迟槽

![w:504](images/ca-ch3/img-034-763db1d45878.png)

- (a)来自分支之前                  (b)来自目标                   (c)来自不成功指令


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

## 3.3.4 分支冲突-分支的性能影响

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch3/img-035-1bb68efd5acf.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-036-7bec9ee38143.png" alt="">
</div>
</div>
</div>


---

## 3.3.5 分支预测

- 当流水线变深，且分支潜在代价增加时，需更有效的方式来预测分支
  - 编译时静态分支预测
  - 运行时动态分支预测


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.3.5 分支预测-静态分支预测

- 优化编译时分支预测的一种重要方式是分析先前运行过程收集的实际分支行为（Trace过程），根据结果对于分支进行静态预测
  - 经常表现为双峰分布
  - 不同类型的分支经常明显偏向于成功或不成功两种情况之一

![w:540](images/ca-ch3/img-037-6694b70ad05a.png)


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 3.3.5 分支预测-动态分支预测

- 标识分支：当分支流不断到达时，通过分支地址识别分支，记录分支历史信息
- 预测分支：设计分支预测器对于每个分支进行预测
- 反馈修正：在分支确定之后，通过反馈更新分支预测器（一种机器学习的方法）

![w:593](images/ca-ch3/img-038-fb48f763abe5.png)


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

## 3.3.5 分支预测-分支历史表（BHT）

- 分支历史表是一个小型存储器，根据分支指令地址的低位部分进行索引
- 每个分支预测记录包含N位(bit),记录该分支最近是否成功，如果预测错误就会修改这个预测位并存回
- 1位分支历史预测机制在一次循环中可能会得到两次错误预测
- 可以采用多位，例如2位分支历史表

![w:400](images/ca-ch3/img-039-703655de3a7d.png)

![w:400](images/ca-ch3/img-040-4665b057de1f.png)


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
  .w3 { flex: 0 0 50.8%; }
  .w4 { flex: 0 0 47.6%; }
</style>

## 3.3.5 分支预测-分支历史表效果

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch3/img-041-e79d5b92cfc8.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-042-7453a59f3c10.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<ul><li>对于SPEC89基准测试，4096项2位预测缓冲区的预测准确度</li></ul>
</div>
<div class="cell w4">
<ul><li>对于SPEC89基准测试在4096项2位预测缓冲区与无限缓冲区下的预测准确度对比</li></ul>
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

## 3.3.5 分支预测-分支目标缓存

- 仅能成功预测分支，没有分支目标地址，无法降低流水线分支代价
  - 如果能尽早识别分支指令，预测其分支成功，且知道相应 PC 地址
  - 那就可以将分支代价降为零
- 分支目标缓存：缓存一条分支之后下一条指令的预测地址

![w:397](images/ca-ch3/img-044-6da9016b2208.png)

![w:517](images/ca-ch3/img-043-390af6ed25d5.png)

- 五级流水线使用分支目标缓冲区流程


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
  .w1 { flex: 0 0 47.8%; }
  .w2 { flex: 0 0 50.6%; }
</style>

## 3.3.5 分支预测-实例

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>若要评估一个分支目标缓冲区的工作情况，必须首先判断所有可能情况的代价：</li></ul>
<img src="images/ca-ch3/img-045-039fffbd2543.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-046-8e27c55a8483.png" alt="">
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

## 3.3.5 分支预测-返回地址和集成提取

- 返回地址预测器
  - 高级语言程序中的间接过程调用、选择或case语句、FORTRAN计算的goto语句等都会产生间接跳转，从而改变指令顺序执行模式
- 集成指令提取单元
  - 虑多发射处理器，它在单个周期内同时发射多条指令，就需要一个集成了多种功能的集成指令提取单元，作为独立的功能单元，为后续流水单元提供指令
  - 集成分支预测
  - 指令预取
  - 指令缓存访问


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
  .w1 { flex: 0 0 45.5%; }
  .w2 { flex: 0 0 52.9%; }
</style>

## 3.4.1 流水线实现-RISC流水线控制

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">流水线控制实现</p>
<ul><li style="margin-left:0.9em">为了控制这一简单流水线，需要设定4个多路选择器的控制方式</li><li style="margin-left:0.9em">ALU级的2个多路选择器根据指令类型设定，由ID/EX寄存器的IR字段确定</li><li style="margin-left:0.9em">将一条指令从ID段移入EX段的过程通常称为指令发射，EX段及后面的指令称为已发射</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-047-48a237d1232b.png" alt="">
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

## 3.4.1 流水线实现-流水线互锁

- 当使用载入结果的指令位于ID级时，检测到互锁的逻辑
- 一旦检测到冲突，控制单元必须插入流水线停顿，并防止IF和ID级中的指令继续前进

![w:880](images/ca-ch3/img-048-a6ab148a0dac.png)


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
  .w1 { flex: 0 0 45.2%; }
  .w2 { flex: 0 0 53.3%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 3.4.1 流水线实现-流水线重定向实现

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>实现重定向逻辑，关键是要注意到流水线寄存器中既包含了要重定向的数据，也包含了源、目标寄存器字段</li><li>可以从ALU结果（EX/MEM中或MEM/WB中）或从MEM/WB中的载入结果向两个ALU输入重定向数据（供EX中的指令使用）</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-049-a0d220685a9f.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch3/img-050-98d934d00393.png" alt="">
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
  .w1 { flex: 0 0 39.0%; }
  .w2 { flex: 0 0 59.4%; }
</style>

## 3.4.2 异常处理-异常类型

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">异常处理也会改变控制流</p>
<ul><li>当很多类型的事件会导致异常，中断当前指令的执行</li></ul>
<p class="cap">包括以下多种情况：</p>
<ul><li style="margin-left:0.9em">1)I/O设备处理; 2)用户程序调用操作系统服务；3)跟踪指令执行；4)断点（程序员请求的中断）；5)整数算术溢出；6)浮点算术异常；7)页面错误（不在主存储器中）；8)(在需要对齐时）存储器访问未对齐；9)违反存储器保护规则；10)使用未定义或未实现的指令；11)硬件故障；12)电源故障</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-051-805b41a546e2.png" alt="">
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
  .w1 { flex: 0 0 33.8%; }
  .w2 { flex: 0 0 64.7%; }
</style>

## 3.4.2 异常处理-异常分类

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">同步与异步</p>
<p class="cap">用户请求与强制</p>
<p class="cap">程序可屏蔽与用户不可屏蔽</p>
<p class="cap">指令内部与指令之间</p>
<p class="cap">恢复与终止</p>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-052-9a9b53291016.png" alt="">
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

## 3.4.2 异常处理-停止和恢复执行

- 异常处理难点是：（1）可能乱序发生；（2）必须可以正确返回
- 在发生异步时，流水线控制可以采取以下步骤安全地保存流水线状态
  - 在下一个IF向流水线中强制插入一个自陷指令
  - 在选中该自陷指令之前，禁止错误指令的所有写入操作，禁止流水线中后续所有指令的写入操作
  - 在操作系统的异常处理例程接收控制权之后，它会立即保存故障指令的PC，后面从异常返回时会用到这个值
- 在处理异常之后，通过重新加载PC并重启指令流从异常中返回，并继续执行原指令
- 精确异常处理能力
  - 如果流水线可以停止，使错误指令之前的指令能够完成，使其之后的指令可以从头重新启动
  - 硬件实现
  - 硬件辅以一定的软件实现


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
  .w1 { flex: 0 0 48.2%; }
  .w2 { flex: 0 0 50.3%; }
  .w3 { flex: 0 0 34.6%; }
  .w4 { flex: 0 0 63.8%; }
</style>

## 3.4.2 异常处理-RISC的异常处理

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>RISC-V流水级，以及每一级中可能发生的异常</li><li>采用流水化时，由于有多条指令重叠执行，同一时钟周期中可能出现多个异常</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-054-b62af765ecc4.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch3/img-053-50fd9c7ba566.png" alt="">
</div>
<div class="cell w4">
<img src="images/ca-ch3/img-055-575d89b3e94d.png" alt="">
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
  .w1 { flex: 0 0 65.6%; }
  .w2 { flex: 0 0 32.8%; }
</style>

## 3.5 浮点流水线-3.5.1多周期流水线

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>浮点需要执行多个周期或耗费大量逻辑电路单周期实现</li></ul>
<p class="cap">浮点多周期流水线实现</p>
<ul><li style="margin-left:0.9em">重复使用EX单元</li><li style="margin-left:0.9em">计算过程进一步流水化</li><li>假定RISC-V实现中有以下4个独立的功能单元</li><li style="margin-left:0.9em">整型数据处理单元，处理载入和存储、整型ALU操作和分支操作。</li><li style="margin-left:0.9em">浮点与整数乘法器。</li><li style="margin-left:0.9em">浮点加法器，处理浮点加、减和转换</li><li style="margin-left:0.9em">浮点和整型除法器</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-056-fc9704c0f7c5.png" alt="">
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
  .w1 { flex: 0 0 55.1%; }
  .w2 { flex: 0 0 43.3%; }
  .w3 { flex: 0 0 44.8%; }
  .w4 { flex: 0 0 53.6%; }
</style>

## 3.5.1 浮点流水线-启动距离

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>EX段设计成流水方式，允许浮点计算部件的流水化，并允许多个操作重叠进行</li><li>通常不能一个周期发射一条指令，而是有启动间隔（或称重复间隔）</li><li style="margin-left:0.9em">起始间隔或重复间隔是指在发出两个特定类型的操作之间必须间隔的周期数</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch3/img-058-20d851df1e66.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch3/img-057-681c19abcb1b.png" alt="">
</div>
<div class="cell w4">
<img src="images/ca-ch3/img-059-00d1f9220483.png" alt="">
</div>
</div>
</div>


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
  .w1 { flex: 0 0 48.5%; }
  .w2 { flex: 0 0 50.0%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 3.5.1 浮点流水线-长延迟流水线中的冲突与重定向

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">冲突检测与重定向：</p>
<ul><li style="margin-left:0.9em">因为除法单元未被完全流水化，所以可能发生结构冲突。需要对这些冲突进行检测，冲突消除后，发射停顿指令。</li><li style="margin-left:0.9em">因为指令的运行时间不同，所以一个周期内可能有多个寄存器写。</li><li style="margin-left:0.9em">由于指令不会按序到达WB,所以有可能存在写后写(WAW)冲突。注意，由于寄存器读总是在ID中发生，所以不可能存在读后写(WAR)冲突。</li><li style="margin-left:0.9em">指令的完成顺序可能不同于其发射顺序，乱序执行问题在下一章讨论。</li><li style="margin-left:0.9em">由于操作的延迟较长，所以RAW冲突的停顿将会变得更为频繁。</li><li style="margin-left:0.9em">由于操作延迟增长而导致停顿增加，基本上与整数流水线一样。首先研究RAW冲突的可能影响。表3.19给出了一个典型浮点代码序列和最终的停顿。</li></ul>
</div>
<div class="cell w2">
<ul><li>一个典型浮点代码序列展示了因为RAW冲突导致的停顿</li></ul>
<img src="images/ca-ch3/img-060-5bffd867e6ac.png" alt="">
<ul><li>3条指令希望同时对浮点寄存器堆执行写回操作，如时钟周期11所示</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch3/img-061-1c35de0ad446.png" alt="">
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

## 3.5.1 浮点流水线-保持精确异常处理

- 指令的完成顺序可能不同于其发射顺序
- 假定在fadd.d已经完成而fdiv.d还未完成时，fsub.d导致了浮点算术异常，会出现不精确异常
- 三种可能方法来处理乱序完成情况
  - 忽略问题，容忍非精确异常
  - 缓冲操作的结果
  - 允许异常变得不十分精确，但保存足够的信息，以便陷阱处理例程可以生成精确的异常序列

![w:260](images/ca-ch3/img-062-d0ee0e4e6407.png)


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

## 3.5.2 浮点流水线实例

- R4000浮点流水线中使用的8个流水级

- 浮点运算的延迟和初始间隔都取决于给定运算必须使用的浮点功能级

![w:582](images/ca-ch3/img-064-b00b745cfcaa.png)

![w:486](images/ca-ch3/img-063-1d0978abed9f.png)

- 在时钟周期0发射的浮点乘法在后面跟有一个在时钟周期1和时钟周期7之间发射的单个浮点加时钟周期

![w:582](images/ca-ch3/img-065-925cf42e594f.png)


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
  .w3 { flex: 0 0 49.8%; }
  .w4 { flex: 0 0 48.7%; }
</style>

## 3.5.2浮点流水线实例-多种浮点指令序列的时空图

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>在加法之后发射的乘法总是可以无停顿继续进行，这是因为较长指令到达共享流水段之前，较短指令会清空它们</li></ul>
</div>
<div class="cell w2">
<ul><li>如果加法指令在浮点除法指令结束时启动，该浮点除法可能导致该加法指令的停顿时钟周期</li></ul>
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch3/img-066-dd680c8257ef.png" alt="">
<p class="cap">双精度之后跟着双精度除</p>
<img src="images/ca-ch3/img-067-d273543575e5.png" alt="">
</div>
<div class="cell w4">
<img src="images/ca-ch3/img-068-205c90b6a812.png" alt="">
</div>
</div>
</div>


---

## 本章附录

- 附录 C 进一步补充了流水线相关的知识，并按照本章相关主题进行了分类
- 在附录 C.3 添加描述了分支预测实例
- 在附录 C.4 在流水线实现部分扩展讨论了流水线的异常处理，
- 在附录 C.5 增加介绍了浮点流水线。


---

## 本章小结

本章知识结构回顾：

- 3.1 指令集实现
- 3.2 指令流水线
- 3.3 流水线冲突
- 3.4 流水线实现
- 3.5 浮点流水线


---

<!-- _class: lead -->

## 习题
