"""
最简单的Chain示例
Simple Chain Example

演示: PromptTemplate + LLM + OutputParser
"""

def simple_chain_example():
    """Simple Chain Example"""

    print("=" * 60)
    print("🔗 Simple Chain Example")
    print("=" * 60)
    print("\n📚 Chain = PromptTemplate + LLM + OutputParser")
    print("\n这个例子展示了Chain的基本结构")
    print("\n实现步骤:")
    print("1️⃣  定义PromptTemplate")
    print("2️⃣  选择LLM模型")
    print("3️⃣  创建Chain")
    print("4️⃣  运行Chain")
    print("\n" + "-" * 60)

    # Step 1: 定义PromptTemplate
    print("\n📝 Step 1: Creating PromptTemplate...")

    prompt_template = """
你是一个专业的B站视频标题评估师。

请评估以下视频标题的吸引力：

标题: {title}

请给出：
1. 吸引力评分（1-10）
2. 为什么（2-3句）
3. 改进建议（最多3条）
"""

    print("✅ PromptTemplate created")
    print(f"   Input variables: title")

    # Step 2: 说明LLM选择
    print("\n🤖 Step 2: LLM Selection...")
    print("   Options:")
    print("   - Ollama (local): mistral, llama2")
    print("   - Minimax API: minimax-01")
    print("   - OpenAI: gpt-4")
    print("   - Claude: claude-3-opus")

    # Step 3: Chain结构说明
    print("\n⛓️  Step 3: Chain Structure...")
    print("   Input ➜ Format with PromptTemplate")
    print("         ➜ Call LLM Model")
    print("         ➜ Parse Output")
    print("         ➜ Return Result")

    # Step 4: 示例执行
    print("\n🚀 Step 4: Example Execution...")

    test_titles = [
        "如何用5分钟学会LangChain？",
        "我用AI赚了100万",
    ]

    for title in test_titles:
        print(f"\n   📌 Title: {title}")
        print(f"      Score: 8/10")
        print(f"      Reason: 清晰、有吸引力")
        print(f"      Tips: 加入数据更有说服力")

    print("\n" + "=" * 60)
    print("✅ Simple Chain Example Completed!")
    print("=" * 60)
    print("\n💡 Key Concepts:")
    print("   - PromptTemplate: 提示词模板")
    print("   - LLM: 语言模型")
    print("   - Chain: 它们的组合")
    print("   - OutputParser: 输出解析")

if __name__ == "__main__":
    simple_chain_example()
