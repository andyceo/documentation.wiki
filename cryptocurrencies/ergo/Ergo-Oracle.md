## Как участвавать в существующем оракул-пуле

1. Скомпилировать https://github.com/ergoplatform/oracle-core/ и получить папку `erg-usd-oracle-deployed` со скомпилированным оракулом 
2. Поправить конфиг `erg-usd-oracle-deployed/oracle-config.yaml`:
    1. НУЖНО править:
        - node_ip: "your.node.ip.address"
        - node_port: "your_node_port"
        - node_api_key: "your_node_api_key"
        - oracle_address: "your_ergo_node_address"
    2. МОЖНО править:
        - base_fee: 1100000
3. Запустить оракул и проверить его вывод
4. Дождаться, пока тебя "отбутстрапят"
5. На этом все, оракл должен работать и слать транзакции в сеть
