# 🔄 Agent Loop - Agent的核心思考过程

## 什么是Agent Loop?

Agent Loop = 反复迭代的思考-决策-行动-观察循环

```
思考 (Think)
  ↓
决策 (Decide)
  ↓
行动 (Act)
  ↓
观察 (Observe)
  ↓
重复或停止
```

## Agent Loop的四个步骤

### Step 1: 思考 (Think)
LLM分析任务，查看可用工具，思考下一步

### Step 2: 决策 (Decide)
选择调用哪个工具，决定传什么参数

### Step 3: 行动 (Act)
执行工具，获取返回值

### Step 4: 观察 (Observe)
理解返回值，判断是否需要继续循环

## 为什么需要Loop?

- 一次工具调用可能不够
- 需要多步骤推理
- 动态决策工具调用顺序

## 运营Agent的Loop示例

输入: 每日11:00触发

Loop Iteration 1:
  思考: 需要收集热门内容
  决策: 调用web_search
  行动: 获取数据
  观察: 有50+个潜在选题

Loop Iteration 2:
  思考: 需要分类和评估
  决策: 调用content_analyzer
  行动: 分析内容
  观察: 找到3个高质量选题

Loop Iteration 3:
  思考: 信息足够了
  决策: 停止Loop
  行动: 生成输出

输出: 推荐3个"必火选题"

## 总结

- Agent Loop = 思考→决策→行动→观察的循环
- 需要明确的停止条件
- Prompt设计至关重要
