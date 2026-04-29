# Project:
# Cyber Insurance and Enterprise Cybersecurity Maturity:
# An Empirical and Policy-Based Assessment
#
# This script generates publication-quality graphs for:
# 1. CIS Controls Implementation Scores
# 2. Cyber Insurance Market Growth
# 3. Behavioral Change Analysis
# 4. Gap Analysis of Security Controls


import matplotlib.pyplot as plt
import numpy as np

# ------------------------------------------------------------
# GLOBAL FONT CONFIGURATION
# ------------------------------------------------------------
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['axes.titlesize'] = 16
plt.rcParams['axes.labelsize'] = 13
plt.rcParams['xtick.labelsize'] = 11
plt.rcParams['ytick.labelsize'] = 11
plt.rcParams['legend.fontsize'] = 11

# ============================================================
# FIGURE 1.1
# Growth of Global Cyber Insurance Market (2020–2024)
# ============================================================

years = [2020, 2021, 2022, 2023, 2024]
premiums = [7.0, 9.0, 11.5, 14.0, 15.3]

plt.figure(figsize=(10, 6))

plt.plot(
    years,
    premiums,
    marker='o',
    linewidth=3,
)

plt.bar(
    years,
    premiums,
    alpha=0.4
)

for x, y in zip(years, premiums):
    plt.text(x, y + 0.3, f'${y}B', ha='center', fontsize=11)

plt.title('Growth of Global Cyber Insurance Market (2020–2024)', fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Premium Volume (USD Billion)')
plt.grid(True)

plt.tight_layout()
plt.savefig('Figure_1_1_Cyber_Insurance_Market_Growth.png', dpi=600)
plt.show()

# ============================================================
# FIGURE 5.1
# CIS Controls Implementation Scores
# ============================================================

categories = [
    'Overall CIS Score',
    'Foundational Controls\n(IG1)',
    'Advanced Controls\n(IG2/IG3)'
]

insured = [67, 68, 66]
non_insured = [55, 50, 58]

x = np.arange(len(categories))
width = 0.35

plt.figure(figsize=(11, 6))

bars1 = plt.bar(
    x - width/2,
    insured,
    width,
    label='Insured Organizations'
)

bars2 = plt.bar(
    x + width/2,
    non_insured,
    width,
    label='Non-Insured Organizations'
)

# Value labels
for bar in bars1:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 1,
        f'{height}%',
        ha='center'
    )

for bar in bars2:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 1,
        f'{height}%',
        ha='center'
    )

plt.xticks(x, categories)
plt.ylabel('Implementation Score (%)')
plt.title(
    'CIS Controls Implementation Scores:\nInsured vs. Non-Insured Organizations',
    fontweight='bold'
)

plt.legend()
plt.grid(axis='y')

plt.tight_layout()
plt.savefig('Figure_5_1_CIS_Implementation_Scores.png', dpi=600)
plt.show()

# 
# FIGURE 5.2
# Cybersecurity Maturity Trend Across Organization Sizes
# 

org_sizes = ['Small', 'Medium', 'Large']
maturity_gap = [6, 11, 14]

plt.figure(figsize=(9, 6))

bars = plt.bar(org_sizes, maturity_gap)

for bar in bars:
    h = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        h + 0.5,
        f'{h} pp',
        ha='center'
    )

plt.title(
    'Cybersecurity Maturity Trend Across Organization Sizes',
    fontweight='bold'
)

plt.xlabel('Organization Size')
plt.ylabel('Insurance Maturity Advantage (Percentage Points)')
plt.grid(axis='y')

plt.tight_layout()
plt.savefig('Figure_5_2_Organization_Size_Trend.png', dpi=600)
plt.show()

# 
# FIGURE 5.3
# Behavioral Change After Insurance Purchase
# 

behavior_dimensions = [
    'Risk\nTolerance',
    'Compliance\nFocus',
    'Security\nBudget',
    'Board\nAttention',
    'Monitoring\nVigilance',
    'Patch\nDeployment'
]

change_scores = [0.7, 0.5, 0.2, -0.3, -0.4, -0.4]

plt.figure(figsize=(12, 6))

bars = plt.bar(behavior_dimensions, change_scores)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.05 if height >= 0 else height - 0.1,
        f'{height:+.1f}',
        ha='center'
    )

plt.axhline(0, linewidth=1)

plt.title(
    'Behavioral Change After Insurance Purchase (Likert Scale)',
    fontweight='bold'
)

plt.ylabel('Mean Change Score')
plt.xlabel('Behavioral Dimension')

plt.grid(axis='y')

plt.tight_layout()
plt.savefig('Figure_5_3_Behavioral_Changes.png', dpi=600)
plt.show()

# 
# FIGURE 5.4
# Gap Analysis of Cyber Insurance Security Controls
# 


controls = [
    'Firewalls',
    'Anti-virus',
    'Access\nControls',
    'MFA',
    'Patch\nMgmt',
    'Awareness\nTraining',
    'Vulnerability\nScanning',
    'Asset\nInventory',
    'EDR'
]

requirements = [100, 96, 88, 76, 72, 52, 48, 40, 36]

plt.figure(figsize=(13, 7))

bars = plt.bar(controls, requirements)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 2,
        f'{height}%',
        ha='center'
    )

plt.title(
    'Gap Analysis of Cyber Insurance Security Control Requirements',
    fontweight='bold'
)

plt.xlabel('Security Control Category')
plt.ylabel('Insurer Requirement Rate (%)')

plt.grid(axis='y')

plt.tight_layout()
plt.savefig('Figure_5_4_Gap_Analysis.png', dpi=600)
plt.show()

# 
# FINAL OUTPUT MESSAGE
# 

# print("=" * 65)
# print("=" * 65)

# print("\nGenerated Figures:")
# print("1. Figure_1_1_Cyber_Insurance_Market_Growth.png")
# print("2. Figure_5_1_CIS_Implementation_Scores.png")
# print("3. Figure_5_2_Organization_Size_Trend.png")
# print("4. Figure_5_3_Behavioral_Changes.png")
# print("5. Figure_5_4_Gap_Analysis.png")

print("REMEMBER TO CHECKOUT THE GITHUB LINK FOR MORE!")
print("\n GITHUB LINK: https://github.com/leebrin07/CyberInsurance-and-Enterprise-Cybersecurity-Maturity")

