'''报告生成模块'''


def generate_report(stats: dict, output: str = "report.md") -> None:
    '''生成Markdown文件'''

    report = []

    '''报告总览'''
    report.append("# 日志分析报告\n")
    report.append(f"- **总日志数**:{stats["total"]}")
    report.append(f"- **错误总数**:{stats["error_count"]}")
    report.append(f"- **错误占比**:{stats['error_count'] / stats['total'] * 100:.1f}%\n")


    '''报告表格'''
    report.append("## 级别表格")
    report.append("| 级别 | 数量 |")
    report.append("|------|------|")
    for level, count in stats["level_counts"].items():
        report.append(f"| {level} | {count} |")


    '''错误来源'''
    report.append("\n## 错误来源Top5")
    report.append("| 模块 | 数量 |")
    for source, count in stats["error_sources"].items():
        report.append(f"| {source} | {count} |")


    '''引用图片'''
    report.append("\n## 图表\n")
    report.append("![错误趋势](hourly_errors.png)")
    report.append("![级别分布](level_pie.png)")


    '''写入文件'''
    with open(output, "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")