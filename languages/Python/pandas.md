## Ссылки

- [Официальная документация](https://pandas.pydata.org/docs/)


## Импорт данных в DataFrame и отображение загруженных данных

Импортируем биржевые данные из файла `../data/facebook.csv`, и указываем номер колонки, по которой будет строиться индекс (по умолчанию он будет строиться на колонках 0,1,2,3..):

    import pandas as pd
    fb = pd.read_csv('../data/facebook.csv', index_col=0)

Убедимся, что данные загружены, показав нулевой столбец нулевой строки:

    print(fb.iloc[0, 0])

Начертим график цены закрытия:

    import matplotlib.pyplot as plt
    plt.figure(figsize=(10, 8))
    fb['Close'].loc['2015-01-01':'2015-12-31'].plot(label='Close')
    plt.legend()
    plt.show()
