#!/usr/bin/env python3
"""
Environment Setup Verification Script
验证你的环境是否已准备好
"""

import sys

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print("✅ Python version OK", f"({version.major}.{version.minor}.{version.micro})")
        return True
    else:
        print("❌ Python version too old", f"(need 3.9+, got {version.major}.{version.minor})")
        return False

def check_package(package_name, import_name=None):
    """检查包是否已安装"""
    if import_name is None:
        import_name = package_name.replace("-", "_")

    try:
        __import__(import_name)
        print(f"✅ {package_name} installed")
        return True
    except ImportError:
        print(f"❌ {package_name} not installed")
        return False

def main():
    """主检查流程"""
    print("=" * 50)
    print("🔍 AI Agent Learning Environment Setup Check")
    print("=" * 50)

    checks = []

    # 基本检查
    print("\n📋 Basic checks:")
    checks.append(check_python_version())

    # 依赖检查
    print("\n📦 Core dependencies:")
    packages = [
        ("langchain", "langchain"),
        ("langgraph", "langgraph"),
        ("python-dotenv", "dotenv"),
        ("requests", "requests"),
    ]

    for package_name, import_name in packages:
        checks.append(check_package(package_name, import_name))

    # 最终结果
    print("\n" + "=" * 50)
    if all(checks):
        print("🎉 All essential checks passed!")
        print("✅ Your environment is ready for learning")
        return 0
    else:
        print("⚠️  Some checks failed")
        print("Please install missing packages: pip install -r requirements.txt")
        return 1

if __name__ == "__main__":
    sys.exit(main())
