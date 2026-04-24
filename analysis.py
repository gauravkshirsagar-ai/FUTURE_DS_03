import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('marketing_funnel_data.csv')

# ── KPIs ──────────────────────────────────────────────────────────────────────
total_spend   = df['spend'].sum()
total_revenue = df['revenue'].sum()
avg_ctr       = df['ctr'].mean()
avg_conv_rate = df['conversion_rate'].mean()
overall_roi   = ((total_revenue - total_spend) / total_spend) * 100

print("=" * 50)
print("   MARKETING FUNNEL – KPI SUMMARY")
print("=" * 50)
print(f"  Total Spend       : ₹{total_spend:,.2f}")
print(f"  Total Revenue     : ₹{total_revenue:,.2f}")
print(f"  Overall ROI       : {overall_roi:.2f}%")
print(f"  Avg CTR           : {avg_ctr:.2f}%")
print(f"  Avg Conversion    : {avg_conv_rate:.2f}%")
print("=" * 50)

colors = ['#4C72B0','#DD8452','#55A868','#C44E52','#8172B2']

# ── Chart 1: Revenue by Channel ───────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 5))
ch_rev = df.groupby('channel')['revenue'].sum().sort_values(ascending=False)
ch_rev.plot(kind='bar', ax=ax, color=colors, edgecolor='white')
ax.set_title('Total Revenue by Channel', fontsize=14, fontweight='bold')
ax.set_xlabel('Channel'); ax.set_ylabel('Revenue (₹)')
ax.tick_params(axis='x', rotation=30)
for bar in ax.patches:
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+200,
            f'₹{bar.get_height():,.0f}', ha='center', va='bottom', fontsize=8)
plt.tight_layout()
plt.savefig('channel_revenue.png', dpi=150)
plt.close()
print("✅ Chart 1 saved")

# ── Chart 2: CTR by Campaign Type ─────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 5))
ct_ctr = df.groupby('campaign_type')['ctr'].mean().sort_values(ascending=False)
ct_ctr.plot(kind='bar', ax=ax, color=colors, edgecolor='white')
ax.set_title('Average CTR by Campaign Type', fontsize=14, fontweight='bold')
ax.set_xlabel('Campaign Type'); ax.set_ylabel('CTR (%)')
ax.tick_params(axis='x', rotation=30)
plt.tight_layout()
plt.savefig('ctr_by_campaign.png', dpi=150)
plt.close()
print("✅ Chart 2 saved")

# ── Chart 3: Conversion Rate by Channel ───────────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 5))
ch_conv = df.groupby('channel')['conversion_rate'].mean().sort_values(ascending=False)
ch_conv.plot(kind='barh', ax=ax, color=colors, edgecolor='white')
ax.set_title('Avg Conversion Rate by Channel', fontsize=14, fontweight='bold')
ax.set_xlabel('Conversion Rate (%)')
plt.tight_layout()
plt.savefig('conversion_by_channel.png', dpi=150)
plt.close()
print("✅ Chart 3 saved")

# ── Chart 4: ROI by Channel ───────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 5))
ch_roi = df.groupby('channel')['roi'].mean().sort_values(ascending=False)
bars = ax.bar(ch_roi.index, ch_roi.values, color=colors, edgecolor='white')
ax.set_title('Average ROI by Channel', fontsize=14, fontweight='bold')
ax.set_xlabel('Channel'); ax.set_ylabel('ROI (%)')
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
for bar in bars:
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+5,
            f'{bar.get_height():.1f}%', ha='center', fontsize=9)
plt.tight_layout()
plt.savefig('roi_by_channel.png', dpi=150)
plt.close()
print("✅ Chart 4 saved")

# ── Chart 5: Monthly Revenue Trend ────────────────────────────────────────────
month_order = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
fig, ax = plt.subplots(figsize=(11, 5))
monthly = df.groupby('month')['revenue'].sum().reindex(month_order)
ax.plot(monthly.index, monthly.values, marker='o', color='#4C72B0',
        linewidth=2.5, markersize=7)
ax.fill_between(monthly.index, monthly.values, alpha=0.15, color='#4C72B0')
ax.set_title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
ax.set_xlabel('Month'); ax.set_ylabel('Revenue (₹)')
plt.tight_layout()
plt.savefig('monthly_revenue_trend.png', dpi=150)
plt.close()
print("✅ Chart 5 saved")

print("\n🎉 All 5 charts saved successfully!")
