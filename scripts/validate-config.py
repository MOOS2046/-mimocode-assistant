#!/usr/bin/env python3
"""
MiMo Code 配置验证脚本
用法：python validate-config.py [config_path]
"""

import argparse
import json
import os
import sys
from pathlib import Path


def validate_config(config_path: str) -> dict:
    """验证 MiMo Code 配置文件"""
    
    results = {
        "valid": True,
        "errors": [],
        "warnings": [],
        "info": []
    }
    
    path = Path(config_path)
    
    # 检查文件是否存在
    if not path.exists():
        results["valid"] = False
        results["errors"].append(f"配置文件不存在：{config_path}")
        return results
    
    # 读取配置文件
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        results["valid"] = False
        results["errors"].append(f"无法读取配置文件：{e}")
        return results
    
    # 解析 JSON（支持 JSONC）
    try:
        # 移除注释
        import re
        clean_content = re.sub(r'//.*?\n', '\n', content)
        clean_content = re.sub(r'/\*.*?\*/', '', clean_content, flags=re.DOTALL)
        config = json.loads(clean_content)
    except json.JSONDecodeError as e:
        results["valid"] = False
        results["errors"].append(f"JSON 格式错误：{e}")
        return results
    
    results["info"].append(f"配置文件格式正确")
    
    # 检查基本配置
    if "model" in config:
        results["info"].append(f"模型：{config['model']}")
    else:
        results["warnings"].append("未配置 model")
    
    if "default_agent" in config:
        results["info"].append(f"默认代理：{config['default_agent']}")
    
    # 检查权限配置
    if "permission" in config:
        results["info"].append("已配置权限")
        permission = config["permission"]
        
        # 检查权限格式
        if not isinstance(permission, dict):
            results["errors"].append("permission 格式错误，应为对象")
            results["valid"] = False
    
    # 检查 Agent 配置
    if "agent" in config:
        agents = config["agent"]
        if isinstance(agents, dict):
            results["info"].append(f"已配置 {len(agents)} 个 Agent")
            
            for name, agent_config in agents.items():
                if not isinstance(agent_config, dict):
                    results["errors"].append(f"Agent '{name}' 配置格式错误")
                    results["valid"] = False
                elif "description" not in agent_config:
                    results["warnings"].append(f"Agent '{name}' 缺少 description")
    
    # 检查 MCP 配置
    if "mcp" in config:
        mcp = config["mcp"]
        if isinstance(mcp, dict):
            results["info"].append(f"已配置 {len(mcp)} 个 MCP 服务器")
    
    return results


def print_results(results: dict, config_path: str):
    """打印验证结果"""
    
    print(f"\n{'='*60}")
    print(f"MiMo Code 配置验证：{config_path}")
    print(f"{'='*60}\n")
    
    # 打印信息
    if results["info"]:
        print("📊 信息：")
        for info in results["info"]:
            print(f"  • {info}")
        print()
    
    # 打印警告
    if results["warnings"]:
        print("⚠️ 警告：")
        for warning in results["warnings"]:
            print(f"  • {warning}")
        print()
    
    # 打印错误
    if results["errors"]:
        print("❌ 错误：")
        for error in results["errors"]:
            print(f"  • {error}")
        print()
    
    # 打印结论
    print(f"{'='*60}")
    if results["valid"]:
        print("✅ 验证通过")
    else:
        print("❌ 验证失败")
    print(f"{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(description="验证 MiMo Code 配置文件")
    parser.add_argument("config_path", nargs="?", default="~/.config/mimocode/mimocode.json",
                        help="配置文件路径（默认：~/.config/mimocode/mimocode.json）")
    
    args = parser.parse_args()
    
    config_path = os.path.expanduser(args.config_path)
    
    results = validate_config(config_path)
    print_results(results, config_path)
    
    sys.exit(0 if results["valid"] else 1)


if __name__ == "__main__":
    main()
