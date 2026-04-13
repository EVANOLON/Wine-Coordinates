import matplotlib.pyplot as plt
import numpy as np
from adjustText import adjust_text

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 葡萄酒数据 (名称, 颜色类型, 酒精度%, 残糖g/L, 酸度等级)
wine_data = [
    ("清爽干白\n(夏布利/长相思)", "white", 12.0, 2, "高酸"),
    ("芳香干白\n(干型雷司令)", "white", 12.0, 6, "高酸"),
    ("饱满干白\n(过桶霞多丽)", "white", 13.5, 3, "中酸"),
    ("半干/半甜白\n(半干雷司令)", "white", 11.0, 30, "高酸"),
    ("甜型起泡酒\n(Moscato d'Asti)", "white", 6.0, 105, "中高酸"),
    ("晚收/贵腐/冰酒", "white", 11.0, 180, "高酸"),
    ("干型加强酒\n(Fino雪莉)", "white", 17.0, 2, "低酸"),
    ("加强型甜酒\n(波特/甜雪莉)", "white", 18.0, 120, "中低酸"),
    ("托卡伊精华", "white", 3.0, 450, "极高酸"),
    ("桃红葡萄酒", "rose", 12.5, 5, "中高酸"),
    ("清淡干红\n(黑皮诺/博若莱)", "red", 12.5, 2, "中高酸"),
    ("饱满干红\n(赤霞珠/西拉)", "red", 14.5, 2, "中低酸"),
    ("甜红葡萄酒\n(Lambrusco/Banyuls)", "red", 13.0, 80, "中低酸"),
]

# 酸度到圆圈大小的映射
acidity_size_map = {
    "极高酸": 200,
    "高酸": 150,
    "中高酸": 110,
    "中酸": 90,
    "中低酸": 70,
    "低酸": 50
}

fig, ax = plt.subplots(figsize=(14, 10))

# Y轴对数坐标
ax.set_yscale('log')
ax.set_ylim(0.9, 500)
ax.set_xlim(0, 23)

# 网格
ax.grid(True, which='both', linestyle='--', alpha=0.3, color='gray')

ax.set_xlabel("酒精度 (% ABV)", fontsize=12, fontweight='bold')
ax.set_ylabel("甜度 —— 残糖量 (g/L, 对数刻度)", fontsize=12, fontweight='bold')
ax.set_title("葡萄酒类型坐标图：酒精度 vs 甜度\n圆圈大小表示酸度高低", fontsize=16, fontweight='bold', pad=20)

# 说明文字
ax.text(0.02, 0.95, "注：酸度越高，同等残糖量下甜感越低；\n坐标点为各类型典型值，实际存在范围波动。",
        transform=ax.transAxes, fontsize=9, verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

texts = []

# 绘制散点（统一圆圈形状）
for name, color_type, alc, sugar, acidity in wine_data:
    # 颜色映射
    if color_type == 'white':
        color = plt.cm.YlOrBr(min(0.3 + sugar/500, 1.0))
        edgecolor = 'darkgoldenrod'
    elif color_type == 'rose':
        color = 'lightcoral'
        edgecolor = 'darkred'
    else:  # red
        color = plt.cm.Reds(min(0.4 + alc/25, 1.0))
        edgecolor = 'darkred'

    size = acidity_size_map[acidity]

    ax.scatter(alc, sugar, s=size, c=color, edgecolors=edgecolor, linewidth=1.5,
               marker='o', alpha=0.85, zorder=5)

    # 创建文本对象（无偏移，稍后由 adjust_text 自动调整）
    txt = ax.text(alc, sugar, name, fontsize=9, ha='center', va='center',
                  bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.7, edgecolor='none'))
    texts.append(txt)

# 自动调整标签位置
adjust_text(
    texts,
    x=ax.get_xlim(), y=ax.get_ylim(),
    arrowprops=dict(arrowstyle='-', color='gray', lw=0.5, alpha=0.6),
    expand_text=(1.05, 1.2),
    force_text=(0.5, 1.0),
    lim=500
)

# 区域标注
# ax.annotate("高酸清爽区\n(冷凉产区)", xy=(10, 5), fontsize=10, color='teal',
#             bbox=dict(boxstyle='round', facecolor='lightcyan', alpha=0.4))
# ax.annotate("饱满浓郁区\n(温暖产区)", xy=(16, 5), fontsize=10, color='saddlebrown',
#             bbox=dict(boxstyle='round', facecolor='peachpuff', alpha=0.4))
# ax.annotate("加强型/烈性区", xy=(18, 150), fontsize=10, color='darkviolet',
#             bbox=dict(boxstyle='round', facecolor='lavender', alpha=0.4))

# 图例：颜色类别
from matplotlib.patches import Patch
color_legend = [
    Patch(facecolor=plt.cm.YlOrBr(0.6), edgecolor='darkgoldenrod', label='白葡萄酒'),
    Patch(facecolor='lightcoral', edgecolor='darkred', label='桃红葡萄酒'),
    Patch(facecolor=plt.cm.Reds(0.7), edgecolor='darkred', label='红葡萄酒'),
]
legend1 = ax.legend(handles=color_legend, loc='lower left', fontsize=10, title='葡萄酒类型')
ax.add_artist(legend1)  # 保留第一个图例

# 图例：圆圈大小表示酸度
# 生成不同大小的散点图例项
acidity_levels = ["低酸", "中低酸", "中酸", "中高酸", "高酸", "极高酸"]
size_legend_handles = []
for level in acidity_levels:
    size_legend_handles.append(
        plt.scatter([], [], s=acidity_size_map[level], c='gray', alpha=0.7,
                    edgecolors='black', linewidth=0.5, label=level)
    )
legend2 = ax.legend(handles=size_legend_handles, loc='lower right', fontsize=10,
                    title='酸度等级（圆圈越大酸度越高）', scatterpoints=1)
ax.add_artist(legend2)

plt.tight_layout()
plt.savefig('wine_alcohol_sweetness_acidity_size.png', dpi=200, bbox_inches='tight')
plt.show()