from pathlib import Path
import pandas as pd
import plotly.express as px

base_dir = Path(__file__).resolve().parent
data_path = base_dir / "movies.csv"
out_dir = base_dir / "output"
out_dir.mkdir(exist_ok=True)

df = pd.read_csv(data_path)

print("Размер таблицы (строки, столбцы):", df.shape)
print("\nПервые 5 строк:")
print(df.head())

print("\nИнформация о столбцах и типах данных:")
print(df.info())

print("\nОписательная статистика:")
print(df.describe())

print("\nКоличество пропусков до очистки:")
print(df.isna().sum())

num_cols = df.select_dtypes(include="number").columns.tolist()
cat_cols = df.select_dtypes(include=["object", "string"]).columns.tolist()

for col in num_cols:
    med = df[col].median()
    if pd.notna(med):
        df[col] = df[col].fillna(med)

for col in cat_cols:
    mode_vals = df[col].mode(dropna=True)
    if not mode_vals.empty:
        df[col] = df[col].fillna(mode_vals.iloc[0])

print("\nКоличество пропусков после очистки:")
print(df.isna().sum().sum())

rows_before = len(df)
df = df.drop_duplicates()
df = df.reset_index(drop=True)
rows_after = len(df)

print("\nСтрок до удаления дубликатов:", rows_before)
print("Строк после удаления дубликатов:", rows_after)

skip_num = {"index", "id", "Unnamed: 0"}
good_num = [col for col in num_cols if col not in skip_num]

if len(good_num) >= 2:
    col_a, col_b = good_num[0], good_num[1]
else:
    col_a, col_b = num_cols[0], num_cols[1]

skip_cat = {"homepage", "url", "poster_path", "backdrop_path", "overview", "tagline"}
good_cat = [col for col in cat_cols if col not in skip_cat]

if len(good_cat) >= 2:
    cat_main, cat_sub = good_cat[0], good_cat[1]
else:
    cat_main, cat_sub = cat_cols[0], cat_cols[1]

df["sum_metric"] = df[col_a] + df[col_b]
print("\nСоздан новый столбец sum_metric =", col_a, "+", col_b)

corr_cols = good_num[:5] if good_num else num_cols[:5]
corr = df[corr_cols].corr().round(3)

print("\nМатрица корреляции:")
print(corr)
corr.to_csv(out_dir / "correlation_matrix.csv")

grouped = (
    df.groupby(cat_main)["sum_metric"]
    .agg(["count", "mean", "median"])
    .round(2)
    .sort_values("mean", ascending=False)
)

print("\nГруппировка по", cat_main)
print(grouped)
grouped.to_csv(out_dir / "group_stats.csv")

top_main = df[cat_main].value_counts().head(5).index.tolist()
top_sub = df[cat_sub].value_counts().head(4).index.tolist()

mask_main = df[cat_main].isin(top_main)
mask_sub = df[cat_sub].isin(top_sub)
sub_df = df[mask_main & mask_sub]

pivot = pd.pivot_table(
    sub_df,
    index=cat_main,
    columns=cat_sub,
    values="sum_metric",
    aggfunc="mean",
    fill_value=0,
).round(2)

print("\nСводная таблица:")
print(pivot)
pivot.to_csv(out_dir / "pivot_table.csv")

median_a = df[col_a].median()
filtered = df[df[col_a] > median_a]
sorted_filtered = filtered.sort_values("sum_metric", ascending=False)
top5 = sorted_filtered.head(5)

print("\nТоп-5 после фильтрации (где", col_a, ">", round(median_a, 2), "):")
print(top5[[cat_main, col_a, col_b, "sum_metric"]])
top5.to_csv(out_dir / "top5_filtered.csv", index=False)

df.to_csv(out_dir / "dataset_clean.csv", index=False)

margin_box = dict(l=150, r=60, t=80, b=150)

bar_series = pivot.mean(axis=1).round(2)
bar_df = bar_series.reset_index(name="mean_value").sort_values("mean_value", ascending=False)

fig1 = px.bar(
    bar_df,
    x=cat_main,
    y="mean_value",
    text="mean_value",
    template="plotly_white",
    title="Среднее по сводной таблице (" + cat_main + ")",
    labels={cat_main: cat_main, "mean_value": "Среднее значение"},
)
fig1.update_traces(texttemplate="%{y:.2f}", textposition="outside", cliponaxis=False)
fig1.update_xaxes(tickangle=-35, automargin=True, title_standoff=15)
fig1.update_layout(margin=margin_box)
fig1.write_html(out_dir / "1_bar.html")

box_df = df[df[cat_main].isin(top_main)]

fig2 = px.box(
    box_df,
    x=cat_main,
    y="sum_metric",
    color=cat_main,
    template="plotly_white",
    title="Распределение sum_metric по " + cat_main,
    labels={cat_main: cat_main, "sum_metric": "Сумма показателей"},
)
fig2.update_layout(showlegend=False, margin=margin_box)
fig2.update_xaxes(automargin=True, title_standoff=15)
fig2.write_html(out_dir / "2_box.html")

scatter_df = df.head(2000)

fig3 = px.scatter(
    scatter_df,
    x=col_a,
    y=col_b,
    trendline="ols",
    template="plotly_white",
    title="Зависимость " + col_b + " от " + col_a,
    labels={col_a: col_a, col_b: col_b},
)
fig3.update_layout(margin=margin_box)
fig3.update_xaxes(automargin=True, title_standoff=15)
fig3.write_html(out_dir / "3_scatter.html")

fig4 = px.imshow(
    pivot,
    text_auto=".2f",
    aspect="auto",
    template="plotly_white",
    title="Тепловая карта сводной таблицы",
    labels={"x": cat_sub, "y": cat_main, "color": "Среднее"},
)
fig4.update_layout(margin=margin_box)
fig4.update_xaxes(automargin=True, title_standoff=15)
fig4.update_yaxes(automargin=True)
fig4.write_html(out_dir / "4_heatmap.html")

fig1.show(renderer="browser")
fig2.show(renderer="browser")
fig3.show(renderer="browser")
fig4.show(renderer="browser")