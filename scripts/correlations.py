import pandas as pd
from scipy.stats import pearsonr, spearmanr

# Загрузка готового датасета
dataset = pd.read_excel(
    r"D:\Сеча\Нейросетки\Мое задание\results\dataset.xlsx"
)

# Анализ по каждому году
for year in sorted(dataset["Год"].unique()):

    data = dataset[dataset["Год"] == year]

    print(f"\n========== {year} год ==========")

    for indicator in ["Заболеваемость", "Продолжительность жизни"]:

        # Исключаем пропуски только для нужных показателей
        sample = data[["Врачи", indicator]].dropna()

        if len(sample) < 3:
            print(f"{indicator}: недостаточно данных")
            continue

        # Корреляция Пирсона
        r, p = pearsonr(
            sample["Врачи"],
            sample[indicator]
        )

        # Корреляция Спирмена
        rho, p_spearman = spearmanr(
            sample["Врачи"],
            sample[indicator]
        )

        print(f"\nВрачи — {indicator}")
        print(f"Количество регионов: {len(sample)}")
        print(f"Корреляция Пирсона: {r:.4f}")
        print(f"Корреляция Спирмена: {rho:.4f}")
        print(f"P-value Пирсона: {p:.6g}")
