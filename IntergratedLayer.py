
# THREE-LAYER CYBER INSURANCE–SECURITY INTEGRATION FRAMEWORK
# 
# Author: Brian Edwin Kihore
# Purpose: Graphical presentation
# The Intergrated CyberInsurance and Cybersecurity Maturity framework visualization
#

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import matplotlib.patheffects as pe

# 
# GLOBAL STYLE
# 

plt.rcParams["font.family"] = "Times New Roman"

# 
# FIGURE SETUP
# 

fig, ax = plt.subplots(figsize=(18, 14))

fig.patch.set_facecolor("#F4F7FA")
ax.set_facecolor("#F4F7FA")

ax.set_xlim(0, 120)
ax.set_ylim(0, 132)

ax.axis("off")

# 
# MAIN TITLES
# 

plt.text(
    60,
    126,
    "THREE-LAYER CYBER INSURANCE–SECURITY INTEGRATION FRAMEWORK",
    ha="center",
    fontsize=22,
    fontweight="bold",
    color="#0A2540"
)

plt.text(
    60,
    120,
    "Integrated Architecture for Continuous Cybersecurity Maturity Enhancement",
    ha="center",
    fontsize=13,
    style="italic",
    color="#475467"
)

# Decorative separator line
ax.plot(
    [15, 105],
    [116, 116],
    color="#D0D5DD",
    linewidth=1.2
)

# 
# LAYER FUNCTION
# 

def create_layer(
    x,
    y,
    width,
    height,
    color,
    title,
    subtitle,
    columns
):

    # 
    # MAIN BOX
    # 

    layer = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle="round,pad=0.03,rounding_size=3",
        linewidth=2.5,
        edgecolor=color,
        facecolor="white"
    )

    # Shadow effect
    layer.set_path_effects([
        pe.withSimplePatchShadow(
            offset=(3, -3),
            shadow_rgbFace=(0, 0, 0),
            alpha=0.15
        )
    ])

    ax.add_patch(layer)

    # 
    # LAYER TITLE
    # 

    plt.text(
        x + width / 2,
        y + height - 4,
        title,
        ha="center",
        fontsize=18,
        fontweight="bold",
        color=color
    )

    # 
    # SUBTITLE
    # 

    plt.text(
        x + width / 2,
        y + height - 8,
        subtitle,
        ha="center",
        fontsize=11,
        style="italic",
        color="#667085"
    )

    # 
    # INTERNAL DIVIDER
    # 

    ax.plot(
        [x + 3, x + width - 3],
        [y + height - 11, y + height - 11],
        color=color,
        linewidth=1.5
    )

    # 
    # COLUMN DIVIDERS
    # 

    col_width = width / 4

    for i in range(1, 4):

        divider_x = x + i * col_width

        ax.plot(
            [divider_x, divider_x],
            [y + 4, y + height - 13],
            color="#D0D5DD",
            linewidth=1,
            linestyle="--"
        )

    # 
    # COLUMN CONTENTS
    # 

    for col_index, items in enumerate(columns):

        start_x = x + (col_index * col_width) + 2.5
        start_y = y + height - 17

        for row_index, item in enumerate(items):

            plt.text(
                start_x,
                start_y - (row_index * 4.5),
                f"• {item}",
                fontsize=10.2,
                color="#1F2937",
                va="center"
            )

# 
# SECURITY LAYER
# 

security_columns = [

    [
        "CIS Critical",
        "Security Controls"
    ],

    [
        "Risk-Based",
        "Security Decisions"
    ],

    [
        "Security",
        "Governance"
    ],

    [
        "Continuous Improvement",
        "Adaptive Defense"
    ]
]

create_layer(
    x=10,
    y=12,
    width=100,
    height=26,
    color="#005792",
    title="SECURITY LAYER",
    subtitle="Operational Cybersecurity & Defensive Foundation",
    columns=security_columns
)

