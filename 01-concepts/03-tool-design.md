# 🔧 Tool Design - 工具的设计原则

## 什么是Tool?

Tool = 函数 + 清晰描述 + 参数定义

## Tool的三个关键部分

1. **名字 (Name)**
   - 让LLM知道这是什么工具
   - 例: search_github_projects（不是search）

2. **描述 (Description)**
   - 详细说明工具做什么
   - 包含使用场景和例子
   - 说明返回值格式

3. **参数 (Parameters)**
   - 工具需要什么输入
   - 参数的类型和约束
   - 默认值（如果有）

## 好的Tool定义示例

```python
@tool
def search_github_projects(query: str, language: str = "Python") -> str:
    """
    在GitHub上搜索项目
    Search GitHub repositories by keyword

    参数:
        query: 搜索关键词 (e.g., 'Python web framework')
        language: 编程语言，默认Python

    返回值:
        JSON格式的搜索结果列表

    使用场景:
        当你需要找开源项目时使用
    """
    pass
```

## Tool Design的最佳实践

✅ Do's:
- 工具职责单一
- 参数有默认值
- 返回值格式固定（JSON）
- 包含错误处理
- 文档清晰详细

❌ Don'ts:
- 工具功能太多
- 参数太多且无默认值
- 返回值格式不固定
- 无错误处理
- 文档不清

## 总结

- Tool是Agent的能力触角
- 清晰的Tool定义 = Agent正确使用
- 参数需要约束和默认值
- 返回值应该是JSON格式
