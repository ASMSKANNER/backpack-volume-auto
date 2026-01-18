import asyncio
import ctypes
import decimal
import sys

from backpack import Backpack
from better_proxy import Proxy
from termcolor import colored, cprint
from art import text2art

from core.autoreger import AutoReger
from core.backpack_trade import to_fixed
from core.utils import logger
from inputs.config import (
    ACCOUNTS_FILE_PATH,
    PROXIES_FILE_PATH,
    THREADS,
    WITHDRAW_ADDRESS,
    WITHDRAW_BLOCKCHAIN,
    WITHDRAW_MIN_USDC,
    WITHDRAW_TWO_FACTOR_TOKEN,
    WITHDRAW_CLIENT_ID,
)


def bot_info(name: str = ""):
    cprint(text2art(name), 'green')

    if sys.platform == 'win32':
        ctypes.windll.kernel32.SetConsoleTitleW(f"{name}")

    print(
        f"{colored('EnJoYeR <crypto/> moves:', color='light_yellow')} "
        f"{colored('https://t.me/+tdC-PXRzhnczNDli', color='light_green')}"
    )
    print(
        f"{colored('To say thanks for work:', color='light_yellow')} "
        f"{colored('0x000007c73a94f8582ef95396918dcd04f806cdd8', color='light_green')}"
    )


def format_withdraw_amount(raw_balance: str) -> str:
    amount = decimal.Decimal(raw_balance)
    if WITHDRAW_MIN_USDC:
        amount -= decimal.Decimal(str(WITHDRAW_MIN_USDC))
    if amount <= 0:
        return "0"
    return to_fixed(str(amount), 2)


async def withdraw_worker(account: str, proxy: str):
    if not WITHDRAW_ADDRESS:
        logger.error("WITHDRAW_ADDRESS is empty. Set it in inputs/config.py")
        return False

    api_key, api_secret = account.split(":")

    backpack = Backpack(
        api_key=api_key,
        api_secret=api_secret,
        proxy=proxy and Proxy.from_str(proxy.strip()).as_url,
    )

    try:
        response = await backpack.get_balances()
        if response.status != 200:
            logger.error(f"Failed to get balances: {await response.text()}")
            return False

        balances = await response.json()
        usdc_balance = balances.get("USDC", {}).get("available")
        if usdc_balance is None:
            logger.warning("No USDC balance found for this account")
            return False

        withdraw_amount = format_withdraw_amount(usdc_balance)
        if withdraw_amount == "0" or float(withdraw_amount) <= 0:
            logger.info("USDC balance is below WITHDRAW_MIN_USDC; skipping")
            return False

        logger.info(
            f"Requesting USDC withdrawal of {withdraw_amount} to {WITHDRAW_ADDRESS} "
            f"on {WITHDRAW_BLOCKCHAIN}."
        )

        withdrawal_response = await backpack.request_withdrawal(
            address=WITHDRAW_ADDRESS,
            blockchain=WITHDRAW_BLOCKCHAIN,
            quantity=withdraw_amount,
            symbol="USDC",
            client_id=WITHDRAW_CLIENT_ID,
            two_factor_token=WITHDRAW_TWO_FACTOR_TOKEN or None,
        )

        response_text = await withdrawal_response.text()
        if withdrawal_response.status != 200:
            logger.error(f"Withdrawal failed: {response_text}")
            return False

        logger.success(f"Withdrawal requested successfully: {response_text}")
        return True
    finally:
        await backpack.close()


async def main():
    bot_info("BACKPACK_WITHDRAW")

    autoreger = AutoReger.get_accounts(ACCOUNTS_FILE_PATH, PROXIES_FILE_PATH)
    await autoreger.start(withdraw_worker, THREADS)


if __name__ == '__main__':
    if sys.platform == 'win32':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    asyncio.run(main())
