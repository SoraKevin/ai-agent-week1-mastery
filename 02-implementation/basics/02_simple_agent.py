"""
最简单的Agent示例
Simple Agent Example

演示: LLM + Tools + Reasoning Loop
"""

def simple_agent_example():
    """Simple Agent Example"""
    
    print("=" * 60)
    print("🤖 Simple Agent Example")
    print("=" * 60)
    print("\n📚 Agent = LLM + Tools + Reasoning Loop")
    print("\n这个例子展示了Agent的基本工作原理")
    print("\n概念:")
    print("1️⃣  定义工具 (Tools)")
    print("2️⃣  创建Agent")
    print("3️⃣  Agent Loop执行")
    print("\n" + "-" * 60)
    
    # Agent Loop演示
    print("\n🔄 Agent Loop Execution:")
    
    print("\n📥 Input: '推荐一个Python Web框架'")
    print("\n" + "-" * 60)
    
    print("\n🧠 Iteration 1:")
    print("   Thought: 用户想找Web框架")
    print("   Action: Call search_github_projects")
    print("   Input: query='Python web framework'")
    print("   Observation: Found Flask, Django, FastAPI")
    
    print("\n🧠 Iteration 2:")
    print("   Thought: 需要了解框架质量")
    print("   Action: Call evaluate_quality")
    print("   Input: project='Flask'")
    print("   Observation: Score 8.5/10, beginner-friendly")
    
    print("\n🧠 Iteration 3:")
    print("   Thought: 有足够信息了")
    print("   Action: Generate Final Answer")
    print("   Output: 推荐Flask，理由：...")
    
    print("\n" + "-" * 60)
    print("\n📤 Final Answer:")
    print("   推荐使用Flask框架")
    print("   理由：")
    print("   - 简单易学")
    print("   - 文档完善")
    print("   - 社区活跃")
    
    print("\n" + "=" * 60)
    print("✅ Simple Agent Example Completed!")
    print("=" * 60)
    print("\n💡 Agent vs Chain:")
    print("   Chain: 预定义的线性流程")
    print("   Agent: 动态的循环推理过程")
    print("\n💡 Agent Loop:")
    print("   Think → Decide → Act → Observe → Repeat")

if __name__ == "__main__":
    simple_agent_example()
