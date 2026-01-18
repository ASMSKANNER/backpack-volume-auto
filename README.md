# Backpack Trading 🔹


Discover the latest `<crypto/>` moves in my Telegram Channel:

[![My Channel 🥰](https://img.shields.io/badge/Web3_Enjoyer_|_Subscribe_🥰-0A66C2?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/web3_enjoyer_club) 

![image](https://github.com/opensolmap/solmap/assets/58307006/2bb4c3a8-d009-4647-8c9a-50d2eaa53534)

Bot used to create trading volume on the [Backpack exchange](https://backpack.exchange/refer/binance)
## Quick Start 📚
   1. To install libraries on Windows click on `INSTALL.bat` (or in console: `pip install -r requirements.txt`).
   2. To start bot use `START.bat` (or in console: `python main.py`).

### Configuration 📧

You have the flexibility to customize parameters in `inputs/config.py` 🧬

![image](https://github.com/MsLolita/backpack-volume-auto/assets/58307006/c0456b43-c267-4926-8e51-ca0fb57b4020)

1. Api keys configuration.🔒

   You have to put [api key and secret key](https://backpack.exchange/settings/api-keys) with ':' (api_key:secret_key) into `accounts.txt` 🧬
   
   ![image](https://github.com/MsLolita/pybackpack/assets/58307006/910e8383-c7cc-4336-8829-69ad5fe24996)

2. (Optional) Proxy Setup 🔒

   Configure your proxies with the *ANY* (socks, http/s, ...) format in `inputs/proxies.txt` 🌐

   ![Proxy Configuration](https://github.com/MsLolita/VeloData/assets/58307006/a2c95484-52b6-497a-b89e-73b89d953d8c)

### Withdraw all USDC 💸

Use `withdraw_usdc.py` to request a full USDC withdrawal for every account listed in `inputs/accounts.txt`.

Configure the withdrawal in `inputs/config.py`:

* `WITHDRAW_ADDRESS` - destination wallet address.
* `WITHDRAW_BLOCKCHAIN` - network name (e.g., `Solana`).
* `WITHDRAW_MIN_USDC` - minimum USDC balance required to trigger a withdrawal.
* `WITHDRAW_TWO_FACTOR_TOKEN` - optional 2FA token if required.
* `WITHDRAW_CLIENT_ID` - optional client id for the request.

Run:

```bash
python withdraw_usdc.py
```
