#!/usr/bin/env python3
import sys
import os

# 添加src目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from opensearch_mcp_server import main

if __name__ == "__main__":
    main()