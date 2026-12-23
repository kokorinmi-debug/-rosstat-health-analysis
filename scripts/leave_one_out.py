import pandas as pd
from scipy.stats import pearsonr

dataset = pd.read_excel(
    r"D:\Сеча\Нейросетки\Мое задание\results\dataset.xlsx"
)

for year in sorted(dataset["Год"].unique()):

    for indicator in [
        "Заболеваемость",
        "Продолжительность жизни"
    ]:

        data = dataset[dataset["Год"] == year]

        data = data[
            ["Регион", "Врачи", indicator]
        ].dropna().reset_index(drop=True)

        if len(data) < 4:
            continue

        # Исходная корреляция
        original_r, _ = pearsonr(
            data["Врачи"], data[indicator]
        )

        results = []

        # По очереди исключаем каждый регион
        for index in data.index:

            region = data.loc[index, "Регион"]

            reduced = data.drop(index)

            new_r, _ = pearsonr(
                reduced["Врачи"],
                reduced[indicator]
            )

            results.append({
                "Регион": region,
                "Корреляция после исключения": new_r,
                "Изменение": new_r - original_r,
                "Абсолютное изменение": abs(
                    new_r - original_r
                )
            })

        result = pd.DataFrame(results)

        result = result.sort_values(
            "Абсолютное изменение",
            ascending=False
        )

        print(f"\n===== {year}: Врачи — {indicator} =====")
        print(f"Исходная корреляция: {original_r:.4f}")

        print("\nТоп-5 наиболее влияющих регионов:")
        print(result.head(5).to_string(index=False))

        print("\nМинимальная корреляция:",
              result["Корреляция после исключения"].min())

        print("Максимальная корреляция:",
              result["Корреляция после исключения"].max())
