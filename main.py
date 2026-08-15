import argparse
import logging
from src.parser import parse_log
from src.analyzer import analyze_logs
from src.report import generate_report
from src.exception import LogLensError
from src.visualizer import plot_error_sources, plot_hourly_errors, plot_level_pie


def build_parser():
    parser = argparse.ArgumentParser(description="LogLens 日志分析器")
    parser.add_argument("logfile", help="日志路径")
    parser.add_argument("-o", "--output", default="report.md", help="报告输出路径")
    parser.add_argument("-t", "--top", type=int, default=5, help="错误来源Top数量")
    parser.add_argument("--no-plot", action="store_true", help="跳过绘图")
    parser.add_argument("-v", "--verbose", action="count", help="输出详细报告")
    return parser

def main():
    args = build_parser().parse_args()
    level = logging.WARNING
    if args.verbose == 1:
        level = logging.INFO
    if args.verbose >= 2:
        level = logging.DEBUG
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s")

    try:
        entries= parse_log(args.logfile)
        stats = analyze_logs(entries)
        generate_report(stats, args.output)
        if not args.no_plot:
            plot_hourly_errors(stats["hourly_errors"])
            plot_level_pie(stats["level_counts"])
            plot_error_sources(stats["error_sources"])
        print(f"报告已生成：{args.output}")
    except LogLensError as e:
        logging.error(f"分析失败：{e}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())