# LogLens 日志智能分析器

读取应用日志，统计错误分布/时间趋势，生成 Markdown 报告 + 图表。

## 功能

- parser：解析日志为结构化数据
- analyzer：统计分析（级别/小时/来源/消息）
- reporter：生成 Markdown 报告
- visualizer：趋势折线图 + 级别饼图 + 来源柱状图

## 结构
```
LogLens/                      
│
├── src/                           # 核心源码包
│   ├── analyzer.py                # 日志分析引擎
│   ├── exception.py               # 自定义异常类
│   ├── log_entry.py               # 日志条目数据模型（dataclass）
│   ├── parser.py                  # 日志解析器（文本 → LogEntry）
│   ├── report.py                  # 报告生成器
│   └── visualizer.py              # 可视化模块（matplotlib 绑图）
│
├── tests/                         # 测试目录
│   ├── test_analyzer.py           # analyzer 单元测试
│   └── test_parser.py             # parser 单元测试
```

## 快速开始

### 克隆
```
git clone https://github.com/ZYaHui-czm/LogLens.git
```

### 配置环境
```
python -m venv .venv
```

### 安装依赖库
```
.venv\Scripts\pip install -r requirements.txt
```

### 运行程序(sample为示例日志，实际使用请替换为对应日志)
```
.venv\Scripts\python.exe main.py sample.log -v 
```

### 测试(实际使用中日志文件不同，对应的测试需要修改)
```
.venv\Scripts\python.exe -m pytest tests/ -v
```