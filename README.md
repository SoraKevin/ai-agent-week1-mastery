# 🚀 AI Agent Week 1 Mastery

一个**系统化、可实操、有验收标准**的LangChain Agent学习框架。

## 📊 学习路径

- **Day 1-2**: 📚 概念理解
- **Day 3-4**: 🛠️ 原理深入
- **Day 5**: 💡 Prompt工程
- **Day 6**: 🔧 重建实现
- **Day 7**: 🎬 对比改进

## 📁 目录结构

```
├── 00-prerequisites/         ← 环境准备
├── 01-concepts/             ← 概念学习
├── 02-implementation/       ← 动手编码
│   ├── basics/             ← 基础示例
│   └── your-ops-agent/     ← 运营Agent
├── 03-exercises/           ← 深度练习
├── 04-real-world/          ← 真实应用
├── 05-docs/                ← 文档输出
└── tests/                  ← 测试
```

## 🚀 快速开始

### 1. 环境准备

```bash
# 克隆仓库
git clone https://github.com/SoraKevin/ai-agent-week1-mastery.git
cd ai-agent-week1-mastery

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 验证环境
python 00-prerequisites/test-setup.py
```

### 2. 查看学习计划

```bash
# 打开进度追踪文件
cat WEEK1_PROGRESS.md
```

### 3. 开始学习

```bash
# Day 1: 阅读概念文档
cat 01-concepts/02-agent-loop.md

# Day 3: 运行简单示例
python 02-implementation/basics/01_simple_chain.py
python 02-implementation/basics/02_simple_agent.py
```

## 🎓 核心概念速览

### Chain
```
Chain = PromptTemplate + LLM + OutputParser
用于固定流程的任务
```

### Agent
```
Agent = LLM + Tools + Reasoning Loop
用于动态决策和复杂推理的任务
```

### Tool
```
Tool = 函数 + 描述 + 参数
Agent的能力触角
```

## 📚 学习内容

### 概念学习 (01-concepts/)
- Chain基础
- Agent Loop原理
- Tool设计原则
- Prompt工程

### 代码实现 (02-implementation/)
- 简单Chain示例
- 简单Agent示例
- 工具注册方式
- 运营Agent重建

### 深度练习 (03-exercises/)
- Agent失败诊断
- Prompt调优
- 工具设计评估
- Agent Loop追踪

### 真实应用 (04-real-world/)
- 运营Agent重建实践
- Agent改进方案
- 性能评估对比

## ✅ 学习目标

Week 1结束时，你应该能够：

- [ ] 理解Chain/Agent/Tool的核心概念
- [ ] 理解Agent Loop的四个步骤
- [ ] 掌握Prompt三层结构
- [ ] 设计清晰的工具定义
- [ ] 读懂LangChain代码
- [ ] 用LangChain实现简单的Agent
- [ ] 对比分析两个不同框架的Agent实现
- [ ] 改进现有Agent的设计

## 🎬 推荐学习流程

1. **Day 1-2**: 深入阅读概念文档
2. **Day 3**: 运行 `01_simple_chain.py`
3. **Day 4**: 运行 `02_simple_agent.py`
4. **Day 5**: 完成Prompt工程练习
5. **Day 6**: 开始运营Agent重建
6. **Day 7**: 完成对比分析

## 📝 使用建议

- 每天更新 `WEEK1_PROGRESS.md`
- 在 `05-docs/` 目录下记录笔记
- 在 `03-exercises/` 完成练习题
- 有问题时查看相关的概念文档

## 🔗 相关资源

- [LangChain官方文档](https://python.langchain.com/)
- [LangGraph文档](https://langchain-ai.github.io/langgraph/)
- [Minimax文档](https://www.minimaxi.com/)

## 📄 许可证

MIT License

---

**开始你的Agent学习之旅吧！** 🚀

有问题? 查看相关文档或在GitHub中提Issue。
