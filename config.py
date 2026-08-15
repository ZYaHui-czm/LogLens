import re
import matplotlib
from matplotlib import pyplot as plt

# parser模块参数
PATTERN = re.compile(r'^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (INFO|WARN|ERROR|DEBUG) (\w+) (.+)$')
LEVEL_ORDER = ["DEBUG", "INFO", "WARN", "ERROR"]
DEFAULT_TOP = 5
ERROR_THRESHOLD = 10

# 可视化模块参数
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

SAVE_KW = dict(dpi = 150,
               bbox_inches = 'tight')