# 
# INTEGRATION LAYER
# 

integration_columns = [

    [
        "Continuous",
        "Monitoring"
    ],

    [
        "Real-Time",
        "Risk Analytics"
    ],

    [
        "Control",
        "Validation"
    ],

    [
        "Threat Telemetry",
        "Dynamic Risk Visibility"
    ]
]

create_layer(
    x=10,
    y=48,
    width=100,
    height=26,
    color="#0F9D58",
    title="INTEGRATION LAYER",
    subtitle="Adaptive Coordination & Continuous Intelligence",
    columns=integration_columns
)

# 
# INSURANCE LAYER
# 

insurance_columns = [

    [
        "Dynamic Premium",
        "Adjustment"
    ],

    [
        "Aligned",
        "Underwriting"
    ],

    [
        "Cyber Risk",
        "Quantification"
    ],

    [
        "Value-Added Services",
        "Enterprise Risk Transfer"
    ]
]

create_layer(
    x=10,
    y=84,
    width=100,
    height=26,
    color="#B54708",
    title="INSURANCE LAYER",
    subtitle="Strategic Risk Transfer & Economic Optimization",
    columns=insurance_columns
)

# 
# FLOW ARROWS
# 

# Security → Integration
ax.annotate(
    "",
    xy=(60, 48),
    xytext=(60, 38),
    arrowprops=dict(
        arrowstyle="simple",
        color="#0F9D58",
        lw=1.6
    )
)

# Integration → Insurance
ax.annotate(
    "",
    xy=(60, 84),
    xytext=(60, 74),
    arrowprops=dict(
        arrowstyle="simple",
        color="#B54708",
        lw=1.6
    )
)

# 
# SIDE LABELS
# 

plt.text(
    115,
    95,
    "Economic\nRisk\nOptimization",
    fontsize=10,
    ha="center",
    color="#B54708",
    fontweight="bold"
)

plt.text(
    115,
    59,
    "Adaptive\nCyber\nCoordination",
    fontsize=10,
    ha="center",
    color="#0F9D58",
    fontweight="bold"
)

plt.text(
    115,
    23,
    "Operational\nCyber\nResilience",
    fontsize=10,
    ha="center",
    color="#005792",
    fontweight="bold"
)

# 
# FLOW DESCRIPTIONS
# 

plt.text(
    60,
    79,
    "Continuous Evidence-Driven Security Optimization",
    fontsize=11,
    ha="center",
    fontweight="bold",
    color="#344054"
)

plt.text(
    60,
    43,
    "Enterprise Cybersecurity Maturity Enhancement",
    fontsize=11,
    ha="center",
    fontweight="bold",
    color="#344054"
)

#
# FOOTNOTE
# 

plt.figtext(
    0.5,
    0.012,
    (
        "Figure 6.1: Three-Layer Cyber Insurance-Security Integration Framework\n"
        "Developed from empirical findings in "
        "'Cyber Insurance and Enterprise Cybersecurity Maturity: "
        "An Empirical and Policy-Based Assessment'"
    ),
    ha="center",
    fontsize=9.5,
    style="italic",
    color="#667085"
)

# 
# EXPORT
# 

plt.tight_layout(rect=[0, 0.04, 1, 0.98])

plt.savefig(
    "Perfected_Three_Layer_Framework.png",
    dpi=1200,
    bbox_inches="tight"
)

plt.show()

# 
# SUCCESS MESSAGE
# 

print("=" * 80)
print("I hope you enjoyed this Presentation!")
print("=" * 80)

# print("\nGenerated File:")
# print("A proposed Integrated layer showcasing an CyberInsurance and Cybersecurity Maturity.png")

print("REMEMBER TO CHECKOUT THE GITHUB LINK FOR MORE!")
print("\n GITHUB LINK: https://github.com/leebrin07/CyberInsurance-and-Enterprise-Cybersecurity-Maturity")