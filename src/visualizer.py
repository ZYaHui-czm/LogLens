import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

SAVE_KW = dict(dpi = 150,
               bbox_inches = 'tight')


def plot_hourly_errors(hourly: dict, output: str = "hourly_errors.png"):
    '''绘制错误按小时分布趋势图'''

    hours = list(hourly.keys())
    errors = list(hourly.values())
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(hours, errors, marker="o", color="red")
    ax.set_title("错误分布（小时）")
    ax.set_xlabel("小时")
    ax.set_ylabel("数量")
    ax.grid(alpha=0.3)
    plt.savefig(output, **SAVE_KW)
    plt.close(fig)

def plot_level_pie(level_counts: dict, output: str = "level_pie.png"):
    '''绘制级别分布饼图'''

    fig, ax = plt.subplots()
    ax.pie(level_counts.values(), labels=level_counts.keys(), autopct="%1.1f%%")
    ax.set_title("级别分布")
    plt.savefig(output, **SAVE_KW)
    plt.close(fig)

def plot_error_sources(sources: dict, output: str = "error_sources.png"):
    '''错误来源Top柱状图'''
    source = list(sources.keys())
    count = list(sources.values())
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(source, count, color="blue")
    ax.set_title("错误来源 Top")
    ax.set_xlabel("模块")
    ax.set_ylabel("错误数")
    ax.tick_params(axis="x", rotation=45)
    plt.savefig(output, **SAVE_KW)
    plt.close(fig)

